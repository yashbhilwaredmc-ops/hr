from flask import Flask, render_template, request, jsonify, send_file
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
try:
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    SELENIUM_AVAILABLE = True
except Exception:
    SELENIUM_AVAILABLE = False
from fake_useragent import UserAgent
import pycountry
import time
import pandas as pd
import os
import tempfile
from threading import Thread
import queue
import json
from datetime import datetime

app = Flask(__name__)

class WebHreflangChecker:
    def __init__(self):
        # Do NOT initialize Selenium on import; Vercel/serverless may not have Chrome
        self.driver = None
        
    def setup_selenium(self):
        if not SELENIUM_AVAILABLE:
            self.driver = None
            return
        try:
            chrome_options = Options()
            chrome_options.add_argument("--headless=new")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            self.driver = webdriver.Chrome(options=chrome_options)
        except Exception:
            # If Chrome/Driver is unavailable, keep browser mode disabled
            self.driver = None
        
    def try_all_methods(self, url):
        response = self.fetch_http(url)
        
        if (not response or self.is_blocked(response)) and SELENIUM_AVAILABLE:
            browser_response = self.fetch_browser(url)
            if browser_response:
                response = browser_response
            
        return response
        
    def fetch_http(self, url):
        try:
            session = requests.Session()
            ua = UserAgent()
            user_agent = ua.chrome
            headers = {
                "User-Agent": user_agent,
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.5",
                "Accept-Encoding": "gzip, deflate, br",
                "Connection": "keep-alive",
                "Upgrade-Insecure-Requests": "1",
                "Referer": "https://www.google.com/"
            }
            
            session.get("https://www.google.com/", headers=headers, timeout=10)
            time.sleep(1)
            
            response = session.get(
                url,
                headers=headers,
                timeout=15,
                allow_redirects=True,
                verify=True
            )
            
            response.raise_for_status()
            return {
                "method": "HTTP",
                "url": response.url,
                "status": response.status_code,
                "html": response.text,
                "headers": dict(response.headers),
                "user_agent": user_agent
            }
            
        except Exception as e:
            return None
            
    def fetch_browser(self, url):
        try:
            if self.driver is None:
                self.setup_selenium()
            if self.driver is None:
                return None
            self.driver.get(url)
            time.sleep(3)
            
            if "challenge" in self.driver.page_source.lower():
                return None
                
            user_agent = self.driver.execute_script("return navigator.userAgent;")
                
            return {
                "method": "Browser",
                "url": self.driver.current_url,
                "status": 200,
                "html": self.driver.page_source,
                "headers": {},
                "user_agent": user_agent
            }
            
        except Exception as e:
            return None
            
    def is_blocked(self, response):
        if not response:
            return True
            
        return (
            response.get("status") == 403 or
            "access denied" in response.get("html", "").lower() or
            "cloudflare" in response.get("html", "").lower()
        )
    
    def validate_hreflang(self, hreflang):
        if hreflang == 'x-default':
            return True
            
        parts = hreflang.split('-')
        if len(parts) > 2:
            return False        
            
        try:
            if parts[0]:
                pycountry.languages.get(alpha_2=parts[0])
            if len(parts) > 1 and parts[1]:
                pycountry.countries.get(alpha_2=parts[1].upper())
            return True
        except:
            return False
            
    def url_matches(self, href, base_url):
        norm_href = self.normalize_url(href)
        norm_base = self.normalize_url(base_url)
        return norm_href == norm_base
        
    def normalize_url(self, url):
        parsed = urlparse(url)
        return f"{parsed.scheme}://{parsed.netloc}{parsed.path}".rstrip('/').lower()
        
    def check_indexable(self, soup):
        robots = soup.find('meta', attrs={'name': 'robots'})
        return not (robots and 'noindex' in robots.get('content', '').lower())
    
    def process_url(self, url, method="Auto"):
        if method == "Auto":
            response = self.try_all_methods(url)
        elif method == "Direct HTTP":
            response = self.fetch_http(url)
        else:
            response = self.fetch_browser(url)
            
        if not response:
            return {
                "url": url,
                "status": "Failed",
                "title": "",
                "language": "",
                "indexable": False,
                "method": "Failed",
                "user_agent": "N/A",
                "hreflang_tags": [],
                "issues": ["Failed to fetch URL"]
            }
            
        html = response["html"]
        soup = BeautifulSoup(html, 'lxml')
        title = soup.title.string if soup.title else "No Title"
        lang = soup.html.get('lang', '-') if soup.html else '-'
        indexable = self.check_indexable(soup)
        
        # Extract hreflang tags
        hreflang_tags = []
        issues = []
        for link in soup.find_all('link', rel='alternate'):
            hreflang = link.get('hreflang', '').lower()
            href = urljoin(url, link.get('href', ''))
            if hreflang and href:
                hreflang_tags.append({"hreflang": hreflang, "url": href})
                
                # Validate hreflang
                if not self.validate_hreflang(hreflang):
                    issues.append(f"Invalid hreflang: {hreflang}")
                if not self.url_matches(href, url):
                    issues.append(f"URL mismatch: {href}")
        
        return {
            "url": url,
            "status": f"{response.get('status', '200')} OK",
            "title": title,
            "language": lang,
            "indexable": indexable,
            "method": response.get("method", "Unknown"),
            "user_agent": response.get("user_agent", "N/A"),
            "hreflang_tags": hreflang_tags,
            "issues": issues if issues else ["Valid"]
        }

# Global checker instance
checker = WebHreflangChecker()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    urls = data.get('urls', [])
    method = data.get('method', 'Auto')
    
    if not urls:
        return jsonify({'error': 'No URLs provided'}), 400
    
    results = []
    for url in urls:
        result = checker.process_url(url, method)
        results.append(result)
    
    return jsonify({'results': results})

@app.route('/export', methods=['POST'])
def export():
    data = request.get_json()
    results = data.get('results', [])
    
    if not results:
        return jsonify({'error': 'No results to export'}), 400
    
    # Create DataFrame
    df_data = []
    for result in results:
        row = {
            "URL": result["url"],
            "Status": result["status"],
            "Title": result["title"],
            "Language": result["language"],
            "Indexable": "Yes" if result["indexable"] else "No",
            "Method": result["method"],
            "User-Agent": result["user_agent"],
            "Issues": ", ".join(result["issues"])
        }
        
        # Add hreflang pairs (up to 3)
        for i in range(1, 4):
            if i <= len(result["hreflang_tags"]):
                row[f"hreflang_{i}"] = result["hreflang_tags"][i-1]["hreflang"]
                row[f"URL_{i}"] = result["hreflang_tags"][i-1]["url"]
            else:
                row[f"hreflang_{i}"] = ""
                row[f"URL_{i}"] = ""
        
        df_data.append(row)
    
    df = pd.DataFrame(df_data)
    
    # Create temporary file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.csv')
    df.to_csv(temp_file.name, index=False)
    temp_file.close()
    
    return send_file(temp_file.name, as_attachment=True, download_name=f'hreflang_analysis_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

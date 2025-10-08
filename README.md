# Professional hreflang Analyzer

A powerful web-based tool for analyzing hreflang tags and international SEO compliance. This application helps you identify hreflang implementation issues, validate language codes, and ensure proper international SEO setup.

## ✨ Features

- **Single URL Analysis**: Analyze individual URLs for hreflang compliance
- **Bulk URL Processing**: Process multiple URLs simultaneously
- **Multiple Detection Methods**: 
  - Direct HTTP requests
  - Browser automation (Selenium)
  - Auto-detection with fallback
- **Comprehensive Reporting**: 
  - hreflang tag extraction and validation
  - Language code validation
  - Indexability checks
  - User-Agent tracking
  - Issue identification
- **Export Capabilities**: Download results as CSV
- **Modern Web Interface**: Responsive design with real-time progress tracking

## 🚀 Quick Start

### Using Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd hreflanf_1
   ```

2. **Run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

3. **Access the application**
   - Open your browser and navigate to `http://localhost:5000`

### Manual Installation

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Chrome and ChromeDriver**
   - Download Chrome from https://www.google.com/chrome/
   - Download ChromeDriver from https://chromedriver.chromium.org/

3. **Run the application**
   ```bash
   python app.py
   ```

## 📖 Usage

### Single URL Analysis
1. Enter a URL in the "Single URL" field
2. Select analysis method (Auto, Direct HTTP, or Browser Automation)
3. Click "Analyze Single"
4. View results in the table below

### Bulk URL Analysis
1. Enter multiple URLs in the "Bulk URLs" field (one per line)
2. Configure analysis settings
3. Click "Analyze Bulk"
4. Monitor progress and view results

### Export Results
1. After analysis is complete, click "Export CSV"
2. Download the CSV file with all analysis results

## 🔧 Configuration

### Analysis Methods

- **Auto**: Tries HTTP first, falls back to browser automation if blocked
- **Direct HTTP**: Uses HTTP requests only (faster, may be blocked)
- **Browser Automation**: Uses Selenium WebDriver (slower, bypasses most blocks)

### Threading
- Adjust the number of threads for bulk processing
- More threads = faster processing but higher resource usage
- Recommended: 3-5 threads for most use cases

## 📊 Output Format

The application provides detailed analysis including:

| Column | Description |
|--------|-------------|
| URL | The analyzed URL |
| Status | HTTP response status |
| Title | Page title |
| Language | HTML lang attribute |
| Indexable | Whether the page is indexable |
| Method | Detection method used |
| User-Agent | User-Agent string used |
| hreflang 1-3 | Up to 3 hreflang tags found |
| URL 1-3 | Corresponding URLs for hreflang tags |
| Issues | Identified problems or validation status |

## 🛠️ Technical Details

### Architecture
- **Backend**: Flask web framework
- **Frontend**: Bootstrap 5 with custom JavaScript
- **Browser Automation**: Selenium WebDriver with Chrome
- **HTML Parsing**: BeautifulSoup4
- **Data Processing**: Pandas for CSV export

### Dependencies
- Flask 2.3.3
- Selenium 4.15.2
- BeautifulSoup4 4.12.2
- Requests 2.31.0
- Pandas 2.1.3
- And more (see requirements.txt)

## 🚀 Deployment

This application is designed for easy deployment to various platforms:

- **Docker**: Use the included Dockerfile and docker-compose.yml
- **Heroku**: Use the Procfile and runtime.txt
- **Cloud Platforms**: Compatible with AWS, GCP, Azure, DigitalOcean
- **Traditional Servers**: Use Gunicorn for production deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions.

## 🔍 Use Cases

- **SEO Audits**: Identify hreflang implementation issues
- **International SEO**: Validate multi-language site structure
- **Technical SEO**: Check for proper hreflang tag implementation
- **Site Migration**: Verify hreflang tags after site changes
- **Competitor Analysis**: Analyze competitor hreflang strategies

## ⚠️ Important Notes

- **Rate Limiting**: Be respectful of target websites
- **Legal Compliance**: Ensure you have permission to analyze target URLs
- **Resource Usage**: Browser automation uses more resources than HTTP requests
- **Chrome Dependency**: Requires Chrome/Chromium and ChromeDriver for browser automation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source. Please check the license file for details.

## 🆘 Support

For issues and questions:
1. Check the troubleshooting section in DEPLOYMENT.md
2. Review application logs
3. Ensure all dependencies are properly installed
4. Verify Chrome and ChromeDriver compatibility

## 🔄 Version History

- **v1.0**: Initial release with web interface
- Desktop GUI converted to web application
- Added Docker support
- Implemented comprehensive deployment options

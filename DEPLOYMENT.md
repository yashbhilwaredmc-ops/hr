# Hreflang Analyzer - Deployment Guide

This guide will help you deploy the Professional hreflang Analyzer web application to various hosting platforms.

## 🚀 Quick Start Options

### Option 1: Docker Deployment (Recommended)

#### Prerequisites
- Docker and Docker Compose installed
- At least 2GB RAM available

#### Steps
1. **Clone and navigate to the project directory**
   ```bash
   cd hreflanf_1
   ```

2. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

3. **Access the application**
   - Open your browser and go to `http://localhost:5000`
   - The application will be available on all network interfaces

#### Production Deployment with Docker
```bash
# Run in detached mode
docker-compose up -d --build

# View logs
docker-compose logs -f

# Stop the application
docker-compose down
```

### Option 2: Traditional Server Deployment

#### Prerequisites
- Python 3.11+
- Chrome/Chromium browser
- ChromeDriver

#### Steps
1. **Install system dependencies**
   ```bash
   # Ubuntu/Debian
   sudo apt-get update
   sudo apt-get install -y python3.11 python3.11-pip python3.11-venv
   sudo apt-get install -y google-chrome-stable chromium-chromedriver
   
   # CentOS/RHEL
   sudo yum install -y python3.11 python3.11-pip
   sudo yum install -y google-chrome-stable
   ```

2. **Create virtual environment**
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   # Development
   python app.py
   
   # Production with Gunicorn
   gunicorn --config gunicorn.conf.py wsgi:app
   ```

## 🌐 Cloud Platform Deployments

### Heroku Deployment

1. **Install Heroku CLI**
   ```bash
   # Download from https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login to Heroku**
   ```bash
   heroku login
   ```

3. **Create Heroku app**
   ```bash
   heroku create your-app-name
   ```

4. **Add buildpacks**
   ```bash
   heroku buildpacks:add heroku/python
   heroku buildpacks:add --index 1 https://github.com/heroku/heroku-buildpack-chromedriver
   heroku buildpacks:add --index 2 https://github.com/heroku/heroku-buildpack-google-chrome
   ```

5. **Deploy**
   ```bash
   git add .
   git commit -m "Deploy hreflang analyzer"
   git push heroku main
   ```

6. **Open the app**
   ```bash
   heroku open
   ```

### DigitalOcean App Platform

1. **Create a new app** in DigitalOcean App Platform
2. **Connect your GitHub repository**
3. **Configure build settings**:
   - Build Command: `pip install -r requirements.txt`
   - Run Command: `gunicorn --config gunicorn.conf.py wsgi:app`
4. **Set environment variables** (if needed)
5. **Deploy**

### AWS Elastic Beanstalk

1. **Install EB CLI**
   ```bash
   pip install awsebcli
   ```

2. **Initialize EB application**
   ```bash
   eb init
   eb create production
   ```

3. **Deploy**
   ```bash
   eb deploy
   ```

4. **Open the application**
   ```bash
   eb open
   ```

### Google Cloud Run

1. **Build and push Docker image**
   ```bash
   # Build the image
   docker build -t gcr.io/YOUR_PROJECT_ID/hreflang-analyzer .
   
   # Push to Google Container Registry
   docker push gcr.io/YOUR_PROJECT_ID/hreflang-analyzer
   ```

2. **Deploy to Cloud Run**
   ```bash
   gcloud run deploy hreflang-analyzer \
     --image gcr.io/YOUR_PROJECT_ID/hreflang-analyzer \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated
   ```

## 🔧 Configuration

### Environment Variables

You can set these environment variables to configure the application:

- `FLASK_ENV`: Set to `production` for production deployment
- `PORT`: Port number (default: 5000)
- `WORKERS`: Number of Gunicorn workers (default: 4)

### Nginx Configuration (Optional)

For production deployments, you may want to use Nginx as a reverse proxy:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## 📊 Monitoring and Logs

### Health Check
The application includes a health check endpoint at `/` that returns a 200 status when healthy.

### Logs
- Application logs are written to stdout/stderr
- For Docker deployments: `docker-compose logs -f`
- For systemd services: `journalctl -u your-service-name -f`

## 🛠️ Troubleshooting

### Common Issues

1. **Chrome/ChromeDriver not found**
   - Ensure Chrome and ChromeDriver are installed
   - Check PATH environment variable
   - For Docker: The Dockerfile handles this automatically

2. **Memory issues**
   - Increase server memory to at least 2GB
   - Reduce the number of Gunicorn workers
   - Use `--max-requests` to restart workers periodically

3. **Port already in use**
   - Change the port in `gunicorn.conf.py`
   - Kill existing processes: `sudo lsof -ti:5000 | xargs kill -9`

4. **Permission denied**
   - Ensure the application has proper file permissions
   - For Docker: The Dockerfile creates a non-root user

### Performance Optimization

1. **Increase workers** for better concurrency:
   ```python
   # In gunicorn.conf.py
   workers = 8  # Adjust based on CPU cores
   ```

2. **Enable worker recycling**:
   ```python
   # In gunicorn.conf.py
   max_requests = 1000
   max_requests_jitter = 100
   ```

3. **Use a reverse proxy** (Nginx) for static file serving and load balancing

## 🔒 Security Considerations

1. **Use HTTPS** in production
2. **Set up firewall rules** to restrict access
3. **Regular security updates** for dependencies
4. **Monitor logs** for suspicious activity
5. **Use environment variables** for sensitive configuration

## 📈 Scaling

### Horizontal Scaling
- Use a load balancer (Nginx, HAProxy)
- Deploy multiple instances behind the load balancer
- Use a shared session store if needed

### Vertical Scaling
- Increase server resources (CPU, RAM)
- Optimize Gunicorn worker configuration
- Use a more powerful server instance

## 🆘 Support

If you encounter issues:

1. Check the logs for error messages
2. Verify all dependencies are installed correctly
3. Ensure sufficient system resources
4. Check network connectivity and firewall rules

For additional help, refer to the application logs and system documentation.

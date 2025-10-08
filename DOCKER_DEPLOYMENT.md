# Docker Hub Deployment Guide

This guide will help you deploy your hreflang analyzer to Docker Hub at [https://app.docker.com/accounts/yashbhilware](https://app.docker.com/accounts/yashbhilware).

## Prerequisites

1. **Docker Desktop** installed on your system
2. **Docker Hub account** (you have: yashbhilware)
3. **Git repository** with the code (already done)

## Step 1: Install Docker Desktop

### For Windows:
1. Download Docker Desktop from [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/)
2. Install Docker Desktop
3. Start Docker Desktop
4. Verify installation: `docker --version`

## Step 2: Login to Docker Hub

```bash
docker login
# Enter your Docker Hub credentials:
# Username: yashbhilware
# Password: [your password]
```

## Step 3: Build and Push the Image

### Build the Docker Image
```bash
# Navigate to your project directory
cd hreflanf_1

# Build the image
docker build -t yashbhilware/hreflang-analyzer:latest .

# Also create a versioned tag
docker build -t yashbhilware/hreflang-analyzer:v1.0.0 .
```

### Push to Docker Hub
```bash
# Push the latest version
docker push yashbhilware/hreflang-analyzer:latest

# Push the versioned tag
docker push yashbhilware/hreflang-analyzer:v1.0.0
```

## Step 4: Verify Deployment

1. Visit [https://hub.docker.com/r/yashbhilware/hreflang-analyzer](https://hub.docker.com/r/yashbhilware/hreflang-analyzer)
2. Your image should be visible in your Docker Hub repository

## Step 5: Deploy from Docker Hub

### Option 1: Run Locally
```bash
docker run -p 5000:5000 yashbhilware/hreflang-analyzer:latest
```

### Option 2: Use Docker Compose
Create a `docker-compose.yml` file:
```yaml
version: '3.8'
services:
  hreflang-analyzer:
    image: yashbhilware/hreflang-analyzer:latest
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
    restart: unless-stopped
```

Then run:
```bash
docker-compose up
```

### Option 3: Deploy to Cloud Platforms

#### DigitalOcean App Platform
1. Connect your GitHub repository
2. Use the Dockerfile for deployment
3. Set the image to: `yashbhilware/hreflang-analyzer:latest`

#### AWS ECS/Fargate
1. Create a task definition using your Docker image
2. Deploy as a service

#### Google Cloud Run
```bash
# Deploy directly from Docker Hub
gcloud run deploy hreflang-analyzer \
  --image yashbhilware/hreflang-analyzer:latest \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

## Step 6: Update Docker Hub Description

Add this description to your Docker Hub repository:

### Repository Description:
```
Professional hreflang Analyzer - A powerful web-based tool for analyzing hreflang tags and international SEO compliance. Features single/bulk URL analysis, multiple detection methods, and comprehensive reporting with CSV export.
```

### Tags:
- `latest` - Most recent stable version
- `v1.0.0` - Initial release version

## Step 7: Automated Deployment (Optional)

### GitHub Actions Workflow
Create `.github/workflows/docker-deploy.yml`:

```yaml
name: Build and Push Docker Image

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  build-and-push:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Login to Docker Hub
      uses: docker/login-action@v2
      with:
        username: ${{ secrets.DOCKER_USERNAME }}
        password: ${{ secrets.DOCKER_PASSWORD }}
    
    - name: Build and push
      uses: docker/build-push-action@v3
      with:
        context: .
        push: true
        tags: |
          yashbhilware/hreflang-analyzer:latest
          yashbhilware/hreflang-analyzer:${{ github.sha }}
```

## Access Your Deployed Application

Once deployed, your hreflang analyzer will be available at:
- **Local**: `http://localhost:5000`
- **Cloud**: Depends on your deployment platform

## Docker Hub Repository URL

Your Docker Hub repository will be available at:
**https://hub.docker.com/r/yashbhilware/hreflang-analyzer**

## Next Steps

1. Install Docker Desktop
2. Follow the build and push steps above
3. Your application will be available on Docker Hub
4. Others can now pull and run your application with:
   ```bash
   docker run -p 5000:5000 yashbhilware/hreflang-analyzer:latest
   ```

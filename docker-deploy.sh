#!/bin/bash

# Docker Hub Deployment Script for hreflang Analyzer
# Repository: yashbhilware/hreflang-analyzer

echo "🚀 Starting Docker Hub deployment for hreflang-analyzer..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker Desktop first."
    echo "Download from: https://www.docker.com/products/docker-desktop/"
    exit 1
fi

# Check if user is logged in to Docker Hub
if ! docker info &> /dev/null; then
    echo "🔐 Please login to Docker Hub first:"
    echo "Run: docker login"
    echo "Username: yashbhilware"
    exit 1
fi

echo "✅ Docker is installed and running"

# Build the Docker image
echo "🔨 Building Docker image..."
docker build -t yashbhilware/hreflang-analyzer:latest .
docker build -t yashbhilware/hreflang-analyzer:v1.0.0 .

if [ $? -eq 0 ]; then
    echo "✅ Docker image built successfully"
else
    echo "❌ Failed to build Docker image"
    exit 1
fi

# Push to Docker Hub
echo "📤 Pushing to Docker Hub..."
docker push yashbhilware/hreflang-analyzer:latest
docker push yashbhilware/hreflang-analyzer:v1.0.0

if [ $? -eq 0 ]; then
    echo "✅ Successfully pushed to Docker Hub!"
    echo "🌐 Your image is now available at:"
    echo "   https://hub.docker.com/r/yashbhilware/hreflang-analyzer"
    echo ""
    echo "🚀 To run your application:"
    echo "   docker run -p 5000:5000 yashbhilware/hreflang-analyzer:latest"
    echo ""
    echo "🌍 Access your app at: http://localhost:5000"
else
    echo "❌ Failed to push to Docker Hub"
    exit 1
fi

echo "🎉 Deployment completed successfully!"

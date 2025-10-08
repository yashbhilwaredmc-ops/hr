@echo off
REM Docker Hub Deployment Script for hreflang Analyzer
REM Repository: yashbhilware/hreflang-analyzer

echo 🚀 Starting Docker Hub deployment for hreflang-analyzer...

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not installed. Please install Docker Desktop first.
    echo Download from: https://www.docker.com/products/docker-desktop/
    pause
    exit /b 1
)

REM Check if user is logged in to Docker Hub
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo 🔐 Please login to Docker Hub first:
    echo Run: docker login
    echo Username: yashbhilware
    pause
    exit /b 1
)

echo ✅ Docker is installed and running

REM Build the Docker image
echo 🔨 Building Docker image...
docker build -t yashbhilware/hreflang-analyzer:latest .
if %errorlevel% neq 0 (
    echo ❌ Failed to build Docker image
    pause
    exit /b 1
)

docker build -t yashbhilware/hreflang-analyzer:v1.0.0 .
if %errorlevel% neq 0 (
    echo ❌ Failed to build versioned image
    pause
    exit /b 1
)

echo ✅ Docker image built successfully

REM Push to Docker Hub
echo 📤 Pushing to Docker Hub...
docker push yashbhilware/hreflang-analyzer:latest
if %errorlevel% neq 0 (
    echo ❌ Failed to push latest image
    pause
    exit /b 1
)

docker push yashbhilware/hreflang-analyzer:v1.0.0
if %errorlevel% neq 0 (
    echo ❌ Failed to push versioned image
    pause
    exit /b 1
)

echo ✅ Successfully pushed to Docker Hub!
echo 🌐 Your image is now available at:
echo    https://hub.docker.com/r/yashbhilware/hreflang-analyzer
echo.
echo 🚀 To run your application:
echo    docker run -p 5000:5000 yashbhilware/hreflang-analyzer:latest
echo.
echo 🌍 Access your app at: http://localhost:5000
echo.
echo 🎉 Deployment completed successfully!
pause

@echo off
REM Docker run script for Rental Law AI Assistant (Windows)
REM This script builds and runs the Docker container with proper configuration

echo 🏠 Rental Law AI Assistant - Docker Setup
echo ========================================

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker is not installed. Please install Docker Desktop first.
    echo    Visit: https://docs.docker.com/desktop/windows/
    pause
    exit /b 1
)

REM Check if Docker Compose is installed
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Compose is not installed. Please install Docker Compose first.
    echo    Visit: https://docs.docker.com/compose/install/
    pause
    exit /b 1
)

REM Check for .env file
if not exist .env (
    echo ⚠️ .env file not found.
    if exist env.example (
        echo 📝 Creating .env file from template...
        copy env.example .env
        echo ✅ .env file created. Please edit it with your Google API key.
    ) else (
        echo GOOGLE_API_KEY=your_api_key_here > .env
        echo ✅ Basic .env file created. Please edit it with your Google API key.
    )
    echo    Then run this script again.
    pause
    exit /b 1
)

REM Create necessary directories
echo 📁 Creating necessary directories...
if not exist data mkdir data
if not exist logs mkdir logs

REM Build and run with Docker Compose
echo 🔨 Building and starting containers...
docker-compose up -d --build

REM Wait for the service to be ready
echo ⏳ Waiting for service to be ready...
timeout /t 10 /nobreak >nul

REM Check if container is running
docker-compose ps | findstr "Up" >nul
if errorlevel 1 (
    echo ❌ Container failed to start. Checking logs...
    docker-compose logs
    pause
    exit /b 1
) else (
    echo ✅ Container is running successfully!
    echo.
    echo 🌐 Application is available at:
    echo    http://localhost:8501
    echo.
    echo 📊 Useful commands:
    echo    View logs:    docker-compose logs -f
    echo    Stop:         docker-compose down
    echo    Restart:      docker-compose restart
    echo.
)

pause



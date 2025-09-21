#!/bin/bash

# Docker run script for Rental Law AI Assistant
# This script builds and runs the Docker container with proper configuration

set -e

echo "🏠 Rental Law AI Assistant - Docker Setup"
echo "========================================"

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    echo "   Visit: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    echo "   Visit: https://docs.docker.com/compose/install/"
    exit 1
fi

# Check for API key
if [ -z "$GOOGLE_API_KEY" ]; then
    echo "⚠️  GOOGLE_API_KEY environment variable is not set."
    echo "   Please set your Google Gemini API key:"
    echo "   export GOOGLE_API_KEY='your_api_key_here'"
    echo ""
    echo "   Or create a .env file with:"
    echo "   GOOGLE_API_KEY=your_api_key_here"
    echo ""
    
    if [ ! -f .env ]; then
        echo "📝 Creating .env file from template..."
        if [ -f env.example ]; then
            cp env.example .env
            echo "✅ .env file created. Please edit it with your API key."
        else
            echo "GOOGLE_API_KEY=your_api_key_here" > .env
            echo "✅ Basic .env file created. Please edit it with your API key."
        fi
        echo "   Then run this script again."
        exit 1
    fi
fi

# Create necessary directories
echo "📁 Creating necessary directories..."
mkdir -p data logs

# Build and run with Docker Compose
echo "🔨 Building and starting containers..."
docker-compose up -d --build

# Wait for the service to be ready
echo "⏳ Waiting for service to be ready..."
sleep 10

# Check if container is running
if docker-compose ps | grep -q "Up"; then
    echo "✅ Container is running successfully!"
    echo ""
    echo "🌐 Application is available at:"
    echo "   http://localhost:8501"
    echo ""
    echo "📊 Useful commands:"
    echo "   View logs:    docker-compose logs -f"
    echo "   Stop:         docker-compose down"
    echo "   Restart:      docker-compose restart"
    echo ""
else
    echo "❌ Container failed to start. Checking logs..."
    docker-compose logs
    exit 1
fi



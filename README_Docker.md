# 🐳 Docker Deployment Guide

This comprehensive guide covers how to deploy the Rental Law AI Assistant using Docker for both development and production environments.

## 📋 Prerequisites

- Docker Engine 20.10+
- Docker Compose 2.0+
- Google Gemini API Key
- At least 4GB RAM available for the container

## 🚀 Quick Start

### Option 1: Using Docker Compose (Recommended)

1. **Copy environment file:**
   ```bash
   cp env.example .env
   ```

2. **Edit `.env` file and add your Google API key:**
   ```bash
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

3. **Start the application:**
   ```bash
   docker-compose up -d
   ```

4. **Access the application:**
   Open http://localhost:8501 in your browser

### Option 2: Manual Docker Commands

1. **Build the image:**
   ```bash
   docker build -t rental-law-ai .
   ```

2. **Run the container:**
   ```bash
   docker run -d \
     --name rental-law-assistant \
     -p 8501:8501 \
     -e GOOGLE_API_KEY="your_api_key_here" \
     rental-law-ai
   ```

### Option 3: Production Deployment

For production deployment with nginx reverse proxy:

```bash
# Copy and edit environment file
cp env.example .env
# Edit .env with your production settings

# Start production services
docker-compose -f docker-compose.prod.yml up -d
```

## 🔧 Configuration

### Environment Variables

- `GOOGLE_API_KEY`: Your Google Gemini API key (required)
- `STREAMLIT_SERVER_PORT`: Port for Streamlit (default: 8501)
- `STREAMLIT_SERVER_ADDRESS`: Server address (default: 0.0.0.0)

### Volumes

- `/app/data`: For persistent data storage
- `/app/logs`: For application logs

## 📊 Management Commands

### View Application
```bash
# Open in browser
http://localhost:8501
```

### Container Management
```bash
# View logs
docker logs rental-law-assistant

# Stop container
docker stop rental-law-assistant

# Start container
docker start rental-law-assistant

# Remove container
docker rm rental-law-assistant

# Remove image
docker rmi rental-law-ai
```

### Docker Compose Management
```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild and restart
docker-compose up -d --build
```

## 🛠️ Dockerfile Options

### Standard Dockerfile
- File: `Dockerfile`
- Full-featured with all dependencies
- Larger image size but more robust

### Optimized Dockerfile
- File: `Dockerfile.optimized`
- Multi-stage build for smaller image
- Pre-builds database during image creation

**To use optimized version:**
```bash
docker build -f Dockerfile.optimized -t rental-law-ai .
```

## 🔍 Troubleshooting

### Common Issues

1. **API Key Error**
   ```bash
   # Check if API key is set
   docker exec rental-law-assistant env | grep GOOGLE_API_KEY
   ```

2. **Port Already in Use**
   ```bash
   # Use different port
   docker run -p 8502:8501 rental-law-ai
   ```

3. **Container Won't Start**
   ```bash
   # Check logs
   docker logs rental-law-assistant
   
   # Run interactively for debugging
   docker run -it --rm rental-law-ai /bin/bash
   ```

4. **Database Issues**
   ```bash
   # Rebuild container with fresh data
   docker-compose down
   docker-compose up -d --build
   ```

### Health Check

The container includes a health check that monitors the application:

```bash
# Check health status
docker inspect --format='{{.State.Health.Status}}' rental-law-assistant
```

## 📈 Performance Tips

1. **Use Optimized Dockerfile** for production
2. **Mount volumes** for data persistence
3. **Set resource limits:**
   ```bash
   docker run --memory=2g --cpus=1.5 rental-law-ai
   ```

## 🔒 Security Considerations

1. **Don't hardcode API keys** in Dockerfile
2. **Use environment variables** or Docker secrets
3. **Run as non-root user** (included in Dockerfile)
4. **Keep base images updated**

## 📦 Image Information

- **Base Image**: python:3.9-slim
- **Size**: ~800MB (standard), ~600MB (optimized)
- **Port**: 8501
- **User**: streamlit (non-root)

## 🌐 Production Deployment

### Available Configurations

1. **Development**: `docker-compose.yml` - Basic setup for development
2. **Production**: `docker-compose.prod.yml` - Production-ready with nginx, resource limits, and monitoring

### Production Features

- **Nginx Reverse Proxy**: Load balancing and SSL termination
- **Resource Limits**: Memory and CPU constraints
- **Health Checks**: Automatic container health monitoring  
- **Persistent Volumes**: Data persistence across restarts
- **Security Headers**: XSS protection, CSRF prevention
- **Rate Limiting**: API endpoint protection

### SSL/HTTPS Setup

1. **Obtain SSL certificates** (Let's Encrypt recommended)
2. **Place certificates** in `./ssl/` directory
3. **Uncomment HTTPS section** in `nginx.conf`
4. **Update docker-compose.prod.yml** to mount SSL certificates

## 📞 Support

If you encounter issues:

1. Check the logs: `docker logs rental-law-assistant`
2. Verify API key is set correctly
3. Ensure port 8501 is available
4. Check Docker and Docker Compose versions

---

**Happy Dockerizing! 🐳**


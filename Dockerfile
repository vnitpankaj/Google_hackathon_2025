# Use Python 3.11 slim image as base
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    STREAMLIT_SERVER_PORT=8501 \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0 \
    STREAMLIT_SERVER_HEADLESS=true \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Create non-root user for security
RUN useradd --create-home --shell /bin/bash app && \
    chown -R app:app /app
USER app

# Copy application code
COPY --chown=app:app . .

# Create necessary directories
RUN mkdir -p /app/data /app/logs

# Copy sample data if it doesn't exist
RUN if [ ! -f rental_laws_data.json ]; then \
        echo "No rental_laws_data.json found. You may need to run data collection."; \
    fi

# Expose Streamlit port
EXPOSE 8501

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=30s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# Create startup script
RUN echo '#!/bin/bash\n\
set -e\n\
\n\
echo "🚀 Starting Rental Law AI Assistant..."\n\
\n\
# Check if API key is set\n\
if [ -z "$GOOGLE_API_KEY" ]; then\n\
    echo "⚠️  WARNING: GOOGLE_API_KEY environment variable is not set!"\n\
    echo "   Please set it when running the container:"\n\
    echo "   docker run -e GOOGLE_API_KEY=your_key_here ..."\n\
fi\n\
\n\
# Check if rental laws data exists\n\
if [ ! -f "rental_laws_data.json" ]; then\n\
    echo "📚 No rental laws data found. Attempting to collect data..."\n\
    if [ -n "$GOOGLE_API_KEY" ]; then\n\
        python data_collector.py || echo "⚠️  Data collection failed. Manual setup may be required."\n\
    else\n\
        echo "⚠️  Cannot collect data without GOOGLE_API_KEY. Please provide rental_laws_data.json or set the API key."\n\
    fi\n\
fi\n\
\n\
# Build vector database if needed\n\
if [ -f "rental_laws_data.json" ] && [ ! -f "rental_laws_index.faiss" ]; then\n\
    echo "🔍 Building vector database..."\n\
    python vector_database.py || echo "⚠️  Vector database build failed."\n\
fi\n\
\n\
# Run the application\n\
echo "🌐 Starting Streamlit server on port $STREAMLIT_SERVER_PORT..."\n\
exec streamlit run app.py \\\n\
    --server.port=$STREAMLIT_SERVER_PORT \\\n\
    --server.address=$STREAMLIT_SERVER_ADDRESS \\\n\
    --server.headless=$STREAMLIT_SERVER_HEADLESS \\\n\
    --browser.gatherUsageStats=$STREAMLIT_BROWSER_GATHER_USAGE_STATS\n\
' > /app/start.sh && chmod +x /app/start.sh

# Default command
CMD ["/app/start.sh"]



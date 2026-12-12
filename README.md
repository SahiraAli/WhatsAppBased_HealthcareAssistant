# WhatsApp-Based Healthcare Assistant API

A REST API server built with FastAPI providing health check endpoints and other services.

## Features

- Health check API endpoints
- FastAPI-based REST server
- Automatic API documentation
- Modular router architecture

## Quick Start

### 1. Install Dependencies

```bash
# Make setup script executable
chmod +x setup.sh

# Run setup
./setup.sh
```

Or manually:
```bash
pip install -e .
```

### 2. Run the Server

```bash
# Start the API server
python main.py
```

### 3. Test the API

Once the server is running, you can test the health check endpoints:

```bash
# Basic health check
curl http://localhost:4011/health/

# Root endpoint
curl http://localhost:4011/
```

## API Endpoints

### Health Check Endpoints

- `GET /health/` - Basic health check

### Other Endpoints

- `GET /` - Root endpoint with API information
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation

## Development

### Project Structure

```text
.
|-- main.py
|-- pyproject.toml
|-- src/
|   `-- whatsapp_based_healthcare_assistant/
|       |-- server.py
|       |-- router/
|       |-- services/
|       |-- rag/
|       `-- sql_agent/
`-- tests/
```

### Installation Steps

1. Clone this repository:
   ```bash
   git clone https://github.com/SahiraAli/WhatsAppBased_HealthcareAssistant.git
   ```
2. Install dependencies with `poetry install` or `pip install -e .`.
3. Copy `.env.example` to `.env` and add your local credentials. Do not commit `.env`.
4. Start the server with `python main.py`.

### Configuration

The server can be configured using environment variables:

- `HOST` - Host to bind to (default: 0.0.0.0)
- `PORT` - Port to bind to (default: 4011)
- `DEBUG` - Enable debug mode (default: false)

Create a `.env` file in the project root to set these variables:

```env
HOST=0.0.0.0
PORT=4011
DEBUG=false
```

## Dependencies

- **FastAPI**: Modern, fast web framework for building APIs
- **Uvicorn**: ASGI server for running the FastAPI application
- **python-dotenv**: For loading environment variables from .env file

## Health Check Response Format

### Basic Health Check (`/health/`)

```json
{
  "status": "healthy",
  "timestamp": "2025-10-23T12:00:00.000000",
  "service": "whatsapp-based-healthcare-assistant-api",
  "version": "0.1.0"
}
```

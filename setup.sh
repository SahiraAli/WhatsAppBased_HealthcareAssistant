#!/bin/bash

# Setup script for WhatsApp-Based Healthcare Assistant API
echo "Setting up WhatsApp-Based Healthcare Assistant API..."

# Install dependencies
echo "Installing dependencies..."
pip install -e .

echo "Setup complete!"
echo ""
echo "To start the server:"
echo "  python main.py"
echo ""
echo "Health check endpoints will be available at:"
echo "  http://localhost:4011/health/"
echo ""
echo "API documentation will be available at:"
echo "  http://localhost:4011/docs"

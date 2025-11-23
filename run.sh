#!/bin/bash

echo "🚗 SIXT Car Rental Application Setup"
echo "===================================="
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from template..."
    cp .env.example .env
    echo "✅ .env file created. Please edit it with your API keys."
    echo ""
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if API keys are set
if grep -q "your_gemini_api_key_here" .env; then
    echo ""
    echo "⚠️  WARNING: Please set your GEMINI_API_KEY in .env file!"
    echo "   Get your key from: https://makersuite.google.com/app/apikey"
    echo ""
fi

if grep -q "your_gnews_api_key_here" .env; then
    echo "⚠️  WARNING: Please set your GNEWS_API_KEY in .env file (optional)!"
    echo "   Get your key from: https://gnews.io/"
    echo ""
fi

# Run the application
echo "🚀 Starting Flask application..."
echo "   Access the app at: http://localhost:5000"
echo ""
python app.py

#!/bin/bash

# SIXT AI Sales Assistant - Quick Setup
# =====================================

echo ""
echo "╔══════════════════════════════════════════════════════════╗"
echo "║                                                          ║"
echo "║     🚗 SIXT AI SALES ASSISTANT - SETUP WIZARD 🤖       ║"
echo "║                                                          ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""

# Check if .env exists
if [ -f .env ]; then
    echo "✅ .env file found"
else
    echo "⚠️  .env file not found. Creating from template..."
    cp .env.example .env
    echo "✅ .env file created"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  STEP 1: API Keys Configuration"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Check for Gemini API key
if grep -q "your_gemini_api_key_here" .env; then
    echo "❌ GEMINI_API_KEY not configured"
    echo ""
    echo "   To get your Gemini API key:"
    echo "   1. Visit: https://makersuite.google.com/app/apikey"
    echo "   2. Click 'Get API Key'"
    echo "   3. Copy your key"
    echo "   4. Edit .env and replace 'your_gemini_api_key_here'"
    echo ""
    GEMINI_OK=false
else
    echo "✅ GEMINI_API_KEY configured"
    GEMINI_OK=true
fi

# Check for GNews API key
if grep -q "your_gnews_api_key_here" .env; then
    echo "⚠️  GNEWS_API_KEY not configured (optional)"
    echo ""
    echo "   For destination news feature:"
    echo "   1. Visit: https://gnews.io/"
    echo "   2. Sign up for free account"
    echo "   3. Get your API key"
    echo "   4. Edit .env and replace 'your_gnews_api_key_here'"
    echo ""
    GNEWS_OK=false
else
    echo "✅ GNEWS_API_KEY configured"
    GNEWS_OK=true
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  STEP 2: Python Environment"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Check if venv exists
if [ -d "venv" ]; then
    echo "✅ Virtual environment found"
else
    echo "⚠️  Virtual environment not found. Creating..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
fi

# Activate venv and check packages
source venv/bin/activate

echo "✅ Virtual environment activated"
echo ""

# Check if packages are installed
if python -c "import flask" 2>/dev/null; then
    echo "✅ Flask installed"
else
    echo "⚠️  Flask not installed. Installing dependencies..."
    pip install -q -r requirements.txt
    echo "✅ Dependencies installed"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  STEP 3: Ready to Launch!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

if [ "$GEMINI_OK" = true ]; then
    echo "🚀 Everything is ready!"
    echo ""
    echo "   Starting the application..."
    echo "   Access at: http://localhost:5000"
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    
    # Start the Flask app
    python app.py
else
    echo "⚠️  Please configure GEMINI_API_KEY in .env first!"
    echo ""
    echo "   Edit .env file:"
    echo "   nano .env"
    echo ""
    echo "   Then run this script again:"
    echo "   ./run.sh"
    echo ""
fi

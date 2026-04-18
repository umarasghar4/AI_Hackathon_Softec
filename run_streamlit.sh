#!/bin/bash
# Opportunity Inbox Copilot - Streamlit Web App Launcher
# For Linux/Mac users

echo ""
echo "================================"
echo "🎯 Opportunity Inbox Copilot"
echo "Streamlit Web App Launcher"
echo "================================"
echo ""

# Check if ANTHROPIC_API_KEY is set
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "⚠️  WARNING: ANTHROPIC_API_KEY not found!"
    echo ""
    echo "Please set your API key first:"
    echo "  export ANTHROPIC_API_KEY=your_api_key_here"
    echo ""
    echo "Then run this script again."
    echo ""
    exit 1
fi

echo "✅ API Key detected"
echo "📦 Checking dependencies..."

# Check if streamlit is installed
if ! python -m pip list | grep -q streamlit; then
    echo "⚠️  Streamlit not installed. Installing..."
    python -m pip install streamlit
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install streamlit"
        exit 1
    fi
fi

echo "✅ All dependencies ready"
echo ""
echo "🚀 Starting web app on http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Launch the app
streamlit run streamlit_app.py

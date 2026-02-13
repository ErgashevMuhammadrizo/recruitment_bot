#!/bin/bash

# Recruitment Bot Startup Script

echo "🤖 Starting Recruitment Bot..."
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ Error: .env file not found!"
    echo "Please copy .env.example to .env and configure it:"
    echo "  cp .env.example .env"
    echo "  nano .env"
    exit 1
fi

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed!"
    echo "Please install Python 3.9 or higher"
    exit 1
fi

# Check if dependencies are installed
if ! python3 -c "import aiogram" &> /dev/null; then
    echo "📦 Installing dependencies..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install dependencies!"
        exit 1
    fi
    echo "✅ Dependencies installed successfully!"
    echo ""
fi

# Start the bot
echo "✅ Starting bot..."
python3 bot.py

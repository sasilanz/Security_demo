#!/bin/bash

# IT Kurs Password Sniffing Demo - Setup Script

echo "=== IT Kurs Password Sniffing Demo Setup ==="
echo "⚠️  EDUCATIONAL USE ONLY - Use in authorized environments only!"
echo

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo
echo "✅ Setup complete!"
echo
echo "To activate the environment, run:"
echo "  source venv/bin/activate"
echo
echo "Remember: Use these tools only in authorized test environments!"

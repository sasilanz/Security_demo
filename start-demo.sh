#!/bin/bash

echo "🎓 WLAN-Sicherheits Demo - Wird gestartet..."
echo "================================================================"

# Check if Docker is running
if ! docker info >/dev/null 2>&1; then
    echo "❌ Docker läuft nicht. Bitte starten Sie zuerst Docker."
    exit 1
fi

echo "✅ Docker läuft"

# Get the current IP address for network access
IP_ADDRESS=$(ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null || echo "localhost")

echo "🐳 Starting vulnerable banking demo..."

# Start only the web application by default
docker-compose up --build -d vulnerable-bank

echo ""
echo "🎉 Demo is ready!"
echo "================"
echo ""
echo "📱 Seniors can access the demo at:"
echo "   http://$IP_ADDRESS:8080"
echo "   (or http://localhost:8080 from your machine)"
echo ""
echo "🖥️  Your console will show captured passwords in real-time."
echo "📺 Project this terminal to the big screen during the demo."
echo ""
echo "📋 Demo Instructions:"
echo "   1. Show seniors the 'SecureBank' website"
echo "   2. Ask them to login with any username/password"
echo "   3. Watch this terminal - passwords will appear here!"
echo "   4. Use this moment to teach about WiFi security"
echo ""
echo "🛑 To stop the demo: ./stop-demo.sh"
echo ""

# Show real-time logs (this is what you'll project)
echo "👀 Watching for login attempts (press Ctrl+C when demo is done)..."
echo "=================================================================="
docker-compose logs -f vulnerable-bank

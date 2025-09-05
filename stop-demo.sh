#!/bin/bash

echo "🛑 Stopping WiFi Security Demo..."

# Stop and remove all demo containers
docker-compose down

# Clean up any orphaned containers
docker-compose rm -f

echo "✅ Demo stopped and cleaned up successfully!"
echo ""
echo "🧹 All containers have been removed."
echo "💡 Your MacBook is now clean - no traces left behind!"

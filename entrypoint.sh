#!/bin/bash
set -e

echo "============================================"
echo "🚀 Starting EvoDataAgent Core Services"
echo "============================================"
echo "Webhook Port: $WEBHOOK_SERVER_PORT"
echo "File Server Port: $FILE_SERVER_PORT"
echo "WA Phone Number ID: $WA_PHONE_NUMBER_ID"
echo "MCP Server URL: $MCP_SERVER_URL"
echo "============================================"

# Iniciar File Server en background
echo "📂 Starting File Server (Background)..."
python file_server.py &
FILE_SERVER_PID=$!

# Iniciar WhatsApp Bot en foreground (maneja webhook + respuestas)
echo "📡 Starting WhatsApp Bot — Cloud API via pywa_async (Foreground)..."
exec uvicorn whatsapp_bot:fastapi_app --host 0.0.0.0 --port $WEBHOOK_SERVER_PORT

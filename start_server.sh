#!/bin/bash
# Start a simple HTTP server and log everything to server.log
echo "Starting server on port 8000..."
python3 -m http.server 8000 > server.log 2>&1 &
SERVER_PID=$!
echo "Server started with PID $SERVER_PID"
echo "Logging to server.log"
echo "To stop the server, run: kill $SERVER_PID"

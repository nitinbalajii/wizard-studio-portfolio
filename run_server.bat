@echo off
echo Starting local web server on port 8080...
echo Make sure Python is installed.
echo Press Ctrl+C to stop the server.
python -m http.server 8080
pause

#!/bin/bash
# Browser Startup Script for macOS/Linux

echo "Advanced Information Aggregation Browser"
echo "========================================"
echo

# Check if we're already in the virtual environment
if [[ -n "$VIRTUAL_ENV" ]]; then
    echo "✓ Already in virtual environment: $VIRTUAL_ENV"
else
    echo "Activating virtual environment..."
    source browser_env/bin/activate
    if [[ $? -ne 0 ]]; then
        echo "✗ Failed to activate virtual environment"
        echo "Please ensure browser_env directory exists"
        exit 1
    fi
    echo "✓ Virtual environment activated"
fi

echo
echo "Environment Status:"
echo "=================="
python browser_test.py

echo
echo "Starting Browser API Server..."
echo "============================="
echo "Press Ctrl+C to stop the server"
echo
python api.py
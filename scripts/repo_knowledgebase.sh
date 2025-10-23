#!/bin/bash

# This script serves as a bash entry point to either generate or browse the repository knowledge base.

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"

# Paths to the Python scripts
GENERATOR_SCRIPT="${SCRIPT_DIR}/repo_knowledgebase.py"
BROWSER_SCRIPT="${SCRIPT_DIR}/repo_browser.py"

# Path to the virtual environment
VENV_DIR=".venv"
PYTHON_BIN="${VENV_DIR}/bin/python3"

# Function to display usage
usage() {
    echo "Usage: $(basename "$0") [generate|browse]"
    echo "  generate - Generates/updates the repository knowledge base."
    echo "  browse   - Opens an interactive browser for the knowledge base."
    exit 1
}

# Check for argument
if [ -z "$1" ]; then
    usage
fi

ACTION="$1"

# Check if a virtual environment exists and create one if not
if [ ! -d "${VENV_DIR}" ]; then
    echo "No virtual environment found. Creating one with uv venv..."
    uv venv
    if [ $? -ne 0 ]; then
        echo "Failed to create virtual environment. Please ensure uv is installed and configured."
        exit 1
    fi
fi

# Check if tinydb is installed in the virtual environment, and install if not
if ! "${PYTHON_BIN}" -c "import tinydb" &> /dev/null; then
    echo "tinydb not found in virtual environment. Installing..."
    uv pip install tinydb
    if [ $? -ne 0 ]; then
        echo "Failed to install tinydb. Please ensure uv is configured correctly or install manually."
        exit 1
    fi
fi

case "$ACTION" in
    generate)
        echo "Generating repository knowledge base..."
        "${PYTHON_BIN}" "${GENERATOR_SCRIPT}"
        if [ $? -eq 0 ]; then
            echo "Repository knowledge base generation completed successfully."
        else
            echo "Repository knowledge base generation failed. Check the Python script output for details."
            exit 1
        fi
        ;;
    browse)
        echo "Opening repository knowledge base browser..."
        "${PYTHON_BIN}" "${BROWSER_SCRIPT}"
        if [ $? -eq 0 ]; then
            echo "Repository knowledge base browser exited successfully."
        else
            echo "Repository knowledge base browser exited with an error. Check the Python script output for details."
            exit 1
        fi
        ;;
    *)
        usage
        ;;
esac

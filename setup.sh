#!/usr/bin/env bash

# ==============================================================================
# Script to create taxi_routing project folder structure and empty files
# Usage: bash setup_taxi_routing.sh
# ==============================================================================

set -e

PROJECT_NAME="ESG_aware"

echo "🚀 Creating project directory structure for '$PROJECT_NAME'..."

# Create folder structure
mkdir -p "${PROJECT_NAME}/strategies"

# Create empty files
touch "${PROJECT_NAME}/models.py"
touch "${PROJECT_NAME}/strategies/__init__.py"
touch "${PROJECT_NAME}/strategies/base.py"
touch "${PROJECT_NAME}/strategies/spatial.py"
touch "${PROJECT_NAME}/strategies/dynamic_greedy.py"
touch "${PROJECT_NAME}/main.py"

echo "✅ All directories and empty files have been created successfully!"
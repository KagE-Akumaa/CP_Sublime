#!/bin/bash
cd "$(dirname "$0")/backend"
if [ ! -d "node_modules" ]; then
  echo "Installing backend dependencies..."
  npm install
else
  echo "Dependencies found: skipping npm install"
fi

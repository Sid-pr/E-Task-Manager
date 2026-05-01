#!/bin/bash

# Build React app
cd frontend
npm install
npm run build

# Copy build to backend static folder
cd ..
mkdir -p backend/static
cp -r frontend/dist/* backend/static/

echo "Build complete!"

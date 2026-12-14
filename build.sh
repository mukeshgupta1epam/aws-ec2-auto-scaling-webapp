#!/bin/bash
set -e

echo "Building application..."

mkdir -p dist

tar -czf dist/webapp.tar.gz \
    app.py \
    requirements.txt

echo "Build completed successfully!"
echo "Artifact: dist/webapp.tar.gz"

#!/bin/bash
echo "Building Docker Image..."
docker build -t dynamic-portfolio .

echo "Starting deployment..."
echo "Image built! Run 'docker run -p 5000:5000 dynamic-portfolio' to start locally."

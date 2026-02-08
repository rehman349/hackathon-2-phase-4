#!/bin/bash

# Script to deploy the Todo AI Chatbot application to Kubernetes

set -e  # Exit immediately if a command exits with a non-zero status

echo "Starting deployment of Todo AI Chatbot to Kubernetes..."

# Create the namespace
echo "Creating namespace..."
kubectl apply -f k8s/namespace.yaml

# Apply RBAC configurations
echo "Applying RBAC configurations..."
kubectl apply -f k8s/frontend-rbac.yaml
kubectl apply -f k8s/backend-rbac.yaml

# Apply ConfigMap
echo "Applying ConfigMap..."
kubectl apply -f k8s/app-configmap.yaml

# Apply secrets (these should be updated with real values before deployment)
echo "Applying secrets..."
kubectl apply -f k8s/db-secret.yaml
kubectl apply -f k8s/api-keys-secret.yaml
kubectl apply -f k8s/app-secrets.yaml

# Apply services
echo "Applying services..."
kubectl apply -f k8s/backend-service.yaml
kubectl apply -f k8s/frontend-service.yaml

# Apply deployments
echo "Applying deployments..."
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/frontend-deployment.yaml

# Apply ingress
echo "Applying ingress..."
kubectl apply -f k8s/ingress.yaml

echo "Deployment completed!"
echo ""
echo "To check the status of your deployment, run:"
echo "  kubectl get pods -n todo-chatbot"
echo "  kubectl get services -n todo-chatbot"
echo "  kubectl get deployments -n todo-chatbot"
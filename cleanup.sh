#!/bin/bash

# Script to clean up the Todo AI Chatbot application from Kubernetes

set -e  # Exit immediately if a command exits with a non-zero status

echo "Starting cleanup of Todo AI Chatbot from Kubernetes..."

# Delete ingress
echo "Deleting ingress..."
kubectl delete -f k8s/ingress.yaml || true

# Delete deployments
echo "Deleting deployments..."
kubectl delete -f k8s/frontend-deployment.yaml || true
kubectl delete -f k8s/backend-deployment.yaml || true

# Delete services
echo "Deleting services..."
kubectl delete -f k8s/frontend-service.yaml || true
kubectl delete -f k8s/backend-service.yaml || true

# Delete ConfigMap
echo "Deleting ConfigMap..."
kubectl delete -f k8s/app-configmap.yaml || true

# Delete secrets
echo "Deleting secrets..."
kubectl delete -f k8s/db-secret.yaml || true
kubectl delete -f k8s/api-keys-secret.yaml || true
kubectl delete -f k8s/app-secrets.yaml || true

# Delete RBAC configurations
echo "Deleting RBAC configurations..."
kubectl delete -f k8s/frontend-rbac.yaml || true
kubectl delete -f k8s/backend-rbac.yaml || true

# Delete namespace
echo "Deleting namespace..."
kubectl delete -f k8s/namespace.yaml || true

echo "Cleanup completed!"
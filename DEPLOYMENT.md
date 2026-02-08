# Todo AI Chatbot - Deployment Guide

This guide explains how to deploy the Todo AI Chatbot application using Docker and Kubernetes.

## Prerequisites

- Docker installed on your machine
- Kubernetes cluster (Minikube, Kind, or cloud-based)
- kubectl configured to connect to your cluster

## Deployment Steps

### 1. Build Docker Images

First, build the Docker images for both frontend and backend:

```bash
# Build frontend image
cd frontend
docker build -t todo-frontend:latest .
cd ..

# Build backend image
cd backend
docker build -t todo-backend:latest .
cd ..
```

### 2. Push Images to Registry (if using remote cluster)

If you're deploying to a remote Kubernetes cluster, push the images to a container registry:

```bash
# Tag images
docker tag todo-frontend:latest <your-registry>/todo-frontend:latest
docker tag todo-backend:latest <your-registry>/todo-backend:latest

# Push images
docker push <your-registry>/todo-frontend:latest
docker push <your-registry>/todo-backend:latest
```

For local clusters like Minikube, you can load the images directly:

```bash
# For Minikube
minikube image load todo-frontend:latest
minikube image load todo-backend:latest
```

### 3. Update Secret Values

Before deploying, update the Kubernetes secret files with your actual values:

1. Encode your actual values using base64:
   ```bash
   echo -n 'your-database-url' | base64
   echo -n 'your-openai-api-key' | base64
   echo -n 'your-better-auth-secret' | base64
   ```

2. Update the corresponding values in:
   - `k8s/db-secret.yaml`
   - `k8s/api-keys-secret.yaml`
   - `k8s/app-secrets.yaml`

### 4. Deploy to Kubernetes

Deploy the application to your Kubernetes cluster:

```bash
# Create the namespace
kubectl apply -f k8s/namespace.yaml

# Apply all Kubernetes manifests
kubectl apply -f k8s/
```

### 5. Verify Deployment

Check that all resources are created and running:

```bash
# Check pods
kubectl get pods -n todo-chatbot

# Check services
kubectl get services -n todo-chatbot

# Check deployments
kubectl get deployments -n todo-chatbot

# Check ingress
kubectl get ingress -n todo-chatbot
```

### 6. Access the Application

If using Minikube, get the IP address:

```bash
minikube ip
```

Then access the application at `http://<minikube-ip>` or configure your hosts file to point `todo-chatbot.local` to the Minikube IP.

## Local Development with Docker Compose

For local development, you can use Docker Compose:

```bash
# Set environment variables
export OPENAI_API_KEY=your_openai_key
export BETTER_AUTH_SECRET=your_better_auth_secret

# Start the services
docker-compose up
```

The application will be accessible at `http://localhost:3000`.

## Cleanup

To remove the application from Kubernetes:

```bash
kubectl delete namespace todo-chatbot
```

## Troubleshooting

1. If pods are not starting, check the logs:
   ```bash
   kubectl logs -n todo-chatbot <pod-name>
   ```

2. If services are not accessible, verify the ingress controller is running:
   ```bash
   kubectl get pods -n ingress-nginx
   ```

3. For Minikube, ensure the ingress addon is enabled:
   ```bash
   minikube addons enable ingress
   ```
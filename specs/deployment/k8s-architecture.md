# Kubernetes Architecture Specification for Todo AI Chatbot

## Overview
This document outlines the Kubernetes architecture for deploying the Todo AI Chatbot application consisting of a Next.js frontend, FastAPI backend, and external Neon PostgreSQL database.

## Architecture Diagram
```
┌─────────────────────────────────────────────────────────────┐
│                    Minikube Cluster                         │
│  ┌─────────────────┐    ┌─────────────────────────────────┐ │
│  │   Frontend      │    │            Backend              │ │
│  │   (Next.js)     │    │          (FastAPI)              │ │
│  │                 │    │                                 │ │
│  │  Service:       │    │  Service:                       │ │
│  │  LoadBalancer   │◄──►│  ClusterIP                      │ │
│  └─────────────────┘    └─────────────────────────────────┘ │
│         │                              │                     │
│         ▼                              ▼                     │
│  ┌─────────────────┐    ┌─────────────────────────────────┐ │
│  │   Ingress       │    │        Database Connection    │ │
│  │                 │    │        (Neon PostgreSQL)      │ │
│  │                 │    │                                 │ │
│  └─────────────────┘    └─────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## Components

### 1. Frontend Deployment
- **Application**: Next.js application serving the Todo AI Chatbot UI
- **Deployment Strategy**: RollingUpdate
- **Replicas**: 1 (can be scaled based on load)
- **Resources**: 
  - CPU: 100m request, 200m limit
  - Memory: 128Mi request, 256Mi limit
- **Environment Variables**:
  - BACKEND_API_URL: URL of the backend service
  - NEXT_PUBLIC_BETTER_AUTH_URL: Better Auth configuration

### 2. Frontend Service
- **Type**: LoadBalancer (for local Minikube access)
- **Port**: 3000 (Next.js default)
- **Target Port**: 3000

### 3. Backend Deployment
- **Application**: FastAPI application providing Todo API and AI chatbot functionality
- **Deployment Strategy**: RollingUpdate
- **Replicas**: 1 (can be scaled based on load)
- **Resources**:
  - CPU: 100m request, 300m limit
  - Memory: 256Mi request, 512Mi limit
- **Environment Variables**:
  - DATABASE_URL: Connection string for Neon PostgreSQL
  - OPENAI_API_KEY: API key for OpenAI integration
  - BETTER_AUTH_SECRET: Secret for Better Auth

### 4. Backend Service
- **Type**: ClusterIP (internal communication only)
- **Port**: 8000 (FastAPI default)
- **Target Port**: 8000

### 5. Database Connection
- **External Service**: Neon PostgreSQL database
- **Connection Method**: External connection from Kubernetes pods
- **Security**: Encrypted connection using SSL

### 6. Secrets
- **Database Credentials**: DATABASE_URL
- **API Keys**: OPENAI_API_KEY, BETTER_AUTH_SECRET
- **Storage**: Kubernetes Secrets

### 7. ConfigMap
- **Application Configuration**: Non-sensitive configuration values
- **Backend URL**: For frontend to communicate with backend

## Networking

### Service Discovery
- Frontend communicates with backend using internal DNS: `backend-service.<namespace>.svc.cluster.local`
- Backend connects to Neon database using external connection string

### Ingress (Optional)
- Path-based routing for frontend and backend
- Potential TLS termination
- CORS configuration for frontend-backend communication

## Security Considerations

### Network Policies
- Restrict traffic between frontend and backend
- Limit external access to frontend service only

### Secrets Management
- Store sensitive data in Kubernetes Secrets
- Mount secrets as environment variables or volumes
- Never commit secrets to version control

## Scaling Considerations

### Horizontal Pod Autoscaler
- CPU and memory-based scaling
- Custom metrics for AI workload

### Resource Allocation
- Right-size containers for optimal cost-performance
- Set appropriate requests and limits

## Monitoring and Logging
- Standard Kubernetes monitoring stack
- Application-level logging
- Health checks and readiness probes
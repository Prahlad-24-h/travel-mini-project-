# Travel Microservices Project

## Overview
This project demonstrates a microservices-based travel website deployed using Docker and Kubernetes.

## Services
- Destination Service
- Booking Service
- Frontend Service

## Tech Stack
- Python (FastAPI)
- Docker
- Kubernetes (Minikube)
- Git

## How to Run

### Start Minikube
minikube start --driver=docker

### Build Images
docker build -t destination-service ./destination
docker build -t booking-service ./booking
docker build -t frontend-service ./frontend

### Deploy
kubectl apply -f k8s/

### Access
minikube service frontend-service

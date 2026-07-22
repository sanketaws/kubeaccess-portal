# KubeAccess Portal

A self-service portal for Kubernetes Dashboard access.

## Features

- User Registration
- Login
- Generate Kubernetes Dashboard Token
- Read-Only RBAC
- FastAPI Backend
- SQLite Database
- Docker Support
- Kubernetes Deployment

## Tech Stack

- FastAPI
- SQLite
- Kubernetes Python Client
- Bootstrap
- Docker

###########################
Project Flow 
##########################

git@github.com:sanketaws/kubeaccess-portal.git

                    User Browser
                         |
                         |
                    Ingress / NodePort
                         |
                         |
              +---------------------+
              | KubeAccess Portal   |
              | FastAPI Pod         |
              +---------------------+
                         |
                         |
                  Kubernetes Service
                         |
                         |
              +---------------------+
              | PostgreSQL Pod      |
              | StatefulSet         |
              +---------------------+
                         |
                         |
                    PVC Storage
                         |
                         |
              +---------------------+
              | Kubernetes API      |
              +---------------------+
                         |
                         |
          Create ServiceAccount + RBAC + Token
                         |
                         |
              Kubernetes Dashboard


Phase 2: Build FastAPI Backend Container

Now we will create the application that connects to PostgreSQL.

Architecture:

             Browser
                |
                |
          FastAPI Service
                |
                |
          FastAPI Pod
                |
                |
    postgres-service:5432
                |
                |
        PostgreSQL Pod  

🚀 Phase 3 - Connect FastAPI to PostgreSQL

This is where our application becomes useful.

Current architecture:

                    Browser
                       │
                       ▼
               FastAPI Service
                       │
                       ▼
                 FastAPI Pod
                       │
        postgres-service:5432
                       │
                       ▼
                PostgreSQL Pod            

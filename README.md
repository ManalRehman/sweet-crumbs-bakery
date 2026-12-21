# Sweet Crumbs Bakery Management System

A small full-stack bakery inventory app for a Docker / Docker Compose / AWS Load Balancer lab.

## Stack
- Frontend: plain HTML, CSS, JavaScript
- Backend: Python Flask REST API
- Database: MySQL 8
- Docker Compose: backend + database (frontend is served by Flask)

## Run locally with Docker
1. Install Docker Desktop / Docker Engine and Docker Compose.
2. In this folder, copy `.env.example` to `.env`.
3. Start:
   ```bash
   docker compose up -d --build
   docker compose ps
   ```
4. Open `http://localhost:5000`.
5. Health check: `http://localhost:5000/health`
6. Products API: `http://localhost:5000/api/products`

## Persistence test
Add a product through the UI, then:
```bash
docker compose down
docker compose up -d
```
The product should remain because MySQL uses the named volume `bakery_data`.
Do **not** use `docker compose down -v` for the persistence demo; `-v` deletes the named volume.

## AWS notes
- Allow inbound TCP 5000 from the Load Balancer security group to the instance security group.
- Target group health check path: `/health`, protocol HTTP, port traffic port (5000).
- The instance must run `docker compose up -d --build` in this directory before target-group health checks become healthy.
- For a two-instance demo, each instance has its own database unless you deliberately configure a shared database. Seed data is identical at first, but changes made on one instance won't appear on the other.

## Important
This is a fresh starter project. It is not a copy of files from your terminated EC2 instances. Keep a backup of this folder and your `.env` locally.

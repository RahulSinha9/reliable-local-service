# Reliable Local Service

A lightweight HTTP service built with Python FastAPI and Docker Compose. This project demonstrates containerization, health monitoring, restart configuration, and automated tests.

## Prerequisites

- Docker Desktop or Docker Engine
- Docker Compose v2
- Python 3.12 (only needed to run tests on the host)

## Start the service

```bash
docker compose up -d --build
```

The service is available at http://localhost:8000.

## API endpoints

- `GET /` — returns service information.
- `GET /health` — returns HTTP 200 and a health status.

Check them:

```bash
curl -i http://localhost:8000/
curl -i http://localhost:8000/health
```

## Check container status and logs

```bash
docker compose ps
docker compose logs -f app
```

Wait for the container health status to become `healthy`.

## Run tests

Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

## Crash recovery check

The container uses `restart: unless-stopped`. To simulate an unexpected process exit:

```bash
docker exec reliable-local-service sh -c 'kill -9 1'
```

Then inspect the container and logs:

```bash
docker compose ps
docker compose logs app
curl http://localhost:8000/health
```

Docker should restart the container after its main process exits. Note that a Docker healthcheck only marks a container unhealthy; it does not itself restart an unhealthy container.

## Stop the service

```bash
docker compose down
```

## Reliability features

- Runs as a non-root user inside the container.
- Docker healthcheck probes `/health`.
- Restart policy handles unexpected container exits.
- Automated tests cover both HTTP endpoints.
- One-command startup with Docker Compose.

## Known limitations

- No persistent database or external dependencies.
- No metrics, centralized logging, or alerting.
- Single container; no high availability.
- No zero-downtime deployment strategy.

## Future improvements

Add structured logs, Prometheus metrics, alerting, CI automation, and a rolling deployment strategy.

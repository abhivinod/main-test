# main-test

Minimal Python FastAPI web application.

## Endpoints
- `GET /` -> `{"status": "deployed"}`

## Local Development
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

## Docker
```bash
docker build -t fastapi-app .
docker run -p 8080:8080 fastapi-app
```

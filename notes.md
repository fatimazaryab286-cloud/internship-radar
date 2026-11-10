# Day 11: FastAPI health endpoint
Date: 2026-11-09

## Environment
- Python,fastapi,uvicorn
- Global Python env used. A venv was blocked by Windows Application Control (error: ensurepip status 101).
- PowerShell: `Set-ExecutionPolicy Unrestricted -Scope Process` (this terminal session only)
- VS Code interpreter set to the global Python path
- Python I'm actually running 

## Run
`uvicorn main:app --reload`

## Tests
| Request | I expected | Actual | Why |
|---|---|---|---|
| GET /health | 200 and {"status": "healthy"} | 200, {"status": "healthy"} | A function is registered for GET on /health and returns a dict, which FastAPI turns into JSON |
| GET /undefined | an error (vague, no code predicted) | 404, {"detail": "Not Found"} | No route is defined for /undefined |
| POST /health | an error (vague, no code predicted) | 405 Method Not Allowed | /health exists, but only for GET |

## What I learned
- 404 means the path isn't registered. 405 means the path exists, but not for that method.
- One thing that surprised me: Nothing major, but the venv blocker took most of my time.

## Mistakes / blockers
- I installed fastapi and uvicorn globally before realizing I'd meant to use a virtual environment. That's how I learned the difference between a global install and a per-project one.
- From now on I'll predict specific status codes before running.
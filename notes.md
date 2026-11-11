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

#Day 12: Listing model and endpoints
#Date: 2026-11-11

## What I built
- `models.py`: `Listing` with title, company, location, url (`HttpUrl`), posted_date (`datetime.date`)
- `main.py`: 5 hardcoded listings converted with `[Listing(**job) for job in listings]`
- `GET /listings/{listing_id}`: returns one listing, 404 if the id doesn't exist
- `GET /listings`: returns all listings
- `/docs` shows both endpoints

## Tests
| Request | I expected | Actual | Why |
|---|---|---|---|
| GET /listings/1 | first listing, 200 | first listing | ID 1 is index 0 |
| GET /listings/999 | 404 | validation error | valid integer, but no such listing |
| GET /listings/abc | 422 | validation error | FastAPI can't convert "abc" to int |
| GET /listings | 200 and the full list | full list |Route returns the list. FastAPI makes it JSON
| POST /listings | 405 | 405,not registered | the path exists, but only for GET |


## What I learned
- A Pydantic model defines the fields and types, and validates data against them.
- Using `HttpUrl` and `date` means Pydantic rejects a bad URL or date. 
- 422 means wrong input type. 404 means the type was fine but the item doesn't exist.
- IDs start at 1 and indexes at 0, so I subtract 1. The `listing_id < 1` check matters because index -1 would return the last item.


## Mistakes / blockers
- Used `not in len(listings)`, but `len()` returns an integer.
- Used `|` instead of `or`.
- Retrieved the object before validating the ID.
- Tried to return an object with invalid dictionary syntax.

## Open questions
- IDs are list positions. What breaks if a listing is removed?
- Try `response_model` and drop the `{"listing": ...}` wrapper.
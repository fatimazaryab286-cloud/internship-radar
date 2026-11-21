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

# Day 13: SQL by hand
Date: 2026-11-13

## What I did
- Created `companies` and `listings` tables and inserted 3 companies and 10 listings (practice data).
- Wrote queries for:
  - `LIKE` filter to find listings containing "Python".
  - `ORDER BY` to show listings newest to oldest.
  - `GROUP BY` to count listings per company.
  - `INNER JOIN` to show listing titles with their company names.
- Organized the SQL script into three sections: table creation, data insertion, and queries.

## Predictions
| Query | I expected | Actual | Why |
|---|---|---|---|
| GROUP BY count per company | Three rows, with counts of 2, 3 and 5 | 2, 3 and 5 | Three companies with different listing counts. `GROUP BY` puts rows with the same `company_id` into one group, and `COUNT(*)` counts the rows in each group. |

## What I learned
- **GROUP BY:** groups rows that share a value in a column, so aggregate functions like `COUNT()` calculate a result for each group.
- **JOIN:** combines related rows from two tables using a matching column. Here, `companies.id` matches `listings.company_id`.
- **Surprise:** `ORDER BY` only sorts the results. It doesn't group them. And `COUNT(*)` without `GROUP BY` counts all matching rows together.

## Mistakes / blockers
- Used `COUNT(*)` with `ORDER BY company_id` instead of `GROUP BY company_id`, so SQLite returned one total count of 10.
- Added an extra closing parenthesis in the `LIKE` query.

## Check
- Rewrote all 4 queries from a blank page 
- Can explain `GROUP BY` in one sentence

## Open questions
- Does `LIKE` ignore case in SQLite, and does Postgres behave the same way?
- What does `LEFT JOIN` change compared to `INNER JOIN`?


# Day 14: The database inside the app
Date: 2026-11-19

## Environment
- SQLAlchemy version: 2.0.58 (installed globally)
- Installing failed first: `greenlet` needed a C++ compiler to build (no prebuilt wheel for my Python 3.9 / old pip).
  Fix I used: upgraded pip and installed with `--no-deps`
- `pip.exe` is blocked by Application Control. Always use `python -m pip`, `python -m pytest` and `python -m ruff`.
- TODO before Day 25: upgrade Python (3.9 is old, newer packages are dropping support)

## What I built
- Files: `database.py` (engine, session, base), `models.py` (SQLAlchemy tables), `schemas.py` (Pydantic), `seed.py`, `main.py`
- Tables: `company` (id, name, website), `listings` (listing_id, company_id, title, location, url, posted_date), linked by the `company_id` foreign key referencing `company.id`
- Relationships defined on both models with `relationship()` and `back_populates`
- Seed script inserts 3 companies and 3 listings
- `GET /listings` and `GET /listings/{id}` now read from the database, no hardcoded list in `main.py`

## Why two kinds of models
- SQLAlchemy model: defines the database table structure, columns and relationships, and represents rows as Python objects.
- Pydantic schema: defines and validates the shape of the data the API sends and receives.

## Tests
| What I did | I expected | Actual | Why |
|---|---|---|---|
| Ran the seed script twice | duplicate records inserted | first run succeeded, second run not verified | seed script has no duplicate prevention |
| Restarted the server, called GET /listings | all saved listings still appear | all 3 listings appeared | the endpoint reads from the SQLite file |
| Compared API output with rows in sqlite3 | same records | verified 3 records in SQLite Viewer and the API | FastAPI reads from the same database |
| GET /listings/999 | 404 | not specifically verified | no matching row, so the endpoint raises a 404 |
| GET /listings/abc | 422 | not specifically verified | FastAPI validates the path parameter as an integer |

## What I learned
- Engine: manages the connection to the database. Session: lets the app run queries and work with records.
- `listing_id - 1` is no longer needed: I search the database by the real id instead of using a list position.
- Surprise: `Base.metadata.create_all()` creates missing tables but doesn't update existing ones. I had to delete the old database after adding the `url` column. Day 20 (migrations) solves this.

## Mistakes / blockers
- Passed multiple objects to `session.add_all()` instead of one list.
- Old SQLite database didn't have the newly added `url` column.
- Typo in `seed.py`: `rom` instead of `from`.
- Confused SQLAlchemy model classes with Python lists.
- Needed practice with `session.execute()`, `.scalars()`, `.all()` and `.first()`.

## Still to fix (from code review)
- Use the Pydantic schema as `response_model` (it is imported but unused)
- Change `async def` to `def` (blocking database calls)
- `seed.py`: company ids are hardcoded (1, 2, 3) instead of coming from the relationship, and a second run duplicates rows
- `/listings` returns a list but `/listings/{id}` returns `{"listing": ...}`, so make the shapes consistent

## Open questions
- How can I prevent duplicate records when running `seed.py` more than once?
- How do database migrations work?
- How do I use relationships to get a company together with its listings in a query?
- How should I manage sessions with FastAPI dependencies?
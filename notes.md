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


# Day 15: Tests first
Date: 2026-11-21 to 2026-12-01

## Environment
- Installed with `python -m pip`: pytest, httpx, ruff (`pip.exe` is blocked by Application Control, so I use `python -m pytest` and `python -m ruff`)

## What I built
- `TESTS.md` with 5 Given/When/Then criteria: empty database, listing that exists, missing listing, non-numeric id, wrong method
- `test_main.py` with a pytest suite that uses its own temporary SQLite database
- `get_db` dependency in `main.py`, so tests can swap the database with `app.dependency_overrides`
- Fixtures:
  - `create_session`: makes a temporary database file with `tmp_path`, creates the tables, yields the session factory, disposes the engine afterwards
  - `create_client`: overrides `get_db` and yields a `TestClient`, then clears the override
  - `create_data`: adds one company and one listing, linked with the relationship

## Tests
| Criterion | I expected | Actual | Why |
|---|---|---|---|
| GET /listings/999 | 404 | passed | no row with that id, so the endpoint raises 404 |
| GET /listings (empty database) | 200 and [] | passed | the path exists, and the collection is just empty |
| GET /listings/abc | 422 | passed | FastAPI can't convert "abc" to an integer |
| POST /listings | 405 | passed | the path exists, but only for GET |
| GET /listings/1 (seeded listing) | 200 and the title "Python Intern" | in progress | needs the `create_data` fixture |
Deliberate failure (changed an assert, watched it go red)

## What I learned
- A fixture is a function that prepares something for a test. A test or another fixture asks for it by writing its name as a parameter, and receives whatever it yielded.
- A client (`TestClient`) is a fake browser that sends requests to the app without starting a server.
- `tmp_path` gives each test a fresh temporary folder, so every test starts with a fresh database.
- `dependency_overrides` lets a test replace the app's database session with the test one.
- 404 means no such path or item, 405 means the path exists but not for that method, 422 means the input has the wrong type.
- An empty collection returns 200 and `[]`, not 404.
- Surprise: the fixture's parameter name must match the fixture function's name, not a local variable inside it.

## Mistakes / blockers
- Wrote my first test from the docs example (wrong path, `response.json` without parentheses, relative import)
- Nested one fixture inside another, so pytest couldn't find it
- A fixture needs to yield something for the others to use
- Used a local variable name as a parameter instead of the fixture's name
- `session.add_all` takes one list, and `session.commit` needs parentheses
- Forgot to attach the listing to the company, so the required `company_id` was empty
- Typos in a fixture name and in the URL (`{1}` instead of `1`)
- Expected 404 for an empty database. The right answer was 200 and an empty list.
- Wrote 400 for a non-numeric id, but FastAPI returns 422

## Known limitation
- Importing `main` still runs `create_all` on the real `listings.db`. The tests don't use its data, but the file can be re-created on import. Day 20 (Alembic) removes this.

## Still to fix (from the Day 14 review)
- Use the Pydantic schema as `response_model` (it is imported but unused)
- Change `async def` to `def` (blocking database calls)
- `seed.py`: handle a second run without duplicates
- `/listings` returns a list but `/listings/{id}` returns `{"listing": ...}`, so make the shapes consistent
- TESTS.md Test 2 mentions the company name, which the API doesn't return yet

## Check
- All tests pass with `python -m pytest`
- `python -m ruff check` clean

-Systems Limited excluded:its hiring platform restricts any kind of crawling or scraping.

-Arbisoft excluded: its hiring platform's terms prohibit scraping without written permission.

# API Research — Internship Radar

## 1. Objective

The purpose of this research is to identify how different companies expose their published job listings through APIs.

We are researching two platforms:

- Greenhouse
- Lever

Our goal is to collect job data from these platforms and eventually convert it into our application's existing `Listing` model.

---

## 2. Companies and API Sources

| Company | Platform | Board/Site Identifier |
|---|---|---|
| Cloudflare | Greenhouse | cloudflare |
| SpaceX | Greenhouse | spacex |
| Palantir | Lever | palantir |

### Cloudflare

**Platform:** Greenhouse

**API endpoint:**
`https://boards-api.greenhouse.io/v1/boards/cloudflare/jobs?content=true`

**Fixture:** `fixtures/cloudflare_greenhouse.json`

**Important observations:**
- The API returns published job listings in JSON format.
- `content=true` includes job descriptions and additional office and department information.
- The response contains fields such as `title`, `company_name`, `absolute_url`, and `first_published`.
- Some location information may be available through custom metadata. For example, Cloudflare's `Job Posting Location` metadata contains geographic information, while `location.name` can describe the work arrangement.

### SpaceX

**Platform:** Greenhouse

**Careers page:**
`https://www.spacex.com/careers/jobs`

**Example job page:**
`https://job-boards.greenhouse.io/spacex/jobs/8845089002`

**API endpoint:**
`https://boards-api.greenhouse.io/v1/boards/spacex/jobs?content=true`

**Fixture:** `fixtures/spacex_greenhouse.json`

**Important observations:**
- The SpaceX job page is hosted on Greenhouse.
- The board identifier is `spacex`.
- The API follows the same endpoint structure as Cloudflare.
- We can use the same general extraction approach for both Greenhouse companies.

### Palantir

**Platform:** Lever

**Example job page:**
`https://jobs.lever.co/palantir/1b6f1d82-d459-4dea-8bc2-8d2ffe6f881a`

**API endpoint:**
`https://api.lever.co/v0/postings/palantir?mode=json`

**Fixture:** `fixtures/palantir_lever.json`

**Important observations:**
- The API returns an array of published job postings.
- Each object represents an individual job.
- The `palantir` portion of the endpoint identifies the company's Lever site.
- The `id` field uniquely identifies an individual posting.
- We verified that the API response contains the same job as our original careers-page example.

The matching job has:

- Title: `Forward Deployed Software Engineer, Internship`
- Country: `FR`
- Workplace type: `onsite`

---

## 3. Mapping API Fields to Our Listing Model

Our existing Listing model contains:

- `title`
- `company`
- `location`
- `url`
- `posted_date`

Different platforms use different field names for similar information.

### Greenhouse Mapping

| Listing field | Greenhouse field |
|---|---|
| title | `title` |
| company | `company_name` |
| location | `location.name` or relevant location metadata |
| url | `absolute_url` |
| posted_date | `first_published` |

**Important:** Location needs to be inspected carefully. Some companies expose geographic locations through custom metadata rather than `location.name`.

### Lever Mapping

| Listing field | Lever field |
|---|---|
| title | `text` |
| company | Known company name (`Palantir`) |
| location | `categories.location` |
| url | `hostedUrl` |
| posted_date | `createdAt` |

**Important:** Lever's `createdAt` is a Unix timestamp in milliseconds. It needs conversion into a readable date before storing it in our database.

---

## 4. Additional Useful Fields

We may need more than the five fields in our current Listing model.

### Greenhouse

- `id`: Unique job posting identifier.
- `updated_at`: Last update timestamp.
- `departments`: Department information.
- `offices`: Office information.
- `content`: Job description in HTML.
- `metadata`: Additional custom fields.

### Lever

- `id`: Unique job posting identifier.
- `categories.commitment`: Employment type.
- `categories.team`: Team information.
- `categories.department`: Department information.
- `workplaceType`: Remote, hybrid, or onsite.
- `descriptionPlain`: Job description without HTML.
- `applyUrl`: Application page URL.
- `country`: Two-letter country code.

---

## 5. API Rules and Limitations Checked

### Greenhouse

- Public job listing GET requests do not require authentication.
- The application submission POST endpoint requires authentication.
- Requests may be rate-limited.

### Lever

- The Postings API provides access to published job postings.
- It supports retrieving individual postings and lists of postings.
- It supports pagination.
- It does not provide full-text searches across all open jobs.
- Application submission requires an API key.

### Our approach

- Use the published-job GET endpoints.
- Avoid unnecessary repeated requests.
- Do not submit applications through these APIs.
- Keep saved JSON responses as fixtures for offline development and testing.

---

## 6. Saved JSON Fixtures

Our project currently contains:

```text
internship-radar/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── test_main.py
│
└── fixtures/
    ├── cloudflare_greenhouse.json
    ├── spacex_greenhouse.json
    └── palantir_lever.json
```

These fixtures allow us to develop and test our data extraction logic without repeatedly requesting external APIs.

---

## 7. Research Conclusion

We identified two different job board platforms and successfully retrieved published job data from three companies.

Although Greenhouse and Lever organize their JSON responses differently, both provide the information needed to populate our common Listing model.

The next development phase will involve building a parser for each platform and converting their responses into a consistent format that our application can use.

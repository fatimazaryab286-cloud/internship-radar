from fastapi import FastAPI,HTTPException
from models import Listing 
app=FastAPI()
listings=[

    {
    "title":"python Backened developer intern",
    "company":"TechNova solutions",
    "location":"Remote,Pakistan",
    "url":"https://example.com/jobs/python-backend-intern",
    "posted_date":"2026-11-08"
    },
    {
    "title": "Junior Django Developer",
    "company": "CodeCraft Technologies",
    "location": "Lahore, Pakistan",
    "url": "https://example.com/jobs/django-developer",
    "posted_date": "2026-11-07"
    },
    {
    "title": "FastAPI Developer Intern",
    "company": "CloudStack Labs",
    "location": "Islamabad, Pakistan",
    "url": "https://example.com/jobs/fastapi-intern",
    "posted_date": "2026-11-09"
    },
    {
        "title": "Python Automation Intern",
        "location": "Remote",
        "company": "AutomateX",
        "url": "https://example.com/jobs/python-automation",
        "posted_date": "2026-11-05"
    },
    {
        "title": "Backend Engineering Intern",
        "location": "Karachi, Pakistan",
        "company": "DevSphere",
        "url": "https://example.com/jobs/backend-intern",
        "posted_date": "2026-11-10"
    }
 ]
jobpostings = [Listing(**job) for job in listings]
@app.get("/listings")
async def get_listings():
    return jobpostings
@app.get("/listings/{listing_id}")

async def read_listings(listing_id:int):
    if listing_id>len(listings) or listing_id<1:
        raise HTTPException(status_code=404, detail="not found")
    actual_listing=jobpostings[listing_id-1]

    return{"listing":actual_listing}

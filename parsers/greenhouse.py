from datetime import datetime

def parse_greenhouse_job(job):

    location=None
    for search in job["metadata"]:
        if search["name"]=="Job Posting Location":
            location= search["value"]
            break
    if location is not None:
       location = ", ".join(location)

    posted_date = datetime.fromisoformat(
        job["first_published"]
    ).date()
    return{
        "title":job["title"],
        "url":job["absolute_url"],
        "company":job["company_name"],
        "posted_date":posted_date,
        "location":location
    }

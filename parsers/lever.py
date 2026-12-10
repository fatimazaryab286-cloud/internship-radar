from datetime import datetime,timezone



def parse_lever_job(job):
    posted_date = datetime.fromtimestamp(
    job["createdAt"] / 1000,
    tz=timezone.utc
).date() 
    return{
        "title":job["text"],
        "url":job["hostedUrl"],
        "company":"Palantir",
        "location": job["categories"]["location"],
        "posted_date":posted_date
    }
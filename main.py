from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Joblistings

Base.metadata.create_all(engine)
app=FastAPI()


@app.get("/listings")
def get_listings(session:Session=Depends(get_db)):
    query = select(Joblistings)
    result = session.execute(query)
    lastresult=result.scalars().all()
    return lastresult
@app.get("/listings/{listing_id}")
def read_listings(listing_id: int,session:Session=Depends(get_db)):
    query = select(Joblistings).where(
    Joblistings.listing_id == listing_id
        )

    result = session.execute(query)
    actual_listing = result.scalars().first()

    if actual_listing is None:
        raise HTTPException(
            status_code=404,
            detail="Not found"
            )

    return {"listing": actual_listing}

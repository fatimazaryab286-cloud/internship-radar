from fastapi import FastAPI,HTTPException
from schemas import Listing
from models import Company,Joblistings
from sqlalchemy import select
from database import Base,engine,SessionFactory

Base.metadata.create_all(engine)
app=FastAPI()

@app.get("/listings")
async def get_listings():
    with SessionFactory() as session:
        query = select(Joblistings)
        result = session.execute(query)
        lastresult=result.scalars().all()
    return lastresult
@app.get("/listings/{listing_id}")
async def read_listings(listing_id: int):
    with SessionFactory() as session:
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

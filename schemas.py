import datetime

from pydantic import BaseModel, HttpUrl


class Listing(BaseModel):
    title:str
    company:str
    location:str
    url:HttpUrl
    posted_date:datetime.date



from pydantic import BaseModel,HttpUrl
import datetime

class Listing(BaseModel):
    title:str
    company:str
    location:str
    url:HttpUrl
    posted_date:datetime.date



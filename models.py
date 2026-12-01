import datetime
from typing import Optional

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Company(Base):
    __tablename__='company'
    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column()
    website:Mapped[Optional[str]]

    listings: Mapped[list["Joblistings"]] = relationship(back_populates="company")

class Joblistings(Base):
    __tablename__='listings'
    listing_id:Mapped[int]=mapped_column(primary_key=True)
    company_id:Mapped[int]=mapped_column(ForeignKey('company.id'))
    title:Mapped[str]=mapped_column()
    location:Mapped[str]=mapped_column()
    url:Mapped[str]=mapped_column()
    posted_date:Mapped[datetime.date]=mapped_column()

    company: Mapped["Company"] = relationship(back_populates="listings")


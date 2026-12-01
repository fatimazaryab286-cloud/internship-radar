import datetime

from database import SessionFactory
from models import Company, Joblistings

company1 = Company(
    name="Systems Limited",
    website="https://www.systemsltd.com"
)
listing1 = Joblistings(
    company_id=1,
    title="Python Intern",
    location="Lahore",
    url="https://example.com/jobs/backend-intern",
    posted_date=datetime.date.today()
)
company2 = Company(
    name="TechNova Pakistan",
    website="https://www.technova.com"
)
listing2 = Joblistings(
    company_id=2,
    title="python Backened developer intern",
    location="Remote,Pakistan",
    url="https://example.com/jobs/python-backend-intern",
    posted_date=datetime.date.today()
)
company3 = Company(
    name="CodeCraft Technologies",
    website="https://www.codecrafttechnologies.com"
)
listing3 = Joblistings(
    company_id=3,
    title="Junior Django Developer",
    location="Lahore",
    url="https://example.com/jobs/django-developer",
    posted_date=datetime.date.today()
)

with SessionFactory() as session:
 session.add_all([company1,company2,company3])
 session.add_all([listing1,listing2,listing3])
 session.commit()
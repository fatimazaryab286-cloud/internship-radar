from fastapi.testclient import TestClient
import pytest
from sqlalchemy import create_engine
from models import Company,Joblistings
from sqlalchemy.orm import sessionmaker
from database import Base
from models import Company,Joblistings
from main import app,get_db
import datetime

@pytest.fixture()
def create_session(tmp_path):
    file_path=tmp_path/ "test.db"
    engine=create_engine(f"sqlite:///{file_path}")
    Base.metadata.create_all(engine)
    test_session_factory=sessionmaker(engine)
    try:
        yield test_session_factory
    finally:
        engine.dispose()

@pytest.fixture()
def create_client(create_session):
    def test_db():
        test_session=create_session()

        try:
            yield test_session
        finally:
            test_session.close()

    app.dependency_overrides[get_db]=test_db
    client=TestClient(app)
    yield client
    app.dependency_overrides = {}

@pytest.fixture()
def create_data(create_session):
    with create_session() as session:
        company1 = Company(
        name="Systems Limited",
        website="https://www.systemsltd.com"
)
        listing1 = Joblistings(
        title="Python Intern",
        location="Lahore",
        url="https://example.com/jobs/backend-intern",
        posted_date=datetime.date.today(),
        company=company1
) 
        session.add(company1)
        session.add(listing1)
        session.commit()
    
    


def test_missing_listing_main(create_client):
    response=create_client.get("/listings/999")
    assert response.status_code==404


def test_empty_database(create_client):
    response=create_client.get("/listings")
    assert response.status_code==200
    assert response.json()==[]

def test_invalid_listing_main(create_client):
    response=create_client.get("/listings/abc")
    assert response.status_code==422

def test_invalid_method_main(create_client):
    response=create_client.post("/listings")
    assert response.status_code==405

def test_that_exists(create_client,create_data):
    response=create_client.get("/listings/1/")
    assert response.status_code==200



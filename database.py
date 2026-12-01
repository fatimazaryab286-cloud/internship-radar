from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


class Base(DeclarativeBase):
    pass

engine=create_engine("sqlite:///listings.db",echo=True)
SessionFactory=sessionmaker(engine)

def get_db():
        session=SessionFactory()
        try:
            yield session
        finally:
            session.close()
    
     
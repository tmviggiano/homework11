from sqlalchemy.engine import Engine
from app.database import Base, get_engine

def init_db(engine: Engine = None):
    if engine is None:
        engine = get_engine()
    Base.metadata.create_all(bind=engine)

def drop_db(engine: Engine = None):
    if engine is None:
        engine = get_engine()
    Base.metadata.drop_all(bind=engine)
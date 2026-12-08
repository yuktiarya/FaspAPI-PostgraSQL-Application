#Use to communicate with postgreSQL
"""
Python will interact with PostgreSQL directly without any FastAPI routes or endpoints
"""

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine #Database se connection istablish krne ke liye allow krta h 

#STEP1 - get the url from .env file
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
print(DATABASE_URL)

#STEP2 - Engine = the road to the Database(client-fastapi-session-postgresql)
engine = create_engine(DATABASE_URL)#creates the engine object
with engine.connect() as conn:
    version = conn.execute(text("SELECT version()")).scalar()
    print(f"Connected to {version.split(",")[0]}") #If you receive the version, it confirms that Python successfully connected to PostgreSQL.
    
#.all() -> every row
#.first() -> only the first row
#.scalar() -> only the first value of the first row

"""
DeclarativeBase is the Parent class from SQLALchemy that turn a normal python class into a database table

Declartive : You declare(describe) what a table looks like
Base       : It's the Parent class everything else built on top of this.
"""
class Base(DeclarativeBase):
    pass

class StudentDB(Base):
    __tablename__ = "student_records"
    id      = Column(String, primary_key=True)
    name    = Column(String(50), nullable=False)
    age     = Column(Integer, nullable=False)
    course  = Column(String(50), nullable=False)
    marks   = Column(Integer, nullable=False)
    email   = Column(String, unique=True, nullable=False)    
    
#bind=engine -> every session travels to this road
Base.metadata.create_all(bind=engine) #SQLAlchemy checks the metadata and creates the students table in your PostgreSQL database if it doesn't exist.
print("Table ready...")    


#Step 4: Session = One Visit, Open, do work, commit, close(A Session is an object provided by SQLAlchemy that manages database operations and transactions.)
SessionLocal = sessionmaker(bind=engine)
#sessionmaker()It is a factory function provided by SQLAlchemy -Jaise ek factory products banati hai, waise hi sessionmaker() database Session objects create karta hai.
#bind=engine tells every session created by this factory to use the specified engine.

db = SessionLocal() #SessionLocal() creates a new session object and stores it in the variable db.We use this db object to perform database operations.

if db.get(StudentDB, "S001") is None:
    db.add(StudentDB(id="S001",
                     name="Aarav Sharma",
                     age=25,
                     course = "Python",
                     marks=80,
                     email="Arav@example.com"))
    db.commit()

#Read it Back
"""for i in db.query(StudentDB).all():
    print(i.id, i.name, i.age, i.marks, i.course, i.email)"""
    
#Update
aarav = db.get(StudentDB, "S001")
aarav.course = "Django"
db.commit()
print(aarav.marks)
print(aarav.course)    
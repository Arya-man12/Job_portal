from sqlalchemy import Column,Integer,String
from app.core.database import Base
from sqlalchemy.orm import relationship
class User(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    email=Column(String,unique=True)
    application=relationship("Application",back_populates="users")
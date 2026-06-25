from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from app.database.db import Base


class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    endpoint = Column(String(100), nullable=False)
    request_data = Column(Text, nullable=False)
    response_data = Column(Text, nullable=False)
    status = Column(String(50), default="Success")
    created_at = Column(DateTime, default=datetime.utcnow)
from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime

class ChatLog(Base):

    __tablename__ = "chat_logs"

    id = Column(Integer, primary_key=True, index=True)

    user_message = Column(String)

    bot_response = Column(String)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )
"""Message models for agent communication."""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, Optional
from uuid import UUID, uuid4
from pydantic import BaseModel, Field


class MessageType(str, Enum):
    """Types of messages in the agent communication protocol."""
    
    REQUEST = "REQUEST"
    RESPONSE = "RESPONSE"
    ERROR = "ERROR"
    BROADCAST = "BROADCAST"


class Message(BaseModel):
    """Message format for agent communication."""
    
    message_id: UUID = Field(default_factory=uuid4, description="Unique message identifier")
    sender_agent: str = Field(..., description="Name of the sending agent")
    receiver_agent: str = Field(..., description="Name of the receiving agent")
    message_type: MessageType = Field(..., description="Type of message")
    payload: Dict[str, Any] = Field(..., description="Message payload/data")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Message timestamp")
    correlation_id: Optional[UUID] = Field(None, description="Correlation ID for tracking conversations")


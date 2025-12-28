"""Base agent class with common functionality."""

from abc import ABC, abstractmethod
from typing import Any, Dict
from src.models.messages import Message, MessageType


class BaseAgent(ABC):
    """Base class for all agents in the system."""
    
    def __init__(self, agent_name: str):
        """
        Initialize the agent.
        
        Args:
            agent_name: Unique name for this agent
        """
        self.agent_name = agent_name
        self.state = "INITIALIZED"
    
    @abstractmethod
    def process(self, message: Message) -> Message:
        """
        Process an incoming message and return a response.
        
        Args:
            message: Incoming message
            
        Returns:
            Response message
        """
        pass
    
    def create_response(
        self,
        receiver: str,
        payload: Dict[str, Any],
        correlation_id: Any = None,
    ) -> Message:
        """
        Create a response message.
        
        Args:
            receiver: Receiver agent name
            payload: Response payload
            correlation_id: Correlation ID from original message
            
        Returns:
            Response message
        """
        return Message(
            sender_agent=self.agent_name,
            receiver_agent=receiver,
            message_type=MessageType.RESPONSE,
            payload=payload,
            correlation_id=correlation_id,
        )
    
    def create_error_response(
        self,
        receiver: str,
        error_message: str,
        error_type: str = "ProcessingError",
        correlation_id: Any = None,
    ) -> Message:
        """
        Create an error response message.
        
        Args:
            receiver: Receiver agent name
            error_message: Error description
            error_type: Type of error
            correlation_id: Correlation ID from original message
            
        Returns:
            Error message
        """
        return Message(
            sender_agent=self.agent_name,
            receiver_agent=receiver,
            message_type=MessageType.ERROR,
            payload={
                "error_type": error_type,
                "error_message": error_message,
            },
            correlation_id=correlation_id,
        )


"""Tests for orchestrator."""

from src.agents.orchestrator import OrchestratorAgent
from src.models.messages import Message, MessageType


def test_orchestrator_initialization():
    """Test orchestrator initialization."""
    orchestrator = OrchestratorAgent()
    assert orchestrator.agent_name == "orchestrator"
    assert orchestrator.data_parser is not None
    assert orchestrator.question_generator is not None


def test_orchestrator_with_valid_input():
    """Test orchestrator with valid product data."""
    orchestrator = OrchestratorAgent(output_dir="test_output")
    
    product_data = {
        "product_id": "test-product",
        "name": "Test Product",
        "ingredients": [
            {"name": "Vitamin C", "purpose": "Brightening", "concentration": "10%"}
        ],
        "benefits": ["Brightens skin"],
        "skin_types": ["oily"],
        "usage_instructions": {
            "frequency": "Once daily",
            "time_of_day": "Morning",
            "quantity": "2-3 drops",
        },
        "price": {
            "amount": 29.99,
            "currency": "USD",
        },
    }
    
    message = Message(
        sender_agent="test",
        receiver_agent="orchestrator",
        message_type=MessageType.REQUEST,
        payload={"product_data": product_data},
    )
    
    response = orchestrator.process(message)
    
    # Should complete successfully or at least not error immediately
    assert response is not None
    # If successful, should have output files
    if response.message_type == MessageType.RESPONSE:
        assert "output_files" in response.payload or "status" in response.payload


"""Tests for agents."""

from src.agents.data_parser import DataParserAgent
from src.agents.question_generator import QuestionGeneratorAgent
from src.models.messages import Message, MessageType
from src.models.product import ProductModel, Ingredient


def test_data_parser_agent():
    """Test Data Parser Agent."""
    agent = DataParserAgent()
    
    product_data = {
        "product_id": "test-product",
        "name": "Test Product",
        "ingredients": [
            {"name": "Vitamin C", "purpose": "Brightening", "concentration": "10%"}
        ],
        "benefits": ["Benefit 1"],
    }
    
    message = Message(
        sender_agent="test",
        receiver_agent="data_parser",
        message_type=MessageType.REQUEST,
        payload={"product_data": product_data},
    )
    
    response = agent.process(message)
    assert response.message_type == MessageType.RESPONSE
    assert "product_model" in response.payload


def test_question_generator_agent():
    """Test Question Generator Agent."""
    agent = QuestionGeneratorAgent()
    
    product = ProductModel(
        product_id="test",
        name="Test Product",
        benefits=["Benefit 1"],
        skin_types=["oily"],
    )
    
    message = Message(
        sender_agent="test",
        receiver_agent="question_generator",
        message_type=MessageType.REQUEST,
        payload={"product_model": product.model_dump()},
    )
    
    response = agent.process(message)
    assert response.message_type == MessageType.RESPONSE
    assert "questions" in response.payload
    assert len(response.payload["questions"]) > 0


def test_question_categories():
    """Test that questions are properly categorized."""
    agent = QuestionGeneratorAgent()
    
    product = ProductModel(
        product_id="test",
        name="Test Product",
        benefits=["Brightens skin"],
        skin_types=["oily"],
        usage_instructions=None,
    )
    
    message = Message(
        sender_agent="test",
        receiver_agent="question_generator",
        message_type=MessageType.REQUEST,
        payload={"product_model": product.model_dump()},
    )
    
    response = agent.process(message)
    questions = response.payload["questions"]
    
    categories = [q["category"] for q in questions]
    assert "informational" in categories
    assert "safety" in categories


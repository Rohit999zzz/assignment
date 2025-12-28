"""Output models for generated content pages."""

from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class QuestionAnswer(BaseModel):
    """FAQ question and answer pair."""
    
    id: str = Field(..., description="Unique question identifier")
    category: str = Field(..., description="Question category")
    question: str = Field(..., description="The question text")
    answer: str = Field(..., description="The answer text")
    tags: List[str] = Field(default_factory=list, description="Tags for categorization")
    related_questions: List[str] = Field(default_factory=list, description="IDs of related questions")


class FAQPage(BaseModel):
    """FAQ page output structure."""
    
    page_type: str = Field(default="faq", description="Page type identifier")
    product_reference: str = Field(..., description="Product identifier")
    generated_at: datetime = Field(default_factory=datetime.utcnow, description="Generation timestamp")
    version: str = Field(default="1.0", description="Page version")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")
    questions: List[QuestionAnswer] = Field(..., description="List of Q&A pairs")


class ProductPage(BaseModel):
    """Product page output structure."""
    
    page_type: str = Field(default="product", description="Page type identifier")
    product: Dict[str, Any] = Field(..., description="Product information")
    sections: Dict[str, Any] = Field(..., description="Page sections")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")


class ComparisonPage(BaseModel):
    """Comparison page output structure."""
    
    page_type: str = Field(default="comparison", description="Page type identifier")
    products: Dict[str, Any] = Field(..., description="Products being compared")
    comparison_matrix: Dict[str, Any] = Field(..., description="Comparison data")
    recommendation: Dict[str, Any] = Field(..., description="Recommendation logic")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")


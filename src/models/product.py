"""Product data models with strong typing."""

from typing import List, Optional
from pydantic import BaseModel, Field, ConfigDict


class Ingredient(BaseModel):
    """Represents a product ingredient."""
    
    name: str = Field(..., description="Ingredient name")
    purpose: str = Field(..., description="Purpose/benefit of the ingredient")
    concentration: Optional[str] = Field(None, description="Concentration percentage or amount")


class UsageGuide(BaseModel):
    """Product usage instructions."""
    
    frequency: str = Field(..., description="How often to use (e.g., 'Once daily', 'Twice daily')")
    time_of_day: str = Field(..., description="When to apply (e.g., 'Morning', 'Evening', 'Both')")
    quantity: str = Field(..., description="Amount to use (e.g., '2-3 drops', 'Pea-sized amount')")
    additional_notes: List[str] = Field(default_factory=list, description="Additional usage instructions")


class Price(BaseModel):
    """Product pricing information."""
    
    amount: float = Field(..., description="Price amount")
    currency: str = Field(default="USD", description="Currency code")
    unit: Optional[str] = Field(None, description="Unit (e.g., 'per bottle', 'per oz')")


class ProductModel(BaseModel):
    """Internal representation of a product."""
    
    product_id: str = Field(..., description="Unique product identifier")
    name: str = Field(..., description="Product name")
    concentration: Optional[str] = Field(None, description="Main active ingredient concentration")
    skin_types: List[str] = Field(default_factory=list, description="Suitable skin types")
    ingredients: List[Ingredient] = Field(default_factory=list, description="List of ingredients")
    benefits: List[str] = Field(default_factory=list, description="Product benefits")
    usage_instructions: Optional[UsageGuide] = Field(None, description="Usage guide")
    side_effects: List[str] = Field(default_factory=list, description="Potential side effects")
    price: Optional[Price] = Field(None, description="Pricing information")
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "product_id": "glowboost-vitamin-c-serum",
                "name": "GlowBoost Vitamin C Serum",
                "concentration": "10%",
                "skin_types": ["oily", "combination", "normal"],
                "ingredients": [
                    {
                        "name": "Vitamin C",
                        "purpose": "Brightening and antioxidant protection",
                        "concentration": "10%"
                    }
                ],
                "benefits": ["Brightens skin", "Reduces dark spots", "Antioxidant protection"],
                "usage_instructions": {
                    "frequency": "Once daily",
                    "time_of_day": "Morning",
                    "quantity": "2-3 drops",
                    "additional_notes": ["Apply before sunscreen"]
                },
                "side_effects": ["Mild tingling on sensitive skin"],
                "price": {
                    "amount": 29.99,
                    "currency": "USD",
                    "unit": "per bottle"
                }
            }
        }
    )


"""Tests for data models."""

import pytest
from src.models.product import ProductModel, Ingredient, UsageGuide, Price


def test_ingredient_model():
    """Test Ingredient model creation."""
    ingredient = Ingredient(
        name="Vitamin C",
        purpose="Brightening",
        concentration="10%",
    )
    assert ingredient.name == "Vitamin C"
    assert ingredient.purpose == "Brightening"
    assert ingredient.concentration == "10%"


def test_usage_guide_model():
    """Test UsageGuide model creation."""
    usage = UsageGuide(
        frequency="Once daily",
        time_of_day="Morning",
        quantity="2-3 drops",
        additional_notes=["Apply before sunscreen"],
    )
    assert usage.frequency == "Once daily"
    assert len(usage.additional_notes) == 1


def test_price_model():
    """Test Price model creation."""
    price = Price(amount=29.99, currency="USD", unit="per bottle")
    assert price.amount == 29.99
    assert price.currency == "USD"


def test_product_model():
    """Test ProductModel creation."""
    product = ProductModel(
        product_id="test-product",
        name="Test Product",
        ingredients=[
            Ingredient(name="Ingredient 1", purpose="Purpose 1"),
        ],
        benefits=["Benefit 1", "Benefit 2"],
    )
    assert product.product_id == "test-product"
    assert len(product.ingredients) == 1
    assert len(product.benefits) == 2


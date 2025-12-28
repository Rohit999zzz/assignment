"""Tests for logic blocks."""

from src.models.product import ProductModel, Ingredient, Price
from src.logic_blocks.extraction import extract_benefits_list, extract_key_ingredients
from src.logic_blocks.transformation import benefits_to_copy, price_to_display_format
from src.logic_blocks.generation import generate_tagline, generate_summary


def test_extract_benefits_list():
    """Test benefit extraction."""
    product = ProductModel(
        product_id="test",
        name="Test",
        benefits=["Benefit 1", "Benefit 2"],
    )
    benefits = extract_benefits_list(product)
    assert len(benefits) == 2
    assert "Benefit 1" in benefits


def test_extract_key_ingredients():
    """Test key ingredient extraction."""
    product = ProductModel(
        product_id="test",
        name="Test",
        ingredients=[
            Ingredient(name="Ingredient 1", purpose="Purpose 1", concentration="10%"),
            Ingredient(name="Ingredient 2", purpose="Purpose 2"),
        ],
    )
    key_ingredients = extract_key_ingredients(product, max_count=1)
    assert len(key_ingredients) == 1
    assert key_ingredients[0].concentration == "10%"  # Should prioritize with concentration


def test_benefits_to_copy():
    """Test benefits to copy transformation."""
    benefits = ["Brightens skin", "Reduces spots"]
    copy = benefits_to_copy(benefits)
    assert "Brightens skin" in copy
    assert isinstance(copy, str)


def test_price_to_display_format():
    """Test price formatting."""
    price = Price(amount=29.99, currency="USD", unit="per bottle")
    formatted = price_to_display_format(price)
    assert "$29.99" in formatted
    assert "per bottle" in formatted


def test_generate_tagline():
    """Test tagline generation."""
    product = ProductModel(
        product_id="test",
        name="Test Product",
        concentration="10%",
        ingredients=[Ingredient(name="Vitamin C", purpose="Brightening")],
    )
    tagline = generate_tagline(product)
    assert isinstance(tagline, str)
    assert len(tagline) > 0


def test_generate_summary():
    """Test summary generation."""
    product = ProductModel(
        product_id="test",
        name="Test Product",
        ingredients=[Ingredient(name="Ingredient 1", purpose="Purpose 1")],
        benefits=["Benefit 1"],
    )
    summary = generate_summary(product, max_words=20)
    assert isinstance(summary, str)
    assert len(summary.split()) <= 20


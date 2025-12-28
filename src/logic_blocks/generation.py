"""Generation logic blocks - generate new content from product data."""

from typing import List, Optional
from src.models.product import ProductModel


def generate_tagline(product: ProductModel) -> str:
    """
    Generate a tagline for the product.
    
    Args:
        product: ProductModel instance
        
    Returns:
        Generated tagline string
    """
    # Extract key information
    main_ingredient = None
    if product.ingredients:
        main_ingredient = product.ingredients[0].name
    
    concentration = product.concentration or ""
    
    # Generate tagline based on available data
    if main_ingredient and concentration:
        return f"Powerful {concentration} {main_ingredient} for radiant skin"
    elif main_ingredient:
        return f"Advanced {main_ingredient} formula for your best skin"
    elif product.benefits:
        primary_benefit = product.benefits[0]
        return f"Transform your skin with {primary_benefit.lower()}"
    else:
        return f"Premium skincare solution: {product.name}"


def generate_summary(product: ProductModel, max_words: int = 50) -> str:
    """
    Generate a product summary.
    
    Args:
        product: ProductModel instance
        max_words: Maximum number of words in summary
        
    Returns:
        Generated summary string
    """
    parts = []
    
    # Start with product name
    parts.append(f"{product.name} is")
    
    # Add key ingredients
    if product.ingredients:
        key_ingredients = [ing.name for ing in product.ingredients[:2]]
        parts.append(f"formulated with {', '.join(key_ingredients)}")
    
    # Add concentration if available
    if product.concentration:
        parts.append(f"at {product.concentration} concentration")
    
    # Add benefits
    if product.benefits:
        benefit_text = ", ".join(product.benefits[:3])
        parts.append(f"to provide {benefit_text}")
    
    # Add skin types
    if product.skin_types:
        skin_text = ", ".join(product.skin_types)
        parts.append(f"for {skin_text} skin types")
    
    summary = " ".join(parts) + "."
    
    # Truncate to max_words if needed
    words = summary.split()
    if len(words) > max_words:
        summary = " ".join(words[:max_words]) + "..."
    
    return summary


def generate_recommendation(comparison_data: dict) -> dict:
    """
    Generate product recommendation based on comparison data.
    
    Args:
        comparison_data: Dictionary containing comparison information
        
    Returns:
        Recommendation dictionary with reasoning
    """
    recommendation = {
        "for_oily_skin": None,
        "for_dry_skin": None,
        "for_budget_conscious": None,
        "reasoning": [],
    }
    
    # Extract data
    product_a = comparison_data.get("product_a")
    product_b = comparison_data.get("product_b")
    
    if not product_a or not product_b:
        return recommendation
    
    # Compare prices
    price_a = product_a.price.amount if product_a.price else float('inf')
    price_b = product_b.price.amount if product_b.price else float('inf')
    
    if price_a < price_b:
        recommendation["for_budget_conscious"] = "product_a"
        recommendation["reasoning"].append(
            f"{product_a.name} is more affordable at ${price_a:.2f} vs ${price_b:.2f}"
        )
    elif price_b < price_a:
        recommendation["for_budget_conscious"] = "product_b"
        recommendation["reasoning"].append(
            f"{product_b.name} is more affordable at ${price_b:.2f} vs ${price_a:.2f}"
        )
    
    # Compare benefits
    benefits_a = len(product_a.benefits)
    benefits_b = len(product_b.benefits)
    
    if benefits_a > benefits_b:
        recommendation["reasoning"].append(
            f"{product_a.name} offers more benefits ({benefits_a} vs {benefits_b})"
        )
    elif benefits_b > benefits_a:
        recommendation["reasoning"].append(
            f"{product_b.name} offers more benefits ({benefits_b} vs {benefits_a})"
        )
    
    return recommendation


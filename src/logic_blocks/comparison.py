"""Comparison logic blocks - compare products and calculate scores."""

from typing import Dict, List, Tuple, Optional, Any
from src.models.product import ProductModel, Ingredient, Price


def compare_ingredient_lists(
    product_a: ProductModel, product_b: ProductModel
) -> Dict[str, Any]:
    """
    Compare ingredient lists between two products.
    
    Args:
        product_a: First product
        product_b: Second product
        
    Returns:
        Comparison result dictionary
    """
    ingredients_a = {ing.name.lower(): ing for ing in product_a.ingredients}
    ingredients_b = {ing.name.lower(): ing for ing in product_b.ingredients}
    
    common = []
    unique_to_a = []
    unique_to_b = []
    
    # Find common ingredients
    for name, ing in ingredients_a.items():
        if name in ingredients_b:
            common.append({
                "name": ing.name,
                "in_a": True,
                "in_b": True,
                "concentration_a": ing.concentration,
                "concentration_b": ingredients_b[name].concentration,
            })
        else:
            unique_to_a.append(ing.name)
    
    # Find unique to B
    for name, ing in ingredients_b.items():
        if name not in ingredients_a:
            unique_to_b.append(ing.name)
    
    return {
        "common_ingredients": common,
        "unique_to_a": unique_to_a,
        "unique_to_b": unique_to_b,
        "total_a": len(product_a.ingredients),
        "total_b": len(product_b.ingredients),
    }


def compare_benefits(
    product_a: ProductModel, product_b: ProductModel
) -> Dict[str, List[str]]:
    """
    Compare benefits between two products.
    
    Args:
        product_a: First product
        product_b: Second product
        
    Returns:
        Dictionary with pros/cons for each product
    """
    benefits_a = set(b.lower() for b in product_a.benefits)
    benefits_b = set(b.lower() for b in product_b.benefits)
    
    unique_to_a = list(benefits_a - benefits_b)
    unique_to_b = list(benefits_b - benefits_a)
    common = list(benefits_a & benefits_b)
    
    return {
        "product_a_pros": unique_to_a,
        "product_b_pros": unique_to_b,
        "common_benefits": common,
    }


def calculate_value_score(price: Optional[Price], benefits: List[str]) -> float:
    """
    Calculate value score based on price and number of benefits.
    
    Args:
        price: Price object
        benefits: List of benefit strings
        
    Returns:
        Value score (higher is better)
    """
    if not price or price.amount <= 0:
        return 0.0
    
    if not benefits:
        return 0.0
    
    # Simple scoring: more benefits per dollar = higher score
    benefit_count = len(benefits)
    score = benefit_count / price.amount
    
    return round(score, 2)


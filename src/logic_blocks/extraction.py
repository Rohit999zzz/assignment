"""Extraction logic blocks - extract data from product models."""

from typing import List
from src.models.product import ProductModel, Ingredient


def extract_benefits_list(product: ProductModel) -> List[str]:
    """
    Extract list of benefits from product.
    
    Args:
        product: ProductModel instance
        
    Returns:
        List of benefit strings
    """
    return product.benefits.copy()


def extract_key_ingredients(product: ProductModel, max_count: int = 5) -> List[Ingredient]:
    """
    Extract key ingredients from product, prioritizing those with concentration info.
    
    Args:
        product: ProductModel instance
        max_count: Maximum number of ingredients to return
        
    Returns:
        List of key Ingredient objects
    """
    # Prioritize ingredients with concentration information
    with_concentration = [ing for ing in product.ingredients if ing.concentration]
    without_concentration = [ing for ing in product.ingredients if not ing.concentration]
    
    # Combine: first those with concentration, then others
    key_ingredients = (with_concentration + without_concentration)[:max_count]
    return key_ingredients


def extract_usage_steps(usage_guide) -> List[str]:
    """
    Extract usage steps from usage guide.
    
    Args:
        usage_guide: UsageGuide instance or None
        
    Returns:
        List of usage step strings
    """
    if not usage_guide:
        return []
    
    steps = []
    
    # Add frequency step
    if usage_guide.frequency:
        steps.append(f"Frequency: {usage_guide.frequency}")
    
    # Add time of day step
    if usage_guide.time_of_day:
        steps.append(f"Time: {usage_guide.time_of_day}")
    
    # Add quantity step
    if usage_guide.quantity:
        steps.append(f"Amount: {usage_guide.quantity}")
    
    # Add additional notes
    steps.extend(usage_guide.additional_notes)
    
    return steps


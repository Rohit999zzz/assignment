"""Validation logic blocks - validate product data and usage safety."""

from typing import List
from src.models.product import ProductModel


def validate_skin_type_match(product: ProductModel, user_skin: str) -> bool:
    """
    Validate if product is suitable for user's skin type.
    
    Args:
        product: ProductModel instance
        user_skin: User's skin type (e.g., "oily", "dry", "sensitive")
        
    Returns:
        True if product is suitable, False otherwise
    """
    if not product.skin_types:
        return True  # If no restrictions, assume compatible
    
    user_skin_lower = user_skin.lower()
    product_skin_types = [st.lower() for st in product.skin_types]
    
    return user_skin_lower in product_skin_types


def check_ingredient_conflict(ingredients: List) -> List[str]:
    """
    Check for potential ingredient conflicts or warnings.
    
    Args:
        ingredients: List of Ingredient objects
        
    Returns:
        List of warning messages
    """
    warnings = []
    ingredient_names = [ing.name.lower() for ing in ingredients]
    
    # Check for known conflicts
    # Vitamin C + Retinol can cause irritation
    has_vitamin_c = any("vitamin c" in name or "ascorbic" in name for name in ingredient_names)
    has_retinol = any("retinol" in name or "retinoid" in name for name in ingredient_names)
    
    if has_vitamin_c and has_retinol:
        warnings.append(
            "Warning: This product contains both Vitamin C and Retinol. "
            "Use at different times of day to avoid irritation."
        )
    
    # Check for high concentration acids
    acid_ingredients = ["aha", "bha", "glycolic", "salicylic", "lactic"]
    acid_count = sum(1 for name in ingredient_names if any(acid in name for acid in acid_ingredients))
    
    if acid_count > 2:
        warnings.append(
            "Warning: This product contains multiple acids. "
            "Start with lower frequency and monitor skin sensitivity."
        )
    
    return warnings


def validate_usage_safety(usage_guide, skin_type: str) -> List[str]:
    """
    Validate usage safety based on usage guide and skin type.
    
    Args:
        usage_guide: UsageGuide instance
        skin_type: User's skin type
        
    Returns:
        List of safety alerts
    """
    alerts = []
    
    if not usage_guide:
        return alerts
    
    # Check frequency for sensitive skin
    if skin_type.lower() == "sensitive":
        if "daily" in usage_guide.frequency.lower() or "twice" in usage_guide.frequency.lower():
            alerts.append(
                "Alert: For sensitive skin, consider starting with every other day "
                "and gradually increasing frequency."
            )
    
    return alerts


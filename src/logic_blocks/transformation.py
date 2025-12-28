"""Transformation logic blocks - transform data into formatted content."""

from typing import List
from src.models.product import Ingredient, Price


def benefits_to_copy(benefits: List[str], max_length: int = 200) -> str:
    """
    Transform benefits list into formatted marketing copy.
    
    Args:
        benefits: List of benefit strings
        max_length: Maximum length of output text
        
    Returns:
        Formatted benefit text
    """
    if not benefits:
        return "This product offers multiple skincare benefits."
    
    # Create formatted list
    formatted = "This product provides the following benefits: "
    benefit_text = ", ".join(benefits)
    
    result = formatted + benefit_text + "."
    
    # Truncate if too long
    if len(result) > max_length:
        result = result[:max_length - 3] + "..."
    
    return result


def ingredients_to_feature_list(ingredients: List[Ingredient]) -> List[dict]:
    """
    Transform ingredients into feature list format.
    
    Args:
        ingredients: List of Ingredient objects
        
    Returns:
        List of feature dictionaries
    """
    features = []
    for ingredient in ingredients:
        feature = {
            "name": ingredient.name,
            "purpose": ingredient.purpose,
        }
        if ingredient.concentration:
            feature["concentration"] = ingredient.concentration
        features.append(feature)
    
    return features


def price_to_display_format(price: Price) -> str:
    """
    Transform price object into display format string.
    
    Args:
        price: Price object
        
    Returns:
        Formatted price string
    """
    if not price:
        return "Price not available"
    
    currency_symbol = "$" if price.currency == "USD" else price.currency
    formatted = f"{currency_symbol}{price.amount:.2f}"
    
    if price.unit:
        formatted += f" {price.unit}"
    
    return formatted


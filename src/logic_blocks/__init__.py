"""Content logic blocks - reusable, pure functions for content transformation."""

from .extraction import (
    extract_benefits_list,
    extract_key_ingredients,
    extract_usage_steps,
)
from .transformation import (
    benefits_to_copy,
    ingredients_to_feature_list,
    price_to_display_format,
)
from .comparison import (
    compare_ingredient_lists,
    compare_benefits,
    calculate_value_score,
)
from .validation import (
    validate_skin_type_match,
    check_ingredient_conflict,
    validate_usage_safety,
)
from .generation import (
    generate_tagline,
    generate_summary,
    generate_recommendation,
)

__all__ = [
    # Extraction
    "extract_benefits_list",
    "extract_key_ingredients",
    "extract_usage_steps",
    # Transformation
    "benefits_to_copy",
    "ingredients_to_feature_list",
    "price_to_display_format",
    # Comparison
    "compare_ingredient_lists",
    "compare_benefits",
    "calculate_value_score",
    # Validation
    "validate_skin_type_match",
    "check_ingredient_conflict",
    "validate_usage_safety",
    # Generation
    "generate_tagline",
    "generate_summary",
    "generate_recommendation",
]


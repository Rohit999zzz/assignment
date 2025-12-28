"""Comparison Agent - generates comparison content between products."""

import random
from typing import Dict, Any
from src.agents.base import BaseAgent
from src.models.messages import Message
from src.models.product import ProductModel
from src.logic_blocks import (
    compare_ingredient_lists,
    compare_benefits,
    calculate_value_score,
    generate_recommendation,
)


class ComparisonAgent(BaseAgent):
    """Agent responsible for generating product comparisons."""
    
    def __init__(self):
        """Initialize the Comparison Agent."""
        super().__init__("comparison_agent")
        self.state = "READY"
    
    def process(self, message: Message) -> Message:
        """
        Process incoming comparison request.
        
        Args:
            message: Message containing ProductModel for product A
            
        Returns:
            Message with comparison data including generated product B
        """
        try:
            self.state = "GENERATING"
            
            # Extract product A
            product_a_data = message.payload.get("product_model")
            if not product_a_data:
                return self.create_error_response(
                    message.sender_agent,
                    "Missing 'product_model' in payload",
                    "ValidationError",
                    message.message_id,
                )
            
            product_a = ProductModel(**product_a_data)
            
            # Generate fictional competitor (Product B)
            product_b = self._create_competitor_profile(product_a)
            
            # Perform comparisons
            comparison_data = {
                "product_a": product_a,
                "product_b": product_b,
            }
            
            ingredient_comparison = compare_ingredient_lists(product_a, product_b)
            benefits_comparison = compare_benefits(product_a, product_b)
            
            # Calculate value scores
            value_score_a = calculate_value_score(product_a.price, product_a.benefits) if product_a.price else 0
            value_score_b = calculate_value_score(product_b.price, product_b.benefits) if product_b.price else 0
            
            # Generate recommendation
            recommendation = generate_recommendation(comparison_data)
            
            # Build comparison result
            result = {
                "product_a": product_a.model_dump(),
                "product_b": product_b.model_dump(),
                "comparison_matrix": {
                    "ingredients": ingredient_comparison,
                    "benefits": benefits_comparison,
                    "price": {
                        "product_a": product_a.price.model_dump() if product_a.price else None,
                        "product_b": product_b.price.model_dump() if product_b.price else None,
                        "value_score_a": value_score_a,
                        "value_score_b": value_score_b,
                    },
                },
                "recommendation": recommendation,
            }
            
            self.state = "COMPLETED"
            
            return self.create_response(
                message.sender_agent,
                result,
                message.message_id,
            )
        
        except Exception as e:
            return self.create_error_response(
                message.sender_agent,
                f"Comparison generation failed: {str(e)}",
                "ProcessingError",
                message.message_id,
            )
        finally:
            self.state = "READY"
    
    def _create_competitor_profile(self, base_product: ProductModel) -> ProductModel:
        """
        Create a fictional competitor product with realistic variations.
        
        Args:
            base_product: Base product to create competitor from
            
        Returns:
            ProductModel for competitor
        """
        # Create variations
        competitor_name = f"{base_product.name.replace('GlowBoost', 'RadiantSkin')}"
        
        # Vary concentration slightly
        if base_product.concentration:
            base_conc = float(base_product.concentration.replace("%", ""))
            competitor_conc = f"{base_conc + random.choice([-2, 2, 5])}%"
        else:
            competitor_conc = None
        
        # Vary ingredients (add/remove one)
        competitor_ingredients = base_product.ingredients.copy()
        if len(competitor_ingredients) > 1:
            # Remove one or add a variation
            if random.choice([True, False]):
                competitor_ingredients = competitor_ingredients[:-1]
            else:
                # Add a complementary ingredient
                from src.models.product import Ingredient
                competitor_ingredients.append(Ingredient(
                    name="Niacinamide",
                    purpose="Pore refinement and oil control",
                    concentration="5%",
                ))
        
        # Vary benefits slightly
        competitor_benefits = base_product.benefits.copy()
        if len(competitor_benefits) > 1:
            competitor_benefits = competitor_benefits[:-1]
        competitor_benefits.append("Enhanced texture")
        
        # Vary price (slightly different)
        competitor_price = None
        if base_product.price:
            price_variation = base_product.price.amount * random.choice([0.9, 1.1, 1.15])
            from src.models.product import Price
            competitor_price = Price(
                amount=round(price_variation, 2),
                currency=base_product.price.currency,
                unit=base_product.price.unit,
            )
        
        # Vary skin types
        competitor_skin_types = base_product.skin_types.copy()
        if "sensitive" not in competitor_skin_types:
            competitor_skin_types.append("sensitive")
        
        return ProductModel(
            product_id=f"{base_product.product_id}-competitor",
            name=competitor_name,
            concentration=competitor_conc,
            skin_types=competitor_skin_types,
            ingredients=competitor_ingredients,
            benefits=competitor_benefits,
            usage_instructions=base_product.usage_instructions,
            side_effects=base_product.side_effects,
            price=competitor_price,
        )


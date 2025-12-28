"""Data Parser Agent - transforms raw JSON into structured ProductModel."""

import json
from typing import Any, Dict
from src.agents.base import BaseAgent
from src.models.messages import Message, MessageType
from src.models.product import ProductModel, Ingredient, UsageGuide, Price


class DataParserAgent(BaseAgent):
    """Agent responsible for parsing and validating raw product data."""
    
    # Ingredient purpose mapping for inference
    INGREDIENT_PURPOSES = {
        "vitamin c": "Brightening and antioxidant protection",
        "ascorbic acid": "Brightening and antioxidant protection",
        "hyaluronic acid": "Hydration and plumping",
        "retinol": "Anti-aging and cell turnover",
        "niacinamide": "Pore refinement and oil control",
        "peptide": "Anti-aging and skin repair",
        "ceramide": "Barrier repair and moisture retention",
        "salicylic acid": "Exfoliation and acne treatment",
        "glycolic acid": "Exfoliation and texture improvement",
    }
    
    def __init__(self):
        """Initialize the Data Parser Agent."""
        super().__init__("data_parser")
        self.state = "READY"
    
    def process(self, message: Message) -> Message:
        """
        Process incoming parse request.
        
        Args:
            message: Message containing raw product JSON
            
        Returns:
            Message with parsed ProductModel or error
        """
        try:
            self.state = "PARSING"
            
            # Extract raw data from message
            raw_data = message.payload.get("product_data")
            if not raw_data:
                return self.create_error_response(
                    message.sender_agent,
                    "Missing 'product_data' in payload",
                    "ValidationError",
                    message.message_id,
                )
            
            # Parse JSON if string
            if isinstance(raw_data, str):
                raw_data = json.loads(raw_data)
            
            # Create ProductModel
            product_model = self._parse_product(raw_data)
            
            self.state = "COMPLETED"
            
            return self.create_response(
                message.sender_agent,
                {"product_model": product_model.model_dump()},
                message.message_id,
            )
        
        except json.JSONDecodeError as e:
            return self.create_error_response(
                message.sender_agent,
                f"Invalid JSON: {str(e)}",
                "ParseError",
                message.message_id,
            )
        except Exception as e:
            return self.create_error_response(
                message.sender_agent,
                f"Parsing failed: {str(e)}",
                "ProcessingError",
                message.message_id,
            )
        finally:
            self.state = "READY"
    
    def _parse_product(self, raw_data: Dict[str, Any]) -> ProductModel:
        """
        Parse raw product data into ProductModel.
        
        Args:
            raw_data: Raw product dictionary
            
        Returns:
            ProductModel instance
        """
        # Parse ingredients
        ingredients = self._parse_ingredients(raw_data.get("ingredients", []))
        
        # Parse usage guide
        usage_guide = self._parse_usage_guide(raw_data.get("usage_instructions"))
        
        # Parse price
        price = self._parse_price(raw_data.get("price"))
        
        # Normalize skin types
        skin_types = self._normalize_skin_types(raw_data.get("skin_types", []))
        
        # Create ProductModel
        return ProductModel(
            product_id=raw_data.get("product_id", ""),
            name=raw_data.get("name", ""),
            concentration=raw_data.get("concentration"),
            skin_types=skin_types,
            ingredients=ingredients,
            benefits=raw_data.get("benefits", []),
            usage_instructions=usage_guide,
            side_effects=raw_data.get("side_effects", []),
            price=price,
        )
    
    def _parse_ingredients(self, raw_ingredients: list) -> list[Ingredient]:
        """
        Parse ingredients list.
        
        Args:
            raw_ingredients: List of ingredient dictionaries or strings
            
        Returns:
            List of Ingredient objects
        """
        ingredients = []
        
        for item in raw_ingredients:
            if isinstance(item, str):
                # Simple string - infer purpose
                purpose = self._infer_ingredient_purpose(item)
                ingredients.append(Ingredient(
                    name=item,
                    purpose=purpose,
                    concentration=None,
                ))
            elif isinstance(item, dict):
                # Dictionary with more info
                name = item.get("name", "")
                purpose = item.get("purpose") or self._infer_ingredient_purpose(name)
                concentration = item.get("concentration")
                
                ingredients.append(Ingredient(
                    name=name,
                    purpose=purpose,
                    concentration=concentration,
                ))
        
        return ingredients
    
    def _infer_ingredient_purpose(self, ingredient_name: str) -> str:
        """
        Infer ingredient purpose from name.
        
        Args:
            ingredient_name: Name of ingredient
            
        Returns:
            Inferred purpose string
        """
        name_lower = ingredient_name.lower()
        
        for key, purpose in self.INGREDIENT_PURPOSES.items():
            if key in name_lower:
                return purpose
        
        return "Skincare ingredient"
    
    def _parse_usage_guide(self, raw_usage: Any) -> UsageGuide | None:
        """
        Parse usage guide.
        
        Args:
            raw_usage: Usage guide dictionary or None
            
        Returns:
            UsageGuide instance or None
        """
        if not raw_usage:
            return None
        
        if isinstance(raw_usage, dict):
            return UsageGuide(
                frequency=raw_usage.get("frequency", ""),
                time_of_day=raw_usage.get("time_of_day", ""),
                quantity=raw_usage.get("quantity", ""),
                additional_notes=raw_usage.get("additional_notes", []),
            )
        
        return None
    
    def _parse_price(self, raw_price: Any) -> Price | None:
        """
        Parse price information.
        
        Args:
            raw_price: Price dictionary or None
            
        Returns:
            Price instance or None
        """
        if not raw_price:
            return None
        
        if isinstance(raw_price, dict):
            return Price(
                amount=float(raw_price.get("amount", 0)),
                currency=raw_price.get("currency", "USD"),
                unit=raw_price.get("unit"),
            )
        
        return None
    
    def _normalize_skin_types(self, skin_types: list) -> list[str]:
        """
        Normalize skin type strings.
        
        Args:
            skin_types: List of skin type strings
            
        Returns:
            Normalized list
        """
        normalized = []
        for st in skin_types:
            if isinstance(st, str):
                normalized.append(st.lower().strip())
        return normalized


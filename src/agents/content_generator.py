"""Content Generator Agent - generates content answers and descriptions."""

from typing import Dict, Any, List
from src.agents.base import BaseAgent
from src.models.messages import Message
from src.models.product import ProductModel
from src.logic_blocks import (
    extract_benefits_list,
    extract_key_ingredients,
    extract_usage_steps,
    benefits_to_copy,
    generate_summary,
    generate_tagline,
)


class ContentGeneratorAgent(BaseAgent):
    """Agent responsible for generating content blocks."""
    
    def __init__(self):
        """Initialize the Content Generator Agent."""
        super().__init__("content_generator")
        self.state = "READY"
    
    def process(self, message: Message) -> Message:
        """
        Process incoming content generation request.
        
        Args:
            message: Message containing product data and optional question
            
        Returns:
            Message with generated content
        """
        try:
            self.state = "GENERATING"
            
            # Extract data
            product_data = message.payload.get("product_model")
            question = message.payload.get("question")
            content_type = message.payload.get("content_type", "faq_answer")
            
            if not product_data:
                return self.create_error_response(
                    message.sender_agent,
                    "Missing 'product_model' in payload",
                    "ValidationError",
                    message.message_id,
                )
            
            # Reconstruct ProductModel
            product = ProductModel(**product_data)
            
            # Generate content based on type
            if content_type == "faq_answer" and question:
                content = self._generate_faq_answer(product, question)
            elif content_type == "product_summary":
                content = self._generate_product_summary(product)
            elif content_type == "feature_block":
                content = self._generate_feature_block(product)
            elif content_type == "usage_instructions":
                content = self._generate_usage_instructions(product)
            else:
                content = self._generate_faq_answer(product, question) if question else self._generate_product_summary(product)
            
            self.state = "COMPLETED"
            
            return self.create_response(
                message.sender_agent,
                {
                    "content": content,
                    "content_type": content_type,
                },
                message.message_id,
            )
        
        except Exception as e:
            return self.create_error_response(
                message.sender_agent,
                f"Content generation failed: {str(e)}",
                "ProcessingError",
                message.message_id,
            )
        finally:
            self.state = "READY"
    
    def _generate_faq_answer(self, product: ProductModel, question: Dict[str, Any]) -> str:
        """
        Generate FAQ answer for a question.
        
        Args:
            product: ProductModel instance
            question: Question dictionary with 'question' and 'category' fields
            
        Returns:
            Generated answer string
        """
        question_text = question.get("question", "").lower()
        category = question.get("category", "").lower()
        
        # Category-based answer generation
        if "what is" in question_text or category == "informational":
            return self._answer_informational(product, question_text)
        elif "safe" in question_text or "side effect" in question_text or category == "safety":
            return self._answer_safety(product, question_text)
        elif "how" in question_text or "use" in question_text or category == "usage":
            return self._answer_usage(product, question_text)
        elif "price" in question_text or "cost" in question_text or category == "purchase":
            return self._answer_purchase(product, question_text)
        elif "benefit" in question_text or "result" in question_text or category == "benefits":
            return self._answer_benefits(product, question_text)
        elif "compatib" in question_text or "with" in question_text or category == "compatibility":
            return self._answer_compatibility(product, question_text)
        else:
            return self._answer_generic(product, question_text)
    
    def _answer_informational(self, product: ProductModel, question: str) -> str:
        """Generate informational answer."""
        if "ingredient" in question:
            ingredients = extract_key_ingredients(product)
            ingredient_names = [ing.name for ing in ingredients]
            return f"{product.name} contains {', '.join(ingredient_names[:3])}. " \
                   f"The key active ingredient is {ingredients[0].name if ingredients else 'formulated ingredients'}."
        
        summary = generate_summary(product, max_words=30)
        return summary
    
    def _answer_safety(self, product: ProductModel, question: str) -> str:
        """Generate safety answer."""
        answer_parts = []
        
        if product.skin_types:
            answer_parts.append(
                f"{product.name} is suitable for {', '.join(product.skin_types)} skin types."
            )
        
        if product.side_effects:
            answer_parts.append(
                f"Potential side effects may include: {', '.join(product.side_effects)}. "
                "If you experience persistent irritation, discontinue use and consult a dermatologist."
            )
        else:
            answer_parts.append(
                "This product is generally well-tolerated. "
                "As with any skincare product, perform a patch test before first use."
            )
        
        return " ".join(answer_parts)
    
    def _answer_usage(self, product: ProductModel, question: str) -> str:
        """Generate usage answer."""
        if not product.usage_instructions:
            return f"Follow the instructions on the product packaging for {product.name}."
        
        usage = product.usage_instructions
        steps = extract_usage_steps(usage)
        
        answer = f"To use {product.name}: "
        answer += " ".join(steps) + ". "
        
        if usage.additional_notes:
            answer += " ".join(usage.additional_notes)
        
        return answer
    
    def _answer_purchase(self, product: ProductModel, question: str) -> str:
        """Generate purchase answer."""
        if product.price:
            from src.logic_blocks import price_to_display_format
            price_str = price_to_display_format(product.price)
            return f"{product.name} is priced at {price_str}. " \
                   "Check with authorized retailers or the official website for current availability."
        return f"Pricing information for {product.name} may vary by retailer. " \
               "Please check with your preferred skincare retailer."
    
    def _answer_benefits(self, product: ProductModel, question: str) -> str:
        """Generate benefits answer."""
        benefits = extract_benefits_list(product)
        if benefits:
            return benefits_to_copy(benefits)
        return f"{product.name} is designed to provide multiple skincare benefits."
    
    def _answer_compatibility(self, product: ProductModel, question: str) -> str:
        """Generate compatibility answer."""
        return f"{product.name} can generally be used with other skincare products. " \
               "However, avoid using with products containing similar active ingredients at the same time. " \
               "For best results, apply in the recommended order and allow time between applications."
    
    def _answer_generic(self, product: ProductModel, question: str) -> str:
        """Generate generic answer."""
        summary = generate_summary(product, max_words=40)
        return summary
    
    def _generate_product_summary(self, product: ProductModel) -> Dict[str, Any]:
        """Generate product summary block."""
        return {
            "name": product.name,
            "tagline": generate_tagline(product),
            "summary": generate_summary(product),
            "key_ingredients": [ing.name for ing in extract_key_ingredients(product)],
        }
    
    def _generate_feature_block(self, product: ProductModel) -> List[Dict[str, Any]]:
        """Generate feature blocks for ingredients."""
        from src.logic_blocks import ingredients_to_feature_list
        
        key_ingredients = extract_key_ingredients(product, max_count=3)
        return ingredients_to_feature_list(key_ingredients)
    
    def _generate_usage_instructions(self, product: ProductModel) -> Dict[str, Any]:
        """Generate usage instructions block."""
        if not product.usage_instructions:
            return {
                "instructions": "Follow package directions",
                "steps": [],
            }
        
        usage = product.usage_instructions
        return {
            "frequency": usage.frequency,
            "time_of_day": usage.time_of_day,
            "quantity": usage.quantity,
            "steps": extract_usage_steps(usage),
            "additional_notes": usage.additional_notes,
        }


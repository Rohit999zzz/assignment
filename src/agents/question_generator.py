"""Question Generation Agent - generates categorized questions from product data."""

from typing import List, Dict, Any
from src.agents.base import BaseAgent
from src.models.messages import Message
from src.models.product import ProductModel


class CategorizedQuestion:
    """Represents a categorized question."""
    
    def __init__(self, question: str, category: str, priority: int = 5):
        """
        Initialize categorized question.
        
        Args:
            question: Question text
            category: Question category
            priority: Priority score (1-10, higher is more important)
        """
        self.question = question
        self.category = category
        self.priority = priority
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "question": self.question,
            "category": self.category,
            "priority": self.priority,
        }


class QuestionGeneratorAgent(BaseAgent):
    """Agent responsible for generating categorized questions."""
    
    def __init__(self):
        """Initialize the Question Generator Agent."""
        super().__init__("question_generator")
        self.state = "READY"
    
    def process(self, message: Message) -> Message:
        """
        Process incoming question generation request.
        
        Args:
            message: Message containing ProductModel
            
        Returns:
            Message with generated questions
        """
        try:
            self.state = "GENERATING"
            
            # Extract product model
            product_data = message.payload.get("product_model")
            if not product_data:
                return self.create_error_response(
                    message.sender_agent,
                    "Missing 'product_model' in payload",
                    "ValidationError",
                    message.message_id,
                )
            
            # Reconstruct ProductModel from dict
            product = ProductModel(**product_data)
            
            # Generate questions
            questions = self._generate_questions(product)
            
            self.state = "COMPLETED"
            
            return self.create_response(
                message.sender_agent,
                {"questions": [q.to_dict() for q in questions]},
                message.message_id,
            )
        
        except Exception as e:
            return self.create_error_response(
                message.sender_agent,
                f"Question generation failed: {str(e)}",
                "ProcessingError",
                message.message_id,
            )
        finally:
            self.state = "READY"
    
    def _generate_questions(self, product: ProductModel) -> List[CategorizedQuestion]:
        """
        Generate categorized questions from product.
        
        Args:
            product: ProductModel instance
            
        Returns:
            List of CategorizedQuestion objects
        """
        questions = []
        
        # Generate questions by category
        questions.extend(self._generate_informational_questions(product))
        questions.extend(self._generate_safety_questions(product))
        questions.extend(self._generate_usage_questions(product))
        questions.extend(self._generate_purchase_questions(product))
        questions.extend(self._generate_benefit_questions(product))
        questions.extend(self._generate_compatibility_questions(product))
        
        # Sort by priority (highest first)
        questions.sort(key=lambda q: q.priority, reverse=True)
        
        # Return top 15 questions
        return questions[:15]
    
    def _generate_informational_questions(self, product: ProductModel) -> List[CategorizedQuestion]:
        """Generate informational questions."""
        questions = []
        
        if product.name:
            questions.append(CategorizedQuestion(
                f"What is {product.name}?",
                "informational",
                priority=9,
            ))
        
        if product.ingredients:
            questions.append(CategorizedQuestion(
                f"What ingredients does {product.name} contain?",
                "informational",
                priority=8,
            ))
            
            if product.concentration:
                main_ingredient = product.ingredients[0].name if product.ingredients else "the active ingredient"
                questions.append(CategorizedQuestion(
                    f"What is the {main_ingredient} concentration in {product.name}?",
                    "informational",
                    priority=7,
                ))
        
        return questions
    
    def _generate_safety_questions(self, product: ProductModel) -> List[CategorizedQuestion]:
        """Generate safety-related questions."""
        questions = []
        
        if product.skin_types:
            skin_types_str = " or ".join(product.skin_types)
            questions.append(CategorizedQuestion(
                f"Is {product.name} safe for {skin_types_str} skin?",
                "safety",
                priority=9,
            ))
        
        if product.side_effects:
            questions.append(CategorizedQuestion(
                f"Does {product.name} have any side effects?",
                "safety",
                priority=8,
            ))
        
        if product.ingredients:
            questions.append(CategorizedQuestion(
                f"Are there any ingredients in {product.name} that might cause irritation?",
                "safety",
                priority=7,
            ))
        
        return questions
    
    def _generate_usage_questions(self, product: ProductModel) -> List[CategorizedQuestion]:
        """Generate usage-related questions."""
        questions = []
        
        if product.usage_instructions:
            questions.append(CategorizedQuestion(
                f"How do I use {product.name}?",
                "usage",
                priority=9,
            ))
            
            if product.usage_instructions.time_of_day:
                questions.append(CategorizedQuestion(
                    f"When should I apply {product.name}?",
                    "usage",
                    priority=8,
                ))
            
            if product.usage_instructions.frequency:
                questions.append(CategorizedQuestion(
                    f"How often should I use {product.name}?",
                    "usage",
                    priority=8,
                ))
        
        return questions
    
    def _generate_purchase_questions(self, product: ProductModel) -> List[CategorizedQuestion]:
        """Generate purchase-related questions."""
        questions = []
        
        if product.price:
            questions.append(CategorizedQuestion(
                f"How much does {product.name} cost?",
                "purchase",
                priority=7,
            ))
            
            questions.append(CategorizedQuestion(
                f"Where can I buy {product.name}?",
                "purchase",
                priority=6,
            ))
        
        return questions
    
    def _generate_benefit_questions(self, product: ProductModel) -> List[CategorizedQuestion]:
        """Generate benefit-related questions."""
        questions = []
        
        if product.benefits:
            questions.append(CategorizedQuestion(
                f"What are the benefits of using {product.name}?",
                "benefits",
                priority=8,
            ))
            
            questions.append(CategorizedQuestion(
                f"What results can I expect from {product.name}?",
                "benefits",
                priority=7,
            ))
        
        return questions
    
    def _generate_compatibility_questions(self, product: ProductModel) -> List[CategorizedQuestion]:
        """Generate compatibility questions."""
        questions = []
        
        questions.append(CategorizedQuestion(
            f"Can I use {product.name} with other skincare products?",
            "compatibility",
            priority=6,
        ))
        
        if product.ingredients:
            questions.append(CategorizedQuestion(
                f"Does {product.name} work well with retinol or vitamin C?",
                "compatibility",
                priority=5,
            ))
        
        return questions


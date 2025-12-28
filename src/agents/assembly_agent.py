"""Assembly Agent - assembles final page structures from content blocks."""

import json
from datetime import datetime
from typing import Dict, Any, List
from pathlib import Path
from src.agents.base import BaseAgent
from src.models.messages import Message
from src.models.output import FAQPage, ProductPage, ComparisonPage, QuestionAnswer


class AssemblyAgent(BaseAgent):
    """Agent responsible for assembling final page structures."""
    
    def __init__(self, templates_dir: str = "templates"):
        """
        Initialize the Assembly Agent.
        
        Args:
            templates_dir: Directory containing template files
        """
        super().__init__("assembly_agent")
        self.templates_dir = Path(templates_dir)
        self.state = "READY"
    
    def process(self, message: Message) -> Message:
        """
        Process incoming assembly request.
        
        Args:
            message: Message containing content blocks and page type
            
        Returns:
            Message with assembled page JSON
        """
        try:
            self.state = "ASSEMBLING"
            
            page_type = message.payload.get("page_type")
            content_blocks = message.payload.get("content_blocks", {})
            product_reference = message.payload.get("product_reference", "")
            
            if not page_type:
                return self.create_error_response(
                    message.sender_agent,
                    "Missing 'page_type' in payload",
                    "ValidationError",
                    message.message_id,
                )
            
            # Assemble based on page type
            if page_type == "faq":
                page_data = self._assemble_faq_page(content_blocks, product_reference)
            elif page_type == "product":
                page_data = self._assemble_product_page(content_blocks, product_reference)
            elif page_type == "comparison":
                page_data = self._assemble_comparison_page(content_blocks, product_reference)
            else:
                return self.create_error_response(
                    message.sender_agent,
                    f"Unknown page type: {page_type}",
                    "ValidationError",
                    message.message_id,
                )
            
            self.state = "COMPLETED"
            
            return self.create_response(
                message.sender_agent,
                {
                    "page_data": page_data,
                    "page_type": page_type,
                },
                message.message_id,
            )
        
        except Exception as e:
            return self.create_error_response(
                message.sender_agent,
                f"Assembly failed: {str(e)}",
                "ProcessingError",
                message.message_id,
            )
        finally:
            self.state = "READY"
    
    def _assemble_faq_page(self, content_blocks: Dict[str, Any], product_reference: str) -> Dict[str, Any]:
        """
        Assemble FAQ page from content blocks.
        
        Args:
            content_blocks: Dictionary containing questions and answers
            product_reference: Product identifier
            
        Returns:
            FAQ page dictionary
        """
        questions_data = content_blocks.get("questions", [])
        qa_pairs = []
        
        for idx, qa in enumerate(questions_data, 1):
            question = qa.get("question", {})
            answer = qa.get("answer", "")
            
            qa_pairs.append(QuestionAnswer(
                id=f"q{idx}",
                category=question.get("category", "general"),
                question=question.get("question", ""),
                answer=answer,
                tags=question.get("tags", []),
                related_questions=[],
            ))
        
        # Extract categories
        categories = list(set(qa.category for qa in qa_pairs))
        
        faq_page = FAQPage(
            product_reference=product_reference,
            metadata={
                "total_questions": len(qa_pairs),
                "categories": categories,
                "generation_agent": "content_generator_v1",
            },
            questions=qa_pairs,
        )
        
        return faq_page.model_dump(mode='json')
    
    def _assemble_product_page(self, content_blocks: Dict[str, Any], product_reference: str) -> Dict[str, Any]:
        """
        Assemble product page from content blocks.
        
        Args:
            content_blocks: Dictionary containing product content blocks
            product_reference: Product identifier
            
        Returns:
            Product page dictionary
        """
        product_info = content_blocks.get("product_summary", {})
        features = content_blocks.get("features", [])
        usage = content_blocks.get("usage", {})
        safety = content_blocks.get("safety", {})
        pricing = content_blocks.get("pricing", {})
        
        page = ProductPage(
            product={
                "id": product_reference,
                "name": product_info.get("name", ""),
                "tagline": product_info.get("tagline", ""),
            },
            sections={
                "hero": {
                    "name": product_info.get("name", ""),
                    "tagline": product_info.get("tagline", ""),
                },
                "overview": {
                    "description": product_info.get("summary", ""),
                },
                "key_features": features,
                "usage_guide": usage,
                "safety_information": safety,
                "pricing": pricing,
            },
            metadata={
                "generated_at": datetime.utcnow().isoformat(),
                "version": "1.0",
            },
        )
        
        return page.model_dump(mode='json')
    
    def _assemble_comparison_page(self, content_blocks: Dict[str, Any], product_reference: str) -> Dict[str, Any]:
        """
        Assemble comparison page from content blocks.
        
        Args:
            content_blocks: Dictionary containing comparison data
            product_reference: Product identifier
            
        Returns:
            Comparison page dictionary
        """
        comparison_data = content_blocks.get("comparison_data", {})
        
        page = ComparisonPage(
            products={
                "product_a": comparison_data.get("product_a", {}),
                "product_b": comparison_data.get("product_b", {}),
            },
            comparison_matrix=comparison_data.get("comparison_matrix", {}),
            recommendation=comparison_data.get("recommendation", {}),
            metadata={
                "generated_at": datetime.utcnow().isoformat(),
                "version": "1.0",
            },
        )
        
        return page.model_dump(mode='json')


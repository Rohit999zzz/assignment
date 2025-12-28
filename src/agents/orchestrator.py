"""Orchestrator Agent - coordinates all agents and manages workflow."""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional
from enum import Enum
from src.agents.base import BaseAgent
from src.agents.data_parser import DataParserAgent
from src.agents.question_generator import QuestionGeneratorAgent
from src.agents.content_generator import ContentGeneratorAgent
from src.agents.comparison_agent import ComparisonAgent
from src.agents.assembly_agent import AssemblyAgent
from src.models.messages import Message, MessageType
from src.models.product import ProductModel


class ExecutionState(str, Enum):
    """Execution states for the orchestration pipeline."""
    
    INITIALIZED = "INITIALIZED"
    PARSING_INPUT = "PARSING_INPUT"
    GENERATING_QUESTIONS = "GENERATING_QUESTIONS"
    GENERATING_CONTENT = "GENERATING_CONTENT"
    ASSEMBLING_PAGES = "ASSEMBLING_PAGES"
    VALIDATING_OUTPUT = "VALIDATING_OUTPUT"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class OrchestratorAgent(BaseAgent):
    """Orchestrator that coordinates all agents in the pipeline."""
    
    def __init__(self, output_dir: str = "output"):
        """
        Initialize the Orchestrator Agent.
        
        Args:
            output_dir: Directory for output files
        """
        super().__init__("orchestrator")
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Initialize all agents
        self.data_parser = DataParserAgent()
        self.question_generator = QuestionGeneratorAgent()
        self.content_generator = ContentGeneratorAgent()
        self.comparison_agent = ComparisonAgent()
        self.assembly_agent = AssemblyAgent()
        
        # Execution state
        self.execution_state = ExecutionState.INITIALIZED
        self.execution_log: List[Dict[str, Any]] = []
        self.product_model: Optional[ProductModel] = None
        
    def process(self, message: Message) -> Message:
        """
        Process orchestration request - main entry point.
        
        Args:
            message: Message containing raw product JSON
            
        Returns:
            Message with execution results
        """
        try:
            self.execution_state = ExecutionState.PARSING_INPUT
            self._log("Starting orchestration pipeline")
            
            # Extract raw product data
            raw_product_data = message.payload.get("product_data")
            if not raw_product_data:
                return self.create_error_response(
                    message.sender_agent,
                    "Missing 'product_data' in payload",
                    "ValidationError",
                    message.message_id,
                )
            
            # Step 1: Parse input
            self._log("Step 1: Parsing input data")
            parse_message = Message(
                sender_agent="orchestrator",
                receiver_agent="data_parser",
                message_type=MessageType.REQUEST,
                payload={"product_data": raw_product_data},
            )
            parse_response = self.data_parser.process(parse_message)
            
            if parse_response.message_type == MessageType.ERROR:
                raise Exception(f"Parsing failed: {parse_response.payload.get('error_message')}")
            
            product_model_data = parse_response.payload.get("product_model")
            self.product_model = ProductModel(**product_model_data)
            self._log(f"Parsed product: {self.product_model.name}")
            
            # Step 2: Generate questions
            self.execution_state = ExecutionState.GENERATING_QUESTIONS
            self._log("Step 2: Generating questions")
            question_message = Message(
                sender_agent="orchestrator",
                receiver_agent="question_generator",
                message_type=MessageType.REQUEST,
                payload={"product_model": product_model_data},
            )
            question_response = self.question_generator.process(question_message)
            
            if question_response.message_type == MessageType.ERROR:
                raise Exception(f"Question generation failed: {question_response.payload.get('error_message')}")
            
            questions = question_response.payload.get("questions", [])
            self._log(f"Generated {len(questions)} questions")
            
            # Step 3: Generate content blocks
            self.execution_state = ExecutionState.GENERATING_CONTENT
            self._log("Step 3: Generating content blocks")
            
            # Generate FAQ answers
            faq_content_blocks = []
            for question in questions[:10]:  # Top 10 questions
                content_message = Message(
                    sender_agent="orchestrator",
                    receiver_agent="content_generator",
                    message_type=MessageType.REQUEST,
                    payload={
                        "product_model": product_model_data,
                        "question": question,
                        "content_type": "faq_answer",
                    },
                )
                content_response = self.content_generator.process(content_message)
                
                if content_response.message_type != MessageType.ERROR:
                    faq_content_blocks.append({
                        "question": question,
                        "answer": content_response.payload.get("content", ""),
                    })
            
            # Generate product summary
            summary_message = Message(
                sender_agent="orchestrator",
                receiver_agent="content_generator",
                message_type=MessageType.REQUEST,
                payload={
                    "product_model": product_model_data,
                    "content_type": "product_summary",
                },
            )
            summary_response = self.content_generator.process(summary_message)
            product_summary = summary_response.payload.get("content", {}) if summary_response.message_type != MessageType.ERROR else {}
            
            # Generate features
            features_message = Message(
                sender_agent="orchestrator",
                receiver_agent="content_generator",
                message_type=MessageType.REQUEST,
                payload={
                    "product_model": product_model_data,
                    "content_type": "feature_block",
                },
            )
            features_response = self.content_generator.process(features_message)
            features = features_response.payload.get("content", []) if features_response.message_type != MessageType.ERROR else []
            
            # Generate usage instructions
            usage_message = Message(
                sender_agent="orchestrator",
                receiver_agent="content_generator",
                message_type=MessageType.REQUEST,
                payload={
                    "product_model": product_model_data,
                    "content_type": "usage_instructions",
                },
            )
            usage_response = self.content_generator.process(usage_message)
            usage = usage_response.payload.get("content", {}) if usage_response.message_type != MessageType.ERROR else {}
            
            # Generate comparison data
            comparison_message = Message(
                sender_agent="orchestrator",
                receiver_agent="comparison_agent",
                message_type=MessageType.REQUEST,
                payload={"product_model": product_model_data},
            )
            comparison_response = self.comparison_agent.process(comparison_message)
            comparison_data = comparison_response.payload if comparison_response.message_type != MessageType.ERROR else {}
            
            self._log("Content generation completed")
            
            # Step 4: Assemble pages
            self.execution_state = ExecutionState.ASSEMBLING_PAGES
            self._log("Step 4: Assembling pages")
            
            product_id = self.product_model.product_id
            
            # Assemble FAQ page
            faq_assembly_message = Message(
                sender_agent="orchestrator",
                receiver_agent="assembly_agent",
                message_type=MessageType.REQUEST,
                payload={
                    "page_type": "faq",
                    "content_blocks": {"questions": faq_content_blocks},
                    "product_reference": product_id,
                },
            )
            faq_response = self.assembly_agent.process(faq_assembly_message)
            faq_page = faq_response.payload.get("page_data", {}) if faq_response.message_type != MessageType.ERROR else {}
            
            # Assemble product page
            product_assembly_message = Message(
                sender_agent="orchestrator",
                receiver_agent="assembly_agent",
                message_type=MessageType.REQUEST,
                payload={
                    "page_type": "product",
                    "content_blocks": {
                        "product_summary": product_summary,
                        "features": features,
                        "usage": usage,
                        "safety": {"side_effects": self.product_model.side_effects},
                        "pricing": self.product_model.price.model_dump() if self.product_model.price else {},
                    },
                    "product_reference": product_id,
                },
            )
            product_response = self.assembly_agent.process(product_assembly_message)
            product_page = product_response.payload.get("page_data", {}) if product_response.message_type != MessageType.ERROR else {}
            
            # Assemble comparison page
            comparison_assembly_message = Message(
                sender_agent="orchestrator",
                receiver_agent="assembly_agent",
                message_type=MessageType.REQUEST,
                payload={
                    "page_type": "comparison",
                    "content_blocks": {"comparison_data": comparison_data},
                    "product_reference": product_id,
                },
            )
            comparison_response_asm = self.assembly_agent.process(comparison_assembly_message)
            comparison_page = comparison_response_asm.payload.get("page_data", {}) if comparison_response_asm.message_type != MessageType.ERROR else {}
            
            # Step 5: Validate and write output
            self.execution_state = ExecutionState.VALIDATING_OUTPUT
            self._log("Step 5: Validating and writing output")
            
            output_files = {}
            
            # Write FAQ page
            if faq_page:
                faq_file = self.output_dir / f"{product_id}_faq.json"
                with open(faq_file, "w", encoding="utf-8") as f:
                    json.dump(faq_page, f, indent=2, ensure_ascii=False)
                output_files["faq"] = str(faq_file)
            
            # Write product page
            if product_page:
                product_file = self.output_dir / f"{product_id}_product.json"
                with open(product_file, "w", encoding="utf-8") as f:
                    json.dump(product_page, f, indent=2, ensure_ascii=False)
                output_files["product"] = str(product_file)
            
            # Write comparison page
            if comparison_page:
                comparison_file = self.output_dir / f"{product_id}_comparison.json"
                with open(comparison_file, "w", encoding="utf-8") as f:
                    json.dump(comparison_page, f, indent=2, ensure_ascii=False)
                output_files["comparison"] = str(comparison_file)
            
            self.execution_state = ExecutionState.COMPLETED
            self._log("Pipeline completed successfully")
            
            return self.create_response(
                message.sender_agent,
                {
                    "status": "success",
                    "output_files": output_files,
                    "execution_log": self.execution_log,
                    "pages_generated": list(output_files.keys()),
                },
                message.message_id,
            )
        
        except Exception as e:
            self.execution_state = ExecutionState.FAILED
            self._log(f"Pipeline failed: {str(e)}", level="ERROR")
            
            return self.create_error_response(
                message.sender_agent,
                f"Orchestration failed: {str(e)}",
                "OrchestrationError",
                message.message_id,
            )
    
    def _log(self, message: str, level: str = "INFO"):
        """
        Log execution event.
        
        Args:
            message: Log message
            level: Log level
        """
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": level,
            "state": self.execution_state.value,
            "message": message,
        }
        self.execution_log.append(log_entry)
        print(f"[{level}] {message}")


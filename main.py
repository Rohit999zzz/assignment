"""Main entry point for the Multi-Agent Content Generation System."""

import json
import sys
from pathlib import Path
from src.agents.orchestrator import OrchestratorAgent
from src.models.messages import Message, MessageType


def main():
    """Main function to run the content generation system."""
    if len(sys.argv) < 2:
        print("Usage: python main.py <input_json_file>")
        print("Example: python main.py examples/input_product.json")
        sys.exit(1)
    
    input_file = Path(sys.argv[1])
    
    if not input_file.exists():
        print(f"Error: Input file not found: {input_file}")
        sys.exit(1)
    
    # Load input data
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            product_data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in input file: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: Failed to read input file: {e}")
        sys.exit(1)
    
    # Initialize orchestrator
    orchestrator = OrchestratorAgent(output_dir="output")
    
    # Create request message
    request_message = Message(
        sender_agent="client",
        receiver_agent="orchestrator",
        message_type=MessageType.REQUEST,
        payload={"product_data": product_data},
    )
    
    # Process request
    print("Starting content generation pipeline...")
    print("=" * 60)
    
    response = orchestrator.process(request_message)
    
    if response.message_type == MessageType.ERROR:
        print("\n[ERROR] Pipeline failed!")
        print(f"Error: {response.payload.get('error_message')}")
        sys.exit(1)
    
    # Display results
    print("\n[SUCCESS] Pipeline completed successfully!")
    print("=" * 60)
    
    result = response.payload
    output_files = result.get("output_files", {})
    
    print("\nGenerated files:")
    for page_type, file_path in output_files.items():
        print(f"  - {page_type.upper()}: {file_path}")
    
    print(f"\nPages generated: {', '.join(result.get('pages_generated', []))}")
    
    # Display execution log summary
    execution_log = result.get("execution_log", [])
    if execution_log:
        print("\nExecution summary:")
        for log_entry in execution_log[-5:]:  # Last 5 entries
            print(f"  [{log_entry.get('level')}] {log_entry.get('message')}")


if __name__ == "__main__":
    main()


# Multi-Agent Content Generation System

A sophisticated multi-agent orchestration system that transforms structured product data into multiple content page formats through specialized agents working in a coordinated pipeline.

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [System Design](#system-design)
- [Installation](#installation)
- [Usage](#usage)
- [Workflow](#workflow)
- [Components](#components)
- [Testing](#testing)
- [Design Decisions](#design-decisions)
- [Coding Standards](#coding-standards)

## 🎯 Overview

This system takes structured product JSON data as input and generates three types of content pages:
- **FAQ Pages**: Categorized question-answer pairs
- **Product Pages**: Comprehensive product information with features, usage, and pricing
- **Comparison Pages**: Side-by-side product comparisons with recommendations

The system uses a multi-agent architecture where specialized agents handle different aspects of content generation, coordinated by an Orchestrator Agent.

## 🏗️ Architecture

### High-Level Architecture

```
Input (Product JSON) 
    ↓
[Orchestrator Agent]
    ↓
┌──────────────┬──────────────┬──────────────┐
│   Agent 1    │   Agent 2    │   Agent 3    │
│  Data Parser │  Question    │  Content     │
│              │  Generator   │  Generator   │
└──────────────┴──────────────┴──────────────┘
    ↓              ↓              ↓
[Template Engine Layer]
    ↓
[Content Assembly Layer]
    ↓
Output (JSON Pages)
```

### Agent Communication Flow

```
┌─────────────┐
│ Orchestrator│
└──────┬──────┘
       │
       ├───► Data Parser Agent
       │     └─► ProductModel
       │
       ├───► Question Generator Agent
       │     └─► Categorized Questions
       │
       ├───► Content Generator Agent
       │     └─► FAQ Answers, Summaries, Features
       │
       ├───► Comparison Agent
       │     └─► Comparison Data
       │
       └───► Assembly Agent
             └─► Final JSON Pages
```

## 📐 System Design

### Core Components

1. **Data Models** (`src/models/`)
   - `ProductModel`: Internal product representation
   - `Ingredient`, `UsageGuide`, `Price`: Supporting models
   - `Message`: Agent communication protocol
   - `FAQPage`, `ProductPage`, `ComparisonPage`: Output models

2. **Agents** (`src/agents/`)
   - `OrchestratorAgent`: Coordinates workflow
   - `DataParserAgent`: Parses and validates input
   - `QuestionGeneratorAgent`: Generates categorized questions
   - `ContentGeneratorAgent`: Creates content blocks
   - `ComparisonAgent`: Generates product comparisons
   - `AssemblyAgent`: Assembles final pages

3. **Logic Blocks** (`src/logic_blocks/`)
   - **Extraction**: Extract data from models
   - **Transformation**: Transform data into formatted content
   - **Comparison**: Compare products and calculate scores
   - **Validation**: Validate product data and usage safety
   - **Generation**: Generate new content from product data

4. **Templates** (`templates/`)
   - FAQ template definition
   - Product page template definition
   - Comparison page template definition

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd assignment
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Verify installation:
```bash
python -c "import src; print('Installation successful')"
```

## 💻 Usage

### Basic Usage

Run the system with an input JSON file:

```bash
python main.py examples/input_product.json
```

**Available Example Files**:
- `examples/input_product.json` - GlowBoost Vitamin C Serum (original)
- `examples/input_retinol_serum.json` - NightGlow Retinol Serum
- `examples/input_niacinamide_serum.json` - PoreRefine Niacinamide Serum
- `examples/input_hyaluronic_acid_serum.json` - HydraBoost Hyaluronic Acid Serum
- `examples/input_aha_bha_toner.json` - GlowExfoliate AHA BHA Toner
- `examples/input_peptide_serum.json` - FirmLift Peptide Serum

Try different products:
```bash
python main.py examples/input_retinol_serum.json
python main.py examples/input_niacinamide_serum.json
```

### Input Format

The input JSON should follow this structure:

```json
{
  "product_id": "glowboost-vitamin-c-serum",
  "name": "GlowBoost Vitamin C Serum",
  "concentration": "10%",
  "skin_types": ["oily", "combination", "normal"],
  "ingredients": [
    {
      "name": "Vitamin C (Ascorbic Acid)",
      "purpose": "Brightening and antioxidant protection",
      "concentration": "10%"
    }
  ],
  "benefits": [
    "Brightens skin tone",
    "Reduces dark spots"
  ],
  "usage_instructions": {
    "frequency": "Once daily",
    "time_of_day": "Morning",
    "quantity": "2-3 drops",
    "additional_notes": ["Apply before sunscreen"]
  },
  "side_effects": ["Mild tingling on sensitive skin"],
  "price": {
    "amount": 29.99,
    "currency": "USD",
    "unit": "per bottle"
  }
}
```

### Output

The system generates three JSON files in the `output/` directory:

1. `{product_id}_faq.json` - FAQ page with categorized questions
2. `{product_id}_product.json` - Complete product page
3. `{product_id}_comparison.json` - Product comparison page

## 🔄 Workflow

### Execution Pipeline

```
START
  ↓
[Node 1: Parse Input]
  ├→ Validate JSON
  ├→ Create ProductModel
  └→ Output: product_model
  ↓
[Node 2: Generate Questions]
  ├→ Generate 15+ questions
  ├→ Categorize questions
  └→ Output: question_set
  ↓
[Node 3: Generate Content Blocks]
  ├→ FAQ answers (uses question_set)
  ├→ Product descriptions (uses product_model)
  ├→ Comparison data (uses product_model)
  └→ Output: content_blocks
  ↓
[Node 4: Page Assembly]
  ├→ Assemble FAQ Page
  ├→ Assemble Product Page
  └→ Assemble Comparison Page
  ↓
[Node 5: Validation & Output]
  ├→ Validate JSON schemas
  ├→ Write to files
  └→ Generate execution report
  ↓
END
```

### State Machine

```
States:
  - INITIALIZED
  - PARSING_INPUT
  - GENERATING_QUESTIONS
  - GENERATING_CONTENT
  - ASSEMBLING_PAGES
  - VALIDATING_OUTPUT
  - COMPLETED
  - FAILED
```

## 🧩 Components

### Data Parser Agent

**Responsibility**: Transform raw data into internal models

**Key Functions**:
- `parse_product()`: Parse raw JSON into ProductModel
- `parse_ingredients()`: Extract and normalize ingredients
- `infer_ingredient_purpose()`: Infer purpose from ingredient name
- `normalize_skin_types()`: Standardize skin type strings

### Question Generator Agent

**Responsibility**: Generate categorized questions from product data

**Question Categories**:
1. **Informational**: "What is X? What does it contain?"
2. **Safety**: "Is it safe for Y? Any side effects?"
3. **Usage**: "How to use? When to apply?"
4. **Purchase**: "Price? Where to buy?"
5. **Benefits**: "What results to expect?"
6. **Compatibility**: "Can I use with Z?"

### Content Generator Agent

**Responsibility**: Generate actual content answers/descriptions

**Content Types**:
- FAQ answers
- Product summaries
- Feature blocks
- Usage instructions

### Comparison Agent

**Responsibility**: Generate comparison content

**Functions**:
- Create fictional competitor product
- Compare ingredients, benefits, prices
- Generate recommendations

### Assembly Agent

**Responsibility**: Assemble final page structures

**Functions**:
- Apply template structure
- Inject content blocks
- Validate output schema
- Format for readability

### Orchestrator Agent

**Responsibility**: Coordinate all agents and manage workflow

**Features**:
- State management
- Error handling and retries
- Execution logging
- Output file management

## 🧪 Testing

### Run Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_models.py

# Run with coverage
pytest --cov=src tests/
```

### Test Structure

- `tests/test_models.py`: Data model tests
- `tests/test_logic_blocks.py`: Logic block function tests
- `tests/test_agents.py`: Agent functionality tests
- `tests/test_orchestrator.py`: Orchestrator integration tests

## 🎨 Design Decisions

### 1. Multi-Agent Architecture

**Decision**: Use specialized agents instead of monolithic system

**Rationale**:
- Single Responsibility Principle: Each agent has one clear purpose
- Loose Coupling: Agents communicate via messages, not direct calls
- Extensibility: Easy to add new agents or modify existing ones
- Testability: Each agent can be tested independently

### 2. Message-Based Communication

**Decision**: Agents communicate via structured messages

**Rationale**:
- Decoupling: Agents don't need to know about each other's implementation
- Traceability: Messages include correlation IDs for tracking
- Error Handling: Standardized error message format
- Future-Proof: Can easily add pub-sub or async processing

### 3. Logic Blocks as Pure Functions

**Decision**: Content logic implemented as pure, reusable functions

**Rationale**:
- Reusability: Same logic can be used by multiple agents
- Testability: Pure functions are easy to test
- Maintainability: Logic changes don't affect agent structure
- Composition: Complex behaviors built from simple blocks

### 4. Template System

**Decision**: Use declarative template definitions

**Rationale**:
- Separation of Concerns: Structure separate from content
- Flexibility: Easy to modify page structure without code changes
- Validation: Templates define required blocks and validation rules
- Consistency: Ensures all pages follow same structure

### 5. Strong Typing with Pydantic

**Decision**: Use Pydantic for data validation and serialization

**Rationale**:
- Type Safety: Catch errors at runtime
- Validation: Automatic validation of input data
- Documentation: Models serve as documentation
- JSON Schema: Automatic schema generation

## 📝 Coding Standards

### Naming Conventions

- **Classes**: PascalCase (e.g., `ProductModel`, `DataParserAgent`)
- **Functions/Methods**: snake_case (e.g., `extract_benefits_list`, `process`)
- **Constants**: UPPER_SNAKE_CASE (e.g., `INGREDIENT_PURPOSES`)
- **Files**: snake_case (e.g., `data_parser.py`, `question_generator.py`)

### Code Organization

- **Modularity**: Each agent in separate file
- **Separation of Concerns**: Models, agents, logic blocks in separate modules
- **DRY Principle**: Reusable logic blocks instead of duplicated code
- **Documentation**: Docstrings for all classes and functions

### Error Handling

- **Custom Exceptions**: Domain-specific exceptions (`ParseError`, `ValidationError`)
- **Graceful Degradation**: System continues even if some agents fail
- **Error Messages**: Clear, actionable error messages
- **Logging**: Structured logging with correlation IDs

### Code Quality

- **Type Hints**: Type annotations for all function parameters and returns
- **Docstrings**: Comprehensive docstrings explaining purpose and usage
- **Comments**: Comments for complex logic and design decisions
- **Formatting**: Consistent indentation and spacing

## 📊 Example Output

### FAQ Page Example

```json
{
  "page_type": "faq",
  "product_reference": "glowboost-vitamin-c-serum",
  "generated_at": "2025-12-28T10:30:00Z",
  "version": "1.0",
  "metadata": {
    "total_questions": 10,
    "categories": ["safety", "usage", "benefits"],
    "generation_agent": "content_generator_v1"
  },
  "questions": [
    {
      "id": "q1",
      "category": "usage",
      "question": "How do I use GlowBoost Vitamin C Serum?",
      "answer": "To use GlowBoost Vitamin C Serum: Frequency: Once daily Time: Morning Amount: 2-3 drops...",
      "tags": ["application", "morning-routine"],
      "related_questions": []
    }
  ]
}
```

## 🔧 Extensibility

### Adding New Page Types

1. Create template definition in `templates/`
2. Add assembly logic in `AssemblyAgent`
3. Register with Orchestrator
4. No changes needed to existing agents

### Adding New Agents

1. Create agent class inheriting from `BaseAgent`
2. Implement `process()` method
3. Register with Orchestrator
4. Add to orchestration graph

### Adding New Logic Blocks

1. Create function in appropriate module (`extraction`, `transformation`, etc.)
2. Add to `__init__.py` exports
3. Use in agents as needed

## 📚 Additional Resources

- **Design Document**: See the comprehensive design document for detailed architecture
- **Examples**: Check `examples/` directory for sample input files
- **Templates**: See `templates/` for template definitions

## 🤝 Contributing

When contributing to this project:

1. Follow the established coding standards
2. Write tests for new functionality
3. Update documentation as needed
4. Ensure all tests pass before submitting

## 📄 License

This project is part of an assignment submission.

## 👤 Author

Rohit999zzz

---

**Note**: This system demonstrates enterprise-level software design principles including separation of concerns, modularity, extensibility, and maintainability. All code follows strict coding standards and best practices.


# Project Documentation

## Problem Statement

Design and implement a modular agentic automation system that takes a small product dataset and automatically generates structured, machine-readable content pages. The system must transform raw product data into three distinct page types (FAQ, Product Description, and Comparison) through a multi-agent orchestration workflow.

### Key Challenges

1. **Multi-Agent Coordination**: Design a system where specialized agents work together without tight coupling
2. **Content Generation**: Automatically generate meaningful questions, answers, and product descriptions from limited input data
3. **Template-Based Assembly**: Create flexible templates that define page structure without hardcoding content
4. **Reusable Logic**: Build composable logic blocks that can transform data into various content formats
5. **Structured Output**: Ensure all outputs are clean, machine-readable JSON suitable for downstream systems

## Solution Overview

This system implements a **multi-agent orchestration architecture** where specialized agents collaborate through message-based communication to transform product data into structured content pages. The solution emphasizes:

- **Modularity**: Each agent has a single, well-defined responsibility
- **Extensibility**: New agents, templates, and logic blocks can be added without modifying existing code
- **Reusability**: Content logic blocks are pure functions that can be composed in different ways
- **Automation**: The entire pipeline runs autonomously from input to output

### High-Level Architecture

```
Input (Product JSON)
    ↓
[Orchestrator Agent] - Coordinates workflow
    ↓
┌─────────────────┬─────────────────┬─────────────────┐
│ Data Parser     │ Question Gen    │ Content Gen     │
│ Agent           │ Agent            │ Agent            │
└─────────────────┴─────────────────┴─────────────────┘
    ↓                  ↓                  ↓
[Logic Blocks] - Reusable transformation functions
    ↓
[Template System] - Declarative page definitions
    ↓
[Assembly Agent] - Combines content into pages
    ↓
Output (3 JSON Pages: FAQ, Product, Comparison)
```

## Scopes & Assumptions

### In Scope

- **Input Processing**: Parsing and validating product JSON data
- **Question Generation**: Creating 15+ categorized questions from product data
- **Content Generation**: Generating FAQ answers, product descriptions, and feature blocks
- **Comparison Generation**: Creating fictional competitor products and comparison matrices
- **Page Assembly**: Combining content blocks into structured page outputs
- **Template System**: Declarative template definitions for page structure
- **Logic Blocks**: Reusable functions for data transformation

### Out of Scope

- **External Data Sources**: System operates only on provided input data
- **LLM Integration**: Content generation uses rule-based logic, not external LLM APIs
- **UI/Website**: Output is JSON only, no frontend components
- **Real-Time Processing**: System processes one product at a time
- **Database Storage**: Outputs are written to files, no database integration
- **Authentication/Authorization**: Not required for this assignment

### Assumptions

1. **Input Data Quality**: Input JSON follows expected schema with required fields
2. **Single Product Processing**: System processes one product per execution
3. **Fictional Competitors**: Comparison pages use algorithmically generated competitor products
4. **Content Rules**: Content generation follows predefined templates and logic rules
5. **Output Format**: All outputs are JSON files in a designated output directory

## System Design

### 1. Agent Architecture

The system consists of six specialized agents, each with a clear responsibility:

#### 1.1 Orchestrator Agent
**Responsibility**: Coordinate workflow and manage execution state

**Key Functions**:
- Parse incoming requests
- Route tasks to appropriate agents
- Manage execution state machine
- Aggregate results from multiple agents
- Handle errors and retries
- Write final output files

**State Management**:
- Maintains execution graph
- Tracks completion status
- Logs agent interactions
- Manages error recovery

#### 1.2 Data Parser Agent
**Responsibility**: Transform raw JSON into structured internal models

**Key Functions**:
- Validate input schema
- Extract and normalize fields
- Infer missing relationships (e.g., ingredient purposes)
- Create canonical ProductModel representation
- Handle data type conversions

**Logic Blocks Used**:
- `parse_ingredients()`: Extract and normalize ingredient data
- `normalize_skin_types()`: Standardize skin type strings
- `infer_ingredient_purpose()`: Infer purpose from ingredient names
- `extract_pricing()`: Parse price information

#### 1.3 Question Generator Agent
**Responsibility**: Generate categorized user questions from product data

**Question Categories**:
1. **Informational**: "What is X? What does it contain?"
2. **Safety**: "Is it safe for Y? Any side effects?"
3. **Usage**: "How to use? When to apply?"
4. **Purchase**: "Price? Where to buy?"
5. **Benefits**: "What results to expect?"
6. **Compatibility**: "Can I use with Z?"

**Generation Strategy**:
- Template-based question generation per category
- Context-aware question formulation
- Priority scoring (importance ranking)
- Returns top 15 questions sorted by priority

#### 1.4 Content Generator Agent
**Responsibility**: Generate actual content answers and descriptions

**Content Types**:
- FAQ answers (category-specific)
- Product summaries
- Feature blocks (ingredient highlights)
- Usage instructions

**Logic Blocks Used**:
- `generate_faq_answer()`: Category-specific answer generation
- `generate_product_summary()`: Product overview creation
- `generate_feature_block()`: Ingredient feature lists
- `generate_usage_instructions()`: Usage guide formatting

#### 1.5 Comparison Agent
**Responsibility**: Generate comparison content between products

**Functions**:
- Create fictional competitor (Product B) with realistic variations
- Compare ingredients, benefits, and prices
- Generate comparison matrices
- Create recommendation logic

**Logic Blocks Used**:
- `create_competitor_profile()`: Generate fictional product
- `compare_ingredient_lists()`: Ingredient comparison
- `compare_benefits()`: Benefit comparison
- `calculate_value_score()`: Price-to-benefit scoring
- `generate_recommendation()`: Recommendation logic

#### 1.6 Assembly Agent
**Responsibility**: Assemble final page structures from content blocks

**Functions**:
- Load template definitions
- Inject content blocks into template structure
- Validate output schema
- Format for readability
- Add metadata (timestamps, versions)

### 2. Automation Flow / Orchestration Graph

The system uses a **state machine-based orchestration** with the following execution pipeline:

```
INITIALIZED
    ↓
PARSING_INPUT
    ├→ Data Parser Agent
    └→ Output: ProductModel
    ↓
GENERATING_QUESTIONS
    ├→ Question Generator Agent
    └→ Output: 15+ Categorized Questions
    ↓
GENERATING_CONTENT
    ├→ Content Generator Agent (FAQ answers)
    ├→ Content Generator Agent (Product summary)
    ├→ Content Generator Agent (Features)
    ├→ Content Generator Agent (Usage)
    └→ Comparison Agent (Comparison data)
    ↓
ASSEMBLING_PAGES
    ├→ Assembly Agent (FAQ page)
    ├→ Assembly Agent (Product page)
    └→ Assembly Agent (Comparison page)
    ↓
VALIDATING_OUTPUT
    ├→ Validate JSON schemas
    ├→ Write to files
    └→ Generate execution report
    ↓
COMPLETED
```

**State Transitions**:
- Each successful step advances to next state
- Errors transition to FAILED state
- Orchestrator manages state transitions
- State is logged for observability

### 3. Message-Based Communication

Agents communicate via structured messages:

```python
Message:
  - message_id: UUID
  - sender_agent: string
  - receiver_agent: string
  - message_type: enum (REQUEST, RESPONSE, ERROR)
  - payload: dict
  - timestamp: datetime
  - correlation_id: UUID (for tracking)
```

**Communication Patterns**:
- **Request-Response**: Orchestrator → Agent → Orchestrator
- **Error Propagation**: Agents return ERROR messages on failure
- **Correlation Tracking**: Messages include correlation IDs for tracing

### 4. Reusable Logic Blocks

Logic blocks are **pure, reusable functions** organized by category:

#### 4.1 Extraction Blocks
- `extract_benefits_list()`: Extract benefits from product
- `extract_key_ingredients()`: Get top ingredients with concentration
- `extract_usage_steps()`: Extract usage steps from guide

#### 4.2 Transformation Blocks
- `benefits_to_copy()`: Transform benefits to marketing copy
- `ingredients_to_feature_list()`: Convert ingredients to feature format
- `price_to_display_format()`: Format price for display

#### 4.3 Comparison Blocks
- `compare_ingredient_lists()`: Compare ingredients between products
- `compare_benefits()`: Compare benefits (pros/cons)
- `calculate_value_score()`: Calculate value score (benefits/price)

#### 4.4 Validation Blocks
- `validate_skin_type_match()`: Check skin type compatibility
- `check_ingredient_conflict()`: Detect ingredient conflicts
- `validate_usage_safety()`: Validate usage safety

#### 4.5 Generation Blocks
- `generate_tagline()`: Generate product tagline
- `generate_summary()`: Generate product summary
- `generate_recommendation()`: Generate comparison recommendations

**Design Principles**:
- Pure functions (no side effects)
- Composable (can be combined)
- Testable (easy to unit test)
- Reusable (used by multiple agents)

### 5. Template System

Templates are **declarative definitions** that specify page structure:

#### 5.1 Template Structure

```json
{
  "template_id": "faq_template_v1",
  "template_name": "FAQ Page Template",
  "version": "1.0",
  "sections": ["header", "questions", "footer"],
  "required_blocks": ["title_block", "qa_block", "disclaimer_block"],
  "optional_blocks": ["related_questions_block"],
  "validation_rules": ["minimum_5_questions", "each_question_must_have_answer"],
  "output_schema": {...}
}
```

#### 5.2 Template Types

**FAQ Template**:
- Sections: header, questions, footer
- Required: title, Q&A pairs (min 5), disclaimer
- Output: JSON with questions array

**Product Template**:
- Sections: hero, overview, key_features, usage_guide, safety_info, pricing
- Required: product_summary, ingredients, benefits, usage
- Output: JSON with structured sections

**Comparison Template**:
- Sections: comparison_header, product_profiles, comparison_table, recommendation
- Required: product profiles (x2), comparison matrix, recommendation
- Output: JSON with comparison data

#### 5.3 Template Engine

The Assembly Agent uses templates to:
1. Load template definition
2. Validate required blocks are present
3. Inject content blocks into template structure
4. Validate output against schema
5. Format and return final page

### 6. Data Flow

#### 6.1 Input Processing
```
Raw JSON
  → Data Parser Agent
  → Validation & Normalization
  → ProductModel (internal representation)
```

#### 6.2 Question Generation
```
ProductModel
  → Question Generator Agent
  → Category-based question templates
  → 15+ Categorized Questions
```

#### 6.3 Content Generation
```
ProductModel + Questions
  → Content Generator Agent
  → Logic blocks (extraction, transformation, generation)
  → Content Blocks (FAQ answers, summaries, features)
```

#### 6.4 Comparison Generation
```
ProductModel
  → Comparison Agent
  → Generate Product B (fictional)
  → Compare using logic blocks
  → Comparison Data
```

#### 6.5 Page Assembly
```
Content Blocks + Templates
  → Assembly Agent
  → Template injection
  → Schema validation
  → Final JSON Pages
```

### 7. Output Structure

#### 7.1 FAQ Page JSON
```json
{
  "page_type": "faq",
  "product_reference": "glowboost-vitamin-c-serum",
  "generated_at": "2025-12-28T10:30:00Z",
  "version": "1.0",
  "metadata": {
    "total_questions": 10,
    "categories": ["safety", "usage", "benefits"]
  },
  "questions": [
    {
      "id": "q1",
      "category": "usage",
      "question": "How do I use...",
      "answer": "...",
      "tags": [],
      "related_questions": []
    }
  ]
}
```

#### 7.2 Product Page JSON
```json
{
  "page_type": "product",
  "product": {
    "id": "glowboost-vitamin-c-serum",
    "name": "GlowBoost Vitamin C Serum",
    "tagline": "..."
  },
  "sections": {
    "hero": {...},
    "overview": {...},
    "key_features": [...],
    "usage_guide": {...},
    "safety_information": {...},
    "pricing": {...}
  },
  "metadata": {...}
}
```

#### 7.3 Comparison Page JSON
```json
{
  "page_type": "comparison",
  "products": {
    "product_a": {...},
    "product_b": {...}
  },
  "comparison_matrix": {
    "ingredients": {...},
    "benefits": {...},
    "price": {...}
  },
  "recommendation": {
    "for_oily_skin": "product_a",
    "for_budget_conscious": "product_b",
    "reasoning": [...]
  },
  "metadata": {...}
}
```

### 8. Error Handling & Resilience

**Error Types**:
- Parse Errors: Invalid JSON, missing fields
- Validation Errors: Schema mismatches
- Generation Errors: Content generation failures
- System Errors: File I/O, network issues

**Handling Strategy**:
- Try-catch at agent level
- Error messages propagated via Message protocol
- Orchestrator handles retries and fallbacks
- Execution log tracks all errors
- Graceful degradation (partial outputs if possible)

### 9. Extensibility Design

**Adding New Page Types**:
1. Create template definition
2. Add assembly logic in AssemblyAgent
3. Register with Orchestrator
4. No changes to existing agents

**Adding New Agents**:
1. Inherit from BaseAgent
2. Implement process() method
3. Register with Orchestrator
4. Add to orchestration graph

**Adding New Logic Blocks**:
1. Create function in appropriate module
2. Add to __init__.py exports
3. Use in agents as needed

### 10. Design Principles Applied

1. **Single Responsibility**: Each agent does ONE thing well
2. **Loose Coupling**: Agents communicate via messages, not direct calls
3. **High Cohesion**: Related logic grouped in blocks
4. **Dependency Inversion**: Agents depend on interfaces, not implementations
5. **Open/Closed**: Open for extension (new templates), closed for modification
6. **Composition over Inheritance**: Complex behaviors from simple blocks
7. **DRY**: Reusable logic blocks prevent duplication
8. **Separation of Concerns**: Models, agents, logic, templates are separate

## System Diagrams

### Agent Communication Flow

```
┌─────────────┐
│ Orchestrator│
└──────┬──────┘
       │
       ├───► Data Parser ──► ProductModel
       │
       ├───► Question Generator ──► Questions
       │
       ├───► Content Generator ──► Content Blocks
       │
       ├───► Comparison Agent ──► Comparison Data
       │
       └───► Assembly Agent ──► Final Pages
```

### Execution Pipeline (DAG)

```
[Parse Input]
    ↓
[Generate Questions] ──┐
    ↓                   │
[Generate Content] ────┤ (parallel eligible)
    ↓                   │
[Assemble Pages] ──────┘
    ↓
[Write Output]
```

### Data Transformation Flow

```
Raw JSON
  → ProductModel (structured)
  → Questions (categorized)
  → Content Blocks (formatted)
  → Page Structures (templated)
  → JSON Output (final)
```

## Implementation Details

### Technology Stack
- **Language**: Python 3.8+
- **Validation**: Pydantic v2 (type safety, JSON schema)
- **Testing**: pytest
- **Structure**: Modular package architecture

### Key Design Decisions

1. **Pydantic Models**: Strong typing and automatic validation
2. **Message Protocol**: Standardized agent communication
3. **Pure Functions**: Logic blocks are side-effect-free
4. **Template JSON**: Declarative, not code-based templates
5. **State Machine**: Clear execution states for observability

### File Structure

```
assignment/
├── src/
│   ├── agents/          # All agent implementations
│   ├── models/          # Data models (Pydantic)
│   ├── logic_blocks/    # Reusable logic functions
│   └── exceptions.py   # Custom exceptions
├── tests/               # Unit tests
├── templates/           # Template definitions (JSON)
├── examples/            # Example input files
├── output/              # Generated output (runtime)
├── docs/                # Documentation
└── main.py              # Entry point
```

## Conclusion

This system demonstrates a production-ready multi-agent architecture that:
- Separates concerns through specialized agents
- Enables extensibility through templates and logic blocks
- Provides observability through state management and logging
- Ensures quality through type safety and validation
- Delivers structured, machine-readable outputs

The design follows software engineering best practices and is ready for extension to handle additional page types, agents, and content generation strategies.


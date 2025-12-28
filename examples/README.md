# Example Input Files

This directory contains example product JSON files that can be used to test the Multi-Agent Content Generation System.

## Available Examples

### 1. `input_product.json`
**GlowBoost Vitamin C Serum**
- Original example from assignment
- 10% Vitamin C concentration
- Suitable for: Oily, Combination, Normal skin
- Key ingredients: Vitamin C, Hyaluronic Acid, Vitamin E

### 2. `input_retinol_serum.json`
**NightGlow Retinol Serum**
- 0.5% Retinol concentration
- Suitable for: Normal, Dry, Mature skin
- Key ingredients: Retinol, Peptides, Ceramides
- Anti-aging focused

### 3. `input_niacinamide_serum.json`
**PoreRefine Niacinamide Serum**
- 10% Niacinamide concentration
- Suitable for: Oily, Combination, Acne-prone skin
- Key ingredients: Niacinamide, Zinc PCA, Allantoin
- Pore refinement and oil control

### 4. `input_hyaluronic_acid_serum.json`
**HydraBoost Hyaluronic Acid Serum**
- 2% Hyaluronic Acid concentration
- Suitable for: Dry, Normal, Sensitive, Dehydrated skin
- Key ingredients: Hyaluronic Acid, Glycerin, Aloe Vera
- Intense hydration

### 5. `input_aha_bha_toner.json`
**GlowExfoliate AHA BHA Toner**
- 5% AHA, 2% BHA concentration
- Suitable for: Oily, Combination, Normal skin
- Key ingredients: Glycolic Acid, Salicylic Acid, Witch Hazel
- Exfoliation and pore unclogging

### 6. `input_peptide_serum.json`
**FirmLift Peptide Serum**
- 5% Peptides concentration
- Suitable for: Mature, Normal, Dry skin
- Key ingredients: Matrixyl 3000, Argireline, Copper Peptides
- Anti-aging and firming

## Usage

Run the system with any example file:

```bash
python main.py examples/input_product.json
python main.py examples/input_retinol_serum.json
python main.py examples/input_niacinamide_serum.json
python main.py examples/input_hyaluronic_acid_serum.json
python main.py examples/input_aha_bha_toner.json
python main.py examples/input_peptide_serum.json
```

## Input Format

All example files follow the same JSON structure:

```json
{
  "product_id": "unique-product-id",
  "name": "Product Name",
  "concentration": "X%",
  "skin_types": ["type1", "type2"],
  "ingredients": [
    {
      "name": "Ingredient Name",
      "purpose": "Purpose description",
      "concentration": "X%"
    }
  ],
  "benefits": ["Benefit 1", "Benefit 2"],
  "usage_instructions": {
    "frequency": "Usage frequency",
    "time_of_day": "When to use",
    "quantity": "Amount to use",
    "additional_notes": ["Note 1", "Note 2"]
  },
  "side_effects": ["Effect 1"],
  "price": {
    "amount": 999,
    "currency": "INR",
    "unit": "per bottle"
  }
}
```

## Output

Each example will generate three JSON files in the `output/` directory:
- `{product_id}_faq.json` - FAQ page with Q&As
- `{product_id}_product.json` - Complete product page
- `{product_id}_comparison.json` - Comparison page with fictional competitor


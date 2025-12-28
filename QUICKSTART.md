# Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run with Example Data

```bash
python main.py examples/input_product.json
```

### Step 3: Check Output

The system will generate three JSON files in the `output/` directory:
- `glowboost-vitamin-c-serum_faq.json`
- `glowboost-vitamin-c-serum_product.json`
- `glowboost-vitamin-c-serum_comparison.json`

### Step 4: Run Tests

```bash
pytest
```

## 📝 Creating Your Own Input

Create a JSON file following this structure:

```json
{
  "product_id": "your-product-id",
  "name": "Your Product Name",
  "concentration": "10%",
  "skin_types": ["oily", "normal"],
  "ingredients": [
    {
      "name": "Ingredient Name",
      "purpose": "Purpose description",
      "concentration": "5%"
    }
  ],
  "benefits": ["Benefit 1", "Benefit 2"],
  "usage_instructions": {
    "frequency": "Once daily",
    "time_of_day": "Morning",
    "quantity": "2-3 drops",
    "additional_notes": []
  },
  "side_effects": [],
  "price": {
    "amount": 29.99,
    "currency": "USD",
    "unit": "per bottle"
  }
}
```

Then run:
```bash
python main.py your-input-file.json
```

## 🔍 Understanding the Output

### FAQ Page
Contains categorized questions and answers about the product.

### Product Page
Complete product information including:
- Hero section with name and tagline
- Overview description
- Key features (ingredients)
- Usage guide
- Safety information
- Pricing

### Comparison Page
Side-by-side comparison with:
- Product A (your product)
- Product B (generated competitor)
- Comparison matrix
- Recommendations

## 🛠️ Troubleshooting

### Common Issues

1. **Import Errors**: Make sure you're in the project root directory
2. **File Not Found**: Check that input file path is correct
3. **JSON Errors**: Validate your JSON syntax
4. **Output Directory**: The system creates `output/` automatically

### Getting Help

- Check the full README.md for detailed documentation
- Review example files in `examples/` directory
- Run tests to verify installation: `pytest`


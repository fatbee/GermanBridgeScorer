import json

try:
    with open('GermanBridge_Colab.ipynb', 'r', encoding='utf-8') as f:
        nb = json.load(f)
    print(f'✅ Valid notebook with {len(nb["cells"])} cells')
    for i, cell in enumerate(nb["cells"], 1):
        print(f'  Cell {i}: {cell["cell_type"]}')
except Exception as e:
    print(f'❌ Error: {e}')


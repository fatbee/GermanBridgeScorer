#!/usr/bin/env python3
"""Build a valid Google Colab notebook"""
import json

# Create notebook structure
nb = {
    "nbformat": 4,
    "nbformat_minor": 0,
    "metadata": {
        "colab": {"provenance": []},
        "kernelspec": {"name": "python3", "display_name": "Python 3"},
        "language_info": {"name": "python"}
    },
    "cells": [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# German Bridge Scorer\\n",
                "\\n",
                "Interactive scorer for German Bridge (2-8 players)\\n",
                "\\n",
                "**Instructions:**\\n",
                "1. Run all cells (Runtime -> Run all)\\n",
                "2. Use the interactive interface below"
            ]
        },
        {
            "cell_type": "code",
            "metadata": {},
            "source": "!pip install pandas ipywidgets -q\\nimport pandas as pd\\nimport random\\nfrom datetime import datetime\\nfrom IPython.display import display, clear_output\\nimport ipywidgets as widgets\\nprint('Ready!')",
            "execution_count": None,
            "outputs": []
        }
    ]
}

# Read the scorer class from file
with open('german_bridge_scorer.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract class definition
start_idx = content.find('class GermanBridgeScorer:')
end_idx = content.find('\\nif __name__')
if end_idx == -1:
    end_idx = len(content)

class_code = content[start_idx:end_idx].strip()

# Add scorer class cell
nb["cells"].append({
    "cell_type": "code",
    "metadata": {},
    "source": class_code + "\\n\\nprint('Scorer class loaded!')",
    "execution_count": None,
    "outputs": []
})

# Save
with open('GermanBridge_Colab.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=2, ensure_ascii=False)

print("Notebook created successfully!")


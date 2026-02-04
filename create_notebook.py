#!/usr/bin/env python3
"""Create a valid Jupyter notebook for Google Colab"""

import json

# Read the scorer class
with open('german_bridge_scorer.py', 'r', encoding='utf-8') as f:
    scorer_code = f.read()

# Extract just the class definition (remove CLI code)
class_start = scorer_code.find('class GermanBridgeScorer:')
class_end = scorer_code.find('\nif __name__')
if class_end == -1:
    class_end = len(scorer_code)
scorer_class = scorer_code[class_start:class_end].strip()

notebook = {
    "nbformat": 4,
    "nbformat_minor": 0,
    "metadata": {
        "colab": {
            "provenance": [],
            "collapsed_sections": []
        },
        "kernelspec": {
            "name": "python3",
            "display_name": "Python 3"
        },
        "language_info": {
            "name": "python"
        }
    },
    "cells": []
}

# Cell 1: Title
notebook["cells"].append({
    "cell_type": "markdown",
    "source": [
        "# 🎴 德國橋牌計分器 German Bridge Scorer\n",
        "\n",
        "## ✨ Features\n",
        "- **Flexible Players**: 2-8 players (4 players = N/E/S/W, others = P1/P2/P3...)\n",
        "- **Random Trump**: Auto-generate ♠ ♥ ♦ ♣\n",
        "- **Custom Cards**: Any number per round\n",
        "- **Auto Scoring**: Made = (tricks)² + 10, Failed = -(diff)²\n",
        "\n",
        "## 📖 Rules\n",
        "1. Each round has a certain number of cards\n",
        "2. Players bid how many tricks they'll win\n",
        "3. **Critical**: Total bids must NOT equal number of cards!\n",
        "4. Play the round and record tricks won\n",
        "5. Scoring:\n",
        "   - Made contract: (tricks)² + 10 points\n",
        "   - Failed contract: -(difference)² points\n",
        "\n",
        "## 🚀 Instructions\n",
        "1. Run Cell 1: Install & Import\n",
        "2. Run Cell 2: Load Scorer Class\n",
        "3. Run Cell 3: Interactive UI (Main Interface)"
    ],
    "metadata": {"id": "title"}
})

# Cell 2: Install
notebook["cells"].append({
    "cell_type": "code",
    "source": [
        "# Cell 1: Install and Import\n",
        "!pip install pandas ipywidgets -q\n",
        "import pandas as pd\n",
        "from datetime import datetime\n",
        "import random\n",
        "from IPython.display import display, clear_output, HTML\n",
        "import ipywidgets as widgets\n",
        "print('✅ Ready!')"
    ],
    "metadata": {"id": "install"},
    "execution_count": None,
    "outputs": []
})

# Cell 3: Scorer Class
notebook["cells"].append({
    "cell_type": "code",
    "source": [
        "# Cell 2: German Bridge Scorer Class\n",
        "\n",
        scorer_class,
        "\n",
        "print('✅ GermanBridgeScorer class loaded!')"
    ],
    "metadata": {"id": "scorer_class"},
    "execution_count": None,
    "outputs": []
})

# Save notebook
with open('GermanBridge_Colab.ipynb', 'w', encoding='utf-8') as f:
    json.dump(notebook, f, indent=1, ensure_ascii=False)

print("✅ Notebook created: GermanBridge_Colab.ipynb")


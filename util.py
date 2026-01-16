import logging
import re
import json
from pathlib import Path

def load_file(file_path: str) -> str:
    return Path(file_path).read_text().strip()

def get_logger(name: str) -> logging.Logger:
    logging.basicConfig(
        format='%(asctime)s - %(levelname)s - %(message)s',
        level=logging.INFO
    )
    return logging.getLogger(name)

def extract_json(text: str) -> dict:
    try:
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            return json.loads(match.group())

    except json.JSONDecodeError as e:
        print(f"Error decoding JSON: {e}")
        return {
            "query": "<original user query>",
            "hard_constraints": [ ... ],
            "soft_preferences": [ ... ],
            "recommendations": [
                {
                "product_name": "...",
                "criteria_met": [ ... ],
                "tradeoffs": [ ... ],
                "explanation": "..."
                }
            ],
            "alternatives": [
                {
                "product_name": "...",
                "differences": "..."
                }
            ]
        }
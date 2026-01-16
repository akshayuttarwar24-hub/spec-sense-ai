from typing import Dict, Any
from util import extract_json, get_logger

logger = get_logger(__name__)

class Parser:
    
    def parse(self, llm_output: str) -> Dict[str, Any]:
        logger.info("Parsing output response...")
        try:
            return extract_json(llm_output)
        except Exception as e:
            logger.error(f"Error parsing response: {e}")
            return None

   
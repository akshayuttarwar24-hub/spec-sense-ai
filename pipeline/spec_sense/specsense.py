from typing import Dict, Any
from util import get_logger
from .parser import Parser
from .builder import build_prompt
from .executor import LLMExecutor

logger = get_logger(__name__)

class SpecSense:
    def __init__(self):
        self.parser = Parser()
        self.executor = LLMExecutor()
        logger.info("SpecSense initialized")

    def specsense(self, user_input: str) -> Dict[str, Any]:
        logger.info("Running SpecSense...")
        try:
            full_prompt = build_prompt(user_input)
            raw_response = self.executor.execute(full_prompt)
            parsed_output = self.parser.parse(raw_response)
            return parsed_output
        except Exception as e:
            logger.error(f"Error in SpecSense: {e}")
            return []
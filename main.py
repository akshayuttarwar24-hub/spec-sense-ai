from pathlib import Path
import sys
from pipeline.spec_sense.specsense import SpecSense
from util import get_logger

#Path Normalization
project_root = Path(__file__).parent
sys.path.append(str(project_root))
logger = get_logger(__name__)

def main():
    logger.info("SpecSense started")
    spec_sense = SpecSense()
    try:
        response = spec_sense.specsense("I want a lightweight laptop under ₹30k with good battery life.")
        print(f"SpecSense Response: {response}")
    except Exception as e:
        logger.error(f"Error running SpecSense: {e}")
    finally:
        logger.info("SpecSense finished")

if __name__ == "__main__":
    main()

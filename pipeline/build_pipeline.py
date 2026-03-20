from src.data_loader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
import utils.custom_exception as CustomException

load_dotenv()

logger = get_logger(__name__)

def main():
    try:
        logger.info("Starting to build pipleline...")
        
        loader = AnimeDataLoader("data/anime_with_synopsis.csv","data/anime_updated.csv")
        
        processed_csv = loader.load_and_process()
        
        logger.info("Data loaded and processed successfully...")
        
        vector_builder = VectorStoreBuilder(csv_path=processed_csv)
        
        vector_builder.build_and_save_vector_store()
        
        logger.info("Vector store built and saved successfully...")
    
    except Exception as e:
        logger.error(f"Failed to build pipeline: {str(e)}")
        raise CustomException("Error During Pipeline Building", e)
    
if __name__ == "__main__":
    main()
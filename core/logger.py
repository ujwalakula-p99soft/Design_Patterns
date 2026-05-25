import logging
import os

class SingletonLogger:
    _instance = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            os.makedirs("logs", exist_ok=True)
            
            # basicConfig sets up both console and file output globally
            logging.basicConfig(
                level=logging.INFO,
                format="%(asctime)s - %(levelname)s - %(message)s",
                handlers=[
                    logging.FileHandler("logs/app.log"),
                    logging.StreamHandler()
                ]
            )
            cls._instance = logging.getLogger("AppLogger")
            
        return cls._instance

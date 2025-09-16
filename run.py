#!/usr/bin/env python3
"""
Startup script for the Roleplay & Chat API
"""
import uvicorn
import sys
import os
import logging
from config import config

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Main function to start the API server"""
    logger.info("Starting Roleplay & Chat API...")
    logger.info(f"Model: {config.MODEL_NAME}")
    logger.info(f"Host: {config.HOST}")
    logger.info(f"Port: {config.PORT}")
    
    try:
        uvicorn.run(
            "main:app",
            host=config.HOST,
            port=config.PORT,
            reload=config.DEBUG,
            log_level="info",
            access_log=True
        )
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Error starting server: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
import sys
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from controller.app_controller import AppController
from utils.logger import system_logger

def main():
    try:
        system_logger.info("Starting Gadgets Price Intelligence System...")
        app = AppController()
        app.run()
        
    except Exception as e:
        system_logger.error(f"Application startup failed: {str(e)}")
        print(f"Error starting application: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
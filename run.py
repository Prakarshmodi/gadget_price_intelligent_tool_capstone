import sys
import os
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    else:
        print(f"✅ Python version: {sys.version.split()[0]}")

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit', 'pymysql', 'scikit-learn', 
        'pandas', 'numpy', 'pathlib'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} is missing")
    
    if missing_packages:
        print(f"\n📦 Missing packages: {', '.join(missing_packages)}")
        print("Install them using: pip install -r requirements.txt")
        return False
    
    return True

def check_database_connection():
    """Check database connection (optional)"""
    try:
        import pymysql
        from config.settings import settings
        
        connection = pymysql.connect(**settings.DB_CONFIG)
        connection.close()
        print("✅ Database connection successful")
        return True
    except Exception as e:
        print(f"⚠️  Database connection failed: {str(e)}")
        print("   The application will still run but database features may not work")
        return False

def create_directories():
    """Create necessary directories"""
    directories = ['logs', 'models', 'data']
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Directory '{directory}' ready")

def run_streamlit_app():
    """Run the Streamlit application"""
    print("\n🚀 Starting Laptop Price Prediction System...")
    print("📱 Access the app at: http://localhost:8501")
    print("🛑 Press Ctrl+C to stop the application")
    
    try:
        # Run streamlit with main.py
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "main.py",
            "--server.port", "8501",
            "--server.headless", "true",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {str(e)}")
        sys.exit(1)

def show_help():
    """Show help information"""
    help_text = """
    🔧 Laptop Price Prediction System - Run Script
    
    Usage: python run.py [options]
    
    Options:
      --help, -h         Show this help message
      --check, -c        Run system checks only
      --dev, -d          Run in development mode
      --port PORT        Specify port number (default: 8501)
      --host HOST        Specify host address (default: localhost)
    
    Examples:
      python run.py              # Start the application
      python run.py --check      # Run system checks
      python run.py --port 8502  # Start on port 8502
    """
    print(help_text)

def run_checks_only():
    """Run system checks without starting the app"""
    print("🔍 Running system checks...\n")
    
    check_python_version()
    deps_ok = check_dependencies()
    db_ok = check_database_connection()
    create_directories()
    
    print("\n📋 System Check Summary:")
    print(f"   Python Version: ✅")
    print(f"   Dependencies: {'✅' if deps_ok else '❌'}")
    print(f"   Database: {'✅' if db_ok else '⚠️'}")
    print(f"   Directories: ✅")
    
    if deps_ok:
        print("\n🎉 System is ready! Run 'python run.py' to start the application")
    else:
        print("\n⚠️  Please install missing dependencies before running the application")

def main():
    """Main function to handle command line arguments"""
    args = sys.argv[1:]
    
    # Parse command line arguments
    if '--help' in args or '-h' in args:
        show_help()
        return
    
    if '--check' in args or '-c' in args:
        run_checks_only()
        return
    
    # Get port from arguments
    port = "8501"
    if '--port' in args:
        try:
            port_index = args.index('--port')
            port = args[port_index + 1]
        except (IndexError, ValueError):
            print("❌ Invalid port specification")
            return
    
    # Get host from arguments
    host = "localhost"
    if '--host' in args:
        try:
            host_index = args.index('--host')
            host = args[host_index + 1]
        except (IndexError, ValueError):
            print("❌ Invalid host specification")
            return
    
    # Development mode
    dev_mode = '--dev' in args or '-d' in args
    
    # Run startup checks
    print("🔍 Running startup checks...\n")
    check_python_version()
    
    if not check_dependencies():
        print("\n❌ Cannot start application due to missing dependencies")
        print("Install them using: pip install -r requirements.txt")
        return
    
    check_database_connection()
    create_directories()
    
    print("\n✅ All checks passed!")
    
    # Start the application
    print(f"\n🚀 Starting Laptop Price Prediction System...")
    print(f"📱 Access the app at: http://{host}:{port}")
    print("🛑 Press Ctrl+C to stop the application\n")
    
    try:
        cmd = [
            sys.executable, "-m", "streamlit", "run", "main.py",
            "--server.port", port,
            "--server.address", host,
            "--browser.gatherUsageStats", "false"
        ]
        
        if not dev_mode:
            cmd.extend(["--server.headless", "true"])
        
        subprocess.run(cmd)
        
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except FileNotFoundError:
        print("❌ Streamlit not found. Please install it using: pip install streamlit")
    except Exception as e:
        print(f"❌ Error starting application: {str(e)}")
        print("💡 Try running 'python run.py --check' to diagnose issues")

if __name__ == "__main__":
    main()
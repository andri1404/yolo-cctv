"""
Setup wizard untuk CCTV YOLO Detection System
Membantu instalasi dependencies dan konfigurasi awal
"""

import subprocess
import sys
import os

def print_header(text):
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60 + "\n")

def check_python():
    print_header("Checking Python Installation")
    version = sys.version_info
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")

    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ ERROR: Python 3.8 atau lebih tinggi diperlukan!")
        print("   Download dari: https://www.python.org/downloads/")
        return False

    print("✅ Python version OK")
    return True

def install_dependencies():
    print_header("Installing Dependencies")
    print("Ini akan memakan waktu beberapa menit...")
    print("Downloading packages...\n")

    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        print("✅ Pip upgraded\n")

        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("\n✅ All dependencies installed!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ ERROR installing dependencies: {e}")
        return False

def download_yolo_model():
    print_header("Downloading YOLO Model")
    print("Downloading YOLOv8 nano model...")

    try:
        from ultralytics import YOLO
        model = YOLO('yolov8n.pt')
        print("✅ YOLO model downloaded successfully!")
        return True
    except Exception as e:
        print(f"❌ ERROR downloading model: {e}")
        return False

def create_directories():
    print_header("Creating Directories")

    dirs = ['static', 'templates']
    for dir_name in dirs:
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
            print(f"✅ Created directory: {dir_name}")
        else:
            print(f"✓  Directory exists: {dir_name}")

    return True

def test_imports():
    print_header("Testing Imports")

    required_modules = [
        ('flask', 'Flask'),
        ('cv2', 'OpenCV'),
        ('numpy', 'NumPy'),
        ('ultralytics', 'Ultralytics'),
        ('requests', 'Requests'),
        ('bs4', 'BeautifulSoup4')
    ]

    all_ok = True
    for module, name in required_modules:
        try:
            __import__(module)
            print(f"✅ {name}")
        except ImportError:
            print(f"❌ {name} - FAILED")
            all_ok = False

    return all_ok

def run_setup():
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║       🎥 CCTV YOLO Detection System Setup Wizard         ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """)

    steps = [
        ("Checking Python", check_python),
        ("Creating Directories", create_directories),
        ("Installing Dependencies", install_dependencies),
        ("Downloading YOLO Model", download_yolo_model),
        ("Testing Imports", test_imports)
    ]

    for i, (step_name, step_func) in enumerate(steps, 1):
        print(f"\n[Step {i}/{len(steps)}] {step_name}...")
        if not step_func():
            print(f"\n❌ Setup failed at step: {step_name}")
            print("Please fix the errors and run setup again.")
            return False

    print_header("Setup Complete!")
    print("✅ All steps completed successfully!\n")
    print("🚀 To start the application, run:")
    print("   python app.py")
    print("\n   atau double-click: run.bat (Windows) / run.sh (Linux/Mac)\n")
    print("📖 Baca README.md untuk dokumentasi lengkap")
    print("=" * 60)

    return True

if __name__ == "__main__":
    success = run_setup()
    sys.exit(0 if success else 1)

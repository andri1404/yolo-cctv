"""
Configuration file untuk CCTV YOLO Detection System
Edit file ini untuk mengubah settings aplikasi
"""
import os

# Flask Configuration
FLASK_HOST = '0.0.0.0'  # 0.0.0.0 untuk akses dari network, 127.0.0.1 untuk localhost only
FLASK_PORT = int(os.environ.get('PORT', 5000))  # Support cloud deployment
FLASK_DEBUG = os.environ.get('FLASK_DEBUG', 'True') == 'True'  # Set False untuk production

# YOLO Model Configuration (UPGRADED to YOLOv11) - OPTIMIZED FOR REAL-TIME
YOLO_MODEL = 'yolo11n.pt'  # Options: yolo11n.pt (fastest), yolo11s.pt, yolo11m.pt, yolo11l.pt, yolo11x.pt (most accurate)
CONFIDENCE_THRESHOLD = 0.45  # Balanced for accuracy and speed (0.0 - 1.0)
IOU_THRESHOLD = 0.45  # IoU threshold untuk NMS
MAX_DETECTIONS = 300  # Maximum detections per image

# Video Stream Configuration (OPTIMIZED)
STREAM_FPS = 30  # Target FPS untuk streaming
FRAME_SLEEP = 0.03  # Sleep time antar frame (1/30 = 0.033)
RETRY_ATTEMPTS = 5  # Jumlah retry saat stream gagal
RETRY_DELAY = 2  # Delay antar retry (seconds)

# Performance Optimization (GITHUB BEST PRACTICES)
SKIP_FRAMES = 1  # Process all frames for real-time (1=all frames, 2=every 2nd, 3=every 3rd)
INFERENCE_SIZE = 640  # YOLO optimal size (640x640) - DON'T resize larger!
ENABLE_TRACKING = False  # Disabled (lap module issue on Python 3.13)
TRACKING_PERSIST = 30  # Frames to persist tracked objects

# Advanced Optimization (From GitHub dvr-yolov8-detection)
USE_HALF_PRECISION = True  # FP16 for 2x speed boost (requires CUDA)
AGNOSTIC_NMS = False  # Class-agnostic NMS (faster but less accurate)
ENABLE_MULTITHREADING = True  # Separate threads for capture/detection
FRAME_BUFFER_SIZE = 2  # Buffer size for frame queue
PREPROCESSOR_THREADS = 2  # Threads for frame preprocessing

# Detection Configuration
SHOW_LABELS = True  # Tampilkan label objek
SHOW_CONFIDENCE = True  # Tampilkan confidence score
BOX_THICKNESS = 2  # Ketebalan bounding box
FONT_SIZE = 0.6  # Ukuran font label (increased for better visibility)

# Camera Configuration
MAX_CAMERAS = 10  # Maksimal jumlah camera yang bisa ditambahkan
DEFAULT_RESOLUTION = (640, 480)  # Default resolution jika tidak terdeteksi

# CCTV Website Configuration
CCTV_WEBSITE_URL = 'https://cctv.banjarkab.go.id/'
REQUEST_TIMEOUT = 15  # Timeout untuk HTTP request (seconds)

# Logging Configuration
LOG_LEVEL = 'INFO'  # Options: DEBUG, INFO, WARNING, ERROR, CRITICAL

# Performance Configuration
USE_GPU = True  # Gunakan GPU jika tersedia
THREAD_POOL_SIZE = 4  # Jumlah thread untuk processing

# Classes to Detect (COCO Dataset - 80 classes)
# Set None untuk detect semua, atau list class names untuk filter
# Optimized untuk traffic monitoring - hanya detect objek relevan
DETECT_CLASSES = ['person', 'bicycle', 'car', 'motorcycle', 'bus', 'truck']  # Traffic-focused detection

# Class names mapping (COCO dataset)
CLASS_NAMES = {
    0: 'person', 1: 'bicycle', 2: 'car', 3: 'motorcycle', 4: 'airplane',
    5: 'bus', 6: 'train', 7: 'truck', 8: 'boat', 9: 'traffic light',
    10: 'fire hydrant', 11: 'stop sign', 12: 'parking meter', 13: 'bench',
    14: 'bird', 15: 'cat', 16: 'dog', 17: 'horse', 18: 'sheep', 19: 'cow',
    20: 'elephant', 21: 'bear', 22: 'zebra', 23: 'giraffe', 24: 'backpack',
    25: 'umbrella', 26: 'handbag', 27: 'tie', 28: 'suitcase', 29: 'frisbee',
    30: 'skis', 31: 'snowboard', 32: 'sports ball', 33: 'kite', 34: 'baseball bat',
    35: 'baseball glove', 36: 'skateboard', 37: 'surfboard', 38: 'tennis racket',
    39: 'bottle', 40: 'wine glass', 41: 'cup', 42: 'fork', 43: 'knife',
    44: 'spoon', 45: 'bowl', 46: 'banana', 47: 'apple', 48: 'sandwich',
    49: 'orange', 50: 'broccoli', 51: 'carrot', 52: 'hot dog', 53: 'pizza',
    54: 'donut', 55: 'cake', 56: 'chair', 57: 'couch', 58: 'potted plant',
    59: 'bed', 60: 'dining table', 61: 'toilet', 62: 'tv', 63: 'laptop',
    64: 'mouse', 65: 'remote', 66: 'keyboard', 67: 'cell phone', 68: 'microwave',
    69: 'oven', 70: 'toaster', 71: 'sink', 72: 'refrigerator', 73: 'book',
    74: 'clock', 75: 'vase', 76: 'scissors', 77: 'teddy bear', 78: 'hair drier',
    79: 'toothbrush'
}

# Preset cameras - Top 5 CCTV Banjarkab (sudah siap pakai!)
# Uncomment untuk auto-load saat startup
PRESET_CAMERAS = [
    # Top 5 CCTV Kabupaten Banjar
    # Uncomment (hapus #) untuk mengaktifkan
    # {'name': 'SIMPANG 4 BATUAH 1', 'url': 'https://cctv.banjarkab.go.id/stream/cam1/index.m3u8'},
    # {'name': 'SIMPANG 4 BATUAH 2', 'url': 'https://cctv.banjarkab.go.id/stream/cam4/index.m3u8'},
    # {'name': 'A. YANI LAMPU MERAH', 'url': 'https://stream4.banjarkab.go.id/Qs2IVDHmLACN0xJmroZWMr3EHI41D3/hls/DKISP/SIMPANG4LAMPUMERAH/s.m3u8'},
    # {'name': 'A. YANI DARUSSALAM', 'url': 'https://cctv.banjarkab.go.id/stream/cam7/index.m3u8'},
    # {'name': 'SIMPANG 4 SEKUMPUL', 'url': 'https://stream3.banjarkab.go.id/4bPQ9KW7dmCXTqdkjcp3TzJcPFcyvx/hls/VKfQs67iU7/SIMP4AZSEKUMPUL/s.m3u8'},

    # Atau gunakan: python import_all_banjarkab.py untuk import semua 53 cameras
]

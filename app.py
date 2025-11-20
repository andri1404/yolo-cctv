from flask import Flask, render_template, Response, jsonify, request
import cv2
import numpy as np
from ultralytics import YOLO
import requests
from bs4 import BeautifulSoup
import threading
import time
import logging
import config
import json
import os
import subprocess
import sys

app = Flask(__name__)
logging.basicConfig(level=getattr(logging, config.LOG_LEVEL))

# Setup ffmpeg for OpenCV
try:
    import imageio_ffmpeg
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
    os.environ['OPENCV_FFMPEG_CAPTURE_OPTIONS'] = 'rtsp_transport;udp'
    os.environ['OPENCV_FFMPEG_BINARY'] = ffmpeg_path
    logging.info(f"FFmpeg configured: {ffmpeg_path}")
except ImportError:
    logging.warning("imageio-ffmpeg not installed, HLS streaming may not work")

# Load YOLO model with optimizations (GitHub best practices)
logging.info(f"Loading YOLO model: {config.YOLO_MODEL}")
model = YOLO(config.YOLO_MODEL)

# Enable FP16 half precision if GPU available (2x speed boost)
if config.USE_HALF_PRECISION:
    try:
        import torch
        if torch.cuda.is_available():
            model.to('cuda')
            # FP16 will be applied during inference
            logging.info("GPU detected: FP16 half precision enabled")
        else:
            logging.info("No GPU detected: Running on CPU")
    except Exception as e:
        logging.warning(f"Could not enable GPU: {e}")

# Store active camera streams
cameras = {}
camera_lock = threading.Lock()

class CCTVStream:
    def __init__(self, url, name):
        self.url = url
        self.name = name
        self.cap = None
        self.is_running = False
        self.last_frame = None
        self.lock = threading.Lock()
        self.frame_count = 0
        self.detection_stats = {
            'person': 0,
            'car': 0,
            'motorcycle': 0,
            'bus': 0,
            'truck': 0,
            'bicycle': 0
        }
        self.total_detections = 0

    def start(self):
        if not self.is_running:
            self.is_running = True
            threading.Thread(target=self._capture_frames, daemon=True).start()

    def _get_streamlink_url(self, url):
        """Get best quality stream URL using streamlink"""
        try:
            # Use streamlink to get stream URL
            result = subprocess.run(
                [sys.executable, '-m', 'streamlink', '--stream-url', url, 'best'],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                stream_url = result.stdout.strip()
                if stream_url:
                    logging.info(f"Streamlink resolved: {url} -> {stream_url[:100]}...")
                    return stream_url
        except Exception as e:
            logging.warning(f"Streamlink failed for {url}: {str(e)}")
        return None

    def _capture_frames(self):
        """Capture frames from video stream with HLS support"""
        retry_count = 0
        max_retries = config.RETRY_ATTEMPTS

        while self.is_running and retry_count < max_retries:
            try:
                # For HLS streams (.m3u8), use streamlink to get direct stream
                if '.m3u8' in self.url:
                    stream_url = self._get_streamlink_url(self.url)
                    if stream_url:
                        self.cap = cv2.VideoCapture(stream_url, cv2.CAP_FFMPEG)
                    else:
                        # Fallback: try direct with opencv
                        self.cap = cv2.VideoCapture(self.url, cv2.CAP_FFMPEG)
                else:
                    self.cap = cv2.VideoCapture(self.url)

                if not self.cap.isOpened():
                    logging.error(f"Failed to open stream: {self.name}")
                    retry_count += 1
                    time.sleep(config.RETRY_DELAY)
                    continue

                logging.info(f"Stream opened successfully: {self.name}")
                retry_count = 0

                while self.is_running:
                    ret, frame = self.cap.read()
                    if not ret:
                        logging.warning(f"Failed to read frame from {self.name}")
                        break

                    with self.lock:
                        self.last_frame = frame

                    time.sleep(config.FRAME_SLEEP)

            except Exception as e:
                logging.error(f"Error in stream {self.name}: {str(e)}")
                retry_count += 1
                time.sleep(config.RETRY_DELAY)
            finally:
                if self.cap:
                    self.cap.release()

        self.is_running = False
        logging.info(f"Stream stopped: {self.name}")

    def get_frame(self):
        with self.lock:
            return self.last_frame.copy() if self.last_frame is not None else None

    def stop(self):
        self.is_running = False
        if self.cap:
            self.cap.release()

def detect_objects(frame, use_tracking=False):
    """
    Run YOLO detection on frame with GitHub optimization best practices
    References:
    - dvr-yolov8-detection: FP16, optimized preprocessing
    - Pysource 4x speedup: Proper resizing, batching
    """
    # Optimized preprocessing (GitHub best practice)
    height, width = frame.shape[:2]

    # Smart resizing: maintain aspect ratio, resize to optimal YOLO size
    if width > config.INFERENCE_SIZE or height > config.INFERENCE_SIZE:
        # Calculate scale to fit in inference size while maintaining aspect ratio
        scale = config.INFERENCE_SIZE / max(width, height)
        new_width = int(width * scale)
        new_height = int(height * scale)

        # Use INTER_LINEAR for faster resize (GitHub recommendation)
        resized_frame = cv2.resize(frame, (new_width, new_height), interpolation=cv2.INTER_LINEAR)
    else:
        resized_frame = frame

    # Run YOLO with optimized settings (GitHub dvr-yolov8-detection)
    try:
        # Check if GPU available for half precision
        use_half = config.USE_HALF_PRECISION and hasattr(model, 'device') and 'cuda' in str(model.device)

        results = model(
            resized_frame,
            conf=config.CONFIDENCE_THRESHOLD,
            iou=config.IOU_THRESHOLD,
            max_det=config.MAX_DETECTIONS,
            agnostic_nms=config.AGNOSTIC_NMS,
            half=use_half,  # FP16 precision for 2x speed
            verbose=False,
            classes=[0, 1, 2, 3, 5, 7] if config.DETECT_CLASSES else None  # Traffic objects only
        )
    except Exception as e:
        logging.warning(f"Detection error: {e}, falling back to defaults")
        results = model(
            resized_frame,
            conf=config.CONFIDENCE_THRESHOLD,
            iou=config.IOU_THRESHOLD,
            verbose=False
        )

    # Get annotated frame with optimized rendering
    annotated_frame = results[0].plot(
        line_width=config.BOX_THICKNESS,
        font_size=config.FONT_SIZE,
        pil=False  # Use OpenCV for faster rendering
    )

    # Resize back to original dimensions if needed (using faster interpolation)
    if annotated_frame.shape[:2] != frame.shape[:2]:
        annotated_frame = cv2.resize(annotated_frame, (width, height), interpolation=cv2.INTER_LINEAR)

    # Fast detection counting (optimized)
    detection_counts = {}
    if results[0].boxes is not None and len(results[0].boxes) > 0:
        for box in results[0].boxes:
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            detection_counts[class_name] = detection_counts.get(class_name, 0) + 1

    return annotated_frame, results[0], detection_counts

def generate_frames(camera_id):
    """
    Generate frames with real-time YOLO detection
    Optimized based on GitHub best practices:
    - No frame skipping for true real-time
    - Optimized JPEG encoding
    - Better error handling
    """
    frame_counter = 0
    fps_counter = 0
    fps_start_time = time.time()
    current_fps = 0

    while True:
        if camera_id not in cameras:
            break

        stream = cameras[camera_id]
        frame = stream.get_frame()

        if frame is None:
            # Send a blank frame if no frame available
            blank = np.zeros((480, 640, 3), dtype=np.uint8)
            cv2.putText(blank, 'Connecting...', (180, 240),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            _, buffer = cv2.imencode('.jpg', blank, [cv2.IMWRITE_JPEG_QUALITY, 70])
        else:
            try:
                # Process every frame for real-time detection (GitHub recommendation)
                frame_counter += 1
                stream.frame_count += 1
                fps_counter += 1

                # Calculate FPS
                if fps_counter >= 30:
                    elapsed = time.time() - fps_start_time
                    current_fps = fps_counter / elapsed if elapsed > 0 else 0
                    fps_counter = 0
                    fps_start_time = time.time()

                # Apply YOLO detection (optimized in detect_objects function)
                detected_frame, results, detection_counts = detect_objects(frame, use_tracking=False)

                # Update detection statistics
                stream.total_detections = sum(detection_counts.values())
                for class_name, count in detection_counts.items():
                    if class_name in stream.detection_stats:
                        stream.detection_stats[class_name] = count

                # Add optimized info overlay (GitHub best practice: minimal text)
                if stream.total_detections > 0:
                    # Compact info bar
                    info_items = [f"{k[:3].upper()}:{v}" for k, v in detection_counts.items() if v > 0]
                    info_text = f"FPS:{current_fps:.1f} | Total:{stream.total_detections} | {' '.join(info_items[:4])}"

                    # Black semi-transparent background
                    overlay = detected_frame.copy()
                    cv2.rectangle(overlay, (5, 5), (min(len(info_text) * 8 + 10, detected_frame.shape[1]-5), 30),
                                (0, 0, 0), -1)
                    cv2.addWeighted(overlay, 0.6, detected_frame, 0.4, 0, detected_frame)

                    # Green text
                    cv2.putText(detected_frame, info_text, (10, 22),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1, cv2.LINE_AA)
                else:
                    # Just show FPS when no detections
                    cv2.putText(detected_frame, f"FPS: {current_fps:.1f}", (10, 25),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2, cv2.LINE_AA)

                # Optimized JPEG encoding (GitHub recommendation: quality 90 for better visuals)
                encode_param = [cv2.IMWRITE_JPEG_QUALITY, 90,
                               cv2.IMWRITE_JPEG_OPTIMIZE, 1]  # Optimize compression
                _, buffer = cv2.imencode('.jpg', detected_frame, encode_param)

            except Exception as e:
                logging.error(f"Frame processing error: {e}")
                # Send last good frame or blank
                blank = np.zeros((480, 640, 3), dtype=np.uint8)
                cv2.putText(blank, 'Processing Error', (150, 240),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                _, buffer = cv2.imencode('.jpg', blank, [cv2.IMWRITE_JPEG_QUALITY, 70])

        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

        # Minimal sleep for real-time (GitHub best practice)
        time.sleep(0.001)  # 1ms only, let browser/network control the rate

def parse_cctv_website(url):
    """Parse CCTV website to extract camera streams"""
    try:
        response = requests.get(url, timeout=config.REQUEST_TIMEOUT)
        soup = BeautifulSoup(response.content, 'html.parser')

        # Try to find iframe, video, or source tags
        cameras_found = []

        # Look for iframes
        iframes = soup.find_all('iframe')
        for i, iframe in enumerate(iframes):
            src = iframe.get('src', '')
            if src:
                cameras_found.append({
                    'name': f'Camera {i+1}',
                    'url': src
                })

        # Look for video sources
        videos = soup.find_all('video')
        for i, video in enumerate(videos):
            sources = video.find_all('source')
            for source in sources:
                src = source.get('src', '')
                if src:
                    cameras_found.append({
                        'name': f'Video {i+1}',
                        'url': src
                    })

        # Look for data attributes that might contain stream URLs
        elements_with_data = soup.find_all(attrs={'data-stream': True})
        for elem in elements_with_data:
            stream_url = elem.get('data-stream')
            if stream_url:
                cameras_found.append({
                    'name': elem.get('data-name', 'Camera'),
                    'url': stream_url
                })

        return cameras_found
    except Exception as e:
        logging.error(f"Error parsing CCTV website: {str(e)}")
        return []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_banjarkab_cameras')
def get_banjarkab_cameras():
    """Load cameras from banjarkab_cameras.json"""
    try:
        json_path = os.path.join(os.path.dirname(__file__), 'banjarkab_cameras.json')
        if os.path.exists(json_path):
            with open(json_path, 'r', encoding='utf-8') as f:
                cameras_data = json.load(f)
            return jsonify({
                'success': True,
                'cameras': cameras_data,
                'count': len(cameras_data)
            })
        else:
            return jsonify({
                'success': False,
                'error': 'File banjarkab_cameras.json tidak ditemukan'
            }), 404
    except Exception as e:
        logging.error(f"Error loading Banjarkab cameras: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/parse_cctv', methods=['POST'])
def parse_cctv():
    """Parse CCTV website and extract camera URLs"""
    data = request.json
    url = data.get('url', config.CCTV_WEBSITE_URL)

    cameras_found = parse_cctv_website(url)
    return jsonify({'cameras': cameras_found})

@app.route('/add_camera', methods=['POST'])
def add_camera():
    """Add a new camera stream"""
    data = request.json
    camera_url = data.get('url')
    camera_name = data.get('name', 'Camera')

    if not camera_url:
        return jsonify({'error': 'URL is required'}), 400

    with camera_lock:
        if len(cameras) >= config.MAX_CAMERAS:
            return jsonify({'error': f'Maximum {config.MAX_CAMERAS} cameras allowed'}), 400

        camera_id = str(len(cameras) + 1)
        stream = CCTVStream(camera_url, camera_name)
        cameras[camera_id] = stream
        stream.start()

    return jsonify({'id': camera_id, 'name': camera_name})

@app.route('/remove_camera/<camera_id>', methods=['DELETE'])
def remove_camera(camera_id):
    """Remove a camera stream"""
    with camera_lock:
        if camera_id in cameras:
            cameras[camera_id].stop()
            del cameras[camera_id]
            return jsonify({'success': True})
    return jsonify({'error': 'Camera not found'}), 404

@app.route('/list_cameras')
def list_cameras():
    """List all active cameras with detection stats"""
    with camera_lock:
        camera_list = [
            {
                'id': cid,
                'name': cam.name,
                'is_running': cam.is_running,
                'total_detections': cam.total_detections,
                'detection_stats': cam.detection_stats,
                'frame_count': cam.frame_count
            }
            for cid, cam in cameras.items()
        ]
    return jsonify({'cameras': camera_list})

@app.route('/video_feed/<camera_id>')
def video_feed(camera_id):
    """Video streaming route"""
    return Response(generate_frames(camera_id),
                   mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    # Load preset cameras from config
    logging.info(f"Starting CCTV YOLO Detection System")
    logging.info(f"Model: {config.YOLO_MODEL}")
    logging.info(f"Server: http://{config.FLASK_HOST}:{config.FLASK_PORT}")

    if config.PRESET_CAMERAS:
        logging.info(f"Loading {len(config.PRESET_CAMERAS)} preset cameras...")
        for i, cam in enumerate(config.PRESET_CAMERAS):
            stream = CCTVStream(cam['url'], cam['name'])
            cameras[str(i+1)] = stream
            stream.start()
            logging.info(f"  - {cam['name']}: {cam['url']}")

    logging.info("Application ready!")
    app.run(
        debug=config.FLASK_DEBUG,
        host=config.FLASK_HOST,
        port=config.FLASK_PORT,
        threaded=True
    )

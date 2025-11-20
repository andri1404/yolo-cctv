"""
Script untuk test camera/webcam sebelum digunakan di aplikasi utama
"""

import cv2
import sys

def test_camera(source):
    """
    Test apakah camera source bisa diakses
    source bisa berupa:
    - 0, 1, 2 untuk webcam lokal
    - URL RTSP: rtsp://username:password@ip:port/stream
    - URL HTTP: http://ip:port/video
    """
    print(f"🧪 Testing camera source: {source}")
    print("=" * 60)

    # Convert to int if it's a number
    try:
        source = int(source)
        print(f"Testing webcam index: {source}")
    except ValueError:
        print(f"Testing stream URL: {source}")

    print("\nMencoba membuka stream...")
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("❌ ERROR: Tidak bisa membuka camera/stream!")
        print("\n💡 Troubleshooting:")
        print("  - Pastikan URL benar")
        print("  - Cek username/password jika menggunakan RTSP")
        print("  - Pastikan webcam tidak digunakan aplikasi lain")
        print("  - Coba ganti protocol (RTSP ke HTTP atau sebaliknya)")
        return False

    print("✅ Stream berhasil dibuka!")

    # Get stream properties
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(cap.get(cv2.CAP_PROP_FPS))

    print(f"\n📊 Stream Properties:")
    print(f"  Resolution: {width}x{height}")
    print(f"  FPS: {fps}")

    print("\n📹 Mencoba membaca frame...")
    frame_count = 0
    success_count = 0

    for i in range(10):
        ret, frame = cap.read()
        frame_count += 1

        if ret:
            success_count += 1
            if i == 0:
                print(f"✅ Frame pertama berhasil dibaca! Size: {frame.shape}")
        else:
            print(f"❌ Frame {i+1} gagal dibaca")

    success_rate = (success_count / frame_count) * 100
    print(f"\n📈 Success Rate: {success_count}/{frame_count} frames ({success_rate:.1f}%)")

    if success_rate >= 80:
        print("✅ Camera/Stream OK - Siap digunakan!")
    elif success_rate >= 50:
        print("⚠️  Camera/Stream tidak stabil - Mungkin ada lag")
    else:
        print("❌ Camera/Stream bermasalah - Tidak direkomendasikan")

    cap.release()

    print("\n" + "=" * 60)
    print("Test selesai!")

    return success_rate >= 50

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_camera.py <source>")
        print("\nContoh:")
        print("  python test_camera.py 0                           # Test webcam")
        print("  python test_camera.py rtsp://admin:pass@192.168.1.100:554/stream")
        print("  python test_camera.py http://192.168.1.100:8080/video")
        sys.exit(1)

    source = sys.argv[1]
    test_camera(source)

"""
Script untuk start Ngrok tunnel - Akses aplikasi dari mana saja via internet
"""
from pyngrok import ngrok
import time
import sys

# Set UTF-8 encoding untuk console Windows
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# Port aplikasi Flask
PORT = 5000

print("=" * 70)
print(" STARTING NGROK TUNNEL")
print("=" * 70)
print(f"Port: {PORT}")
print()

try:
    # Start ngrok tunnel
    print("Creating tunnel...")
    public_url = ngrok.connect(PORT, bind_tls=True)

    print("=" * 70)
    print(" NGROK TUNNEL ACTIVE!")
    print("=" * 70)
    print()
    print(f">> Public URL: {public_url}")
    print()
    print("Akses dari mana saja:")
    print(f"   {public_url}")
    print()
    print("=" * 70)
    print()
    print("PENTING:")
    print("  - URL di atas bisa diakses dari INTERNET")
    print("  - Share URL ini ke device/orang yang ingin akses")
    print("  - Tunnel akan aktif selama script ini running")
    print("  - Tekan CTRL+C untuk stop tunnel")
    print()
    print("=" * 70)
    print()
    print("Ngrok dashboard: http://127.0.0.1:4040")
    print("   (Lihat traffic, requests, dll)")
    print()
    print("=" * 70)
    print()
    print("Press CTRL+C to stop...")
    print()

    # Keep tunnel alive
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("\n\n🛑 Stopping ngrok tunnel...")
    ngrok.disconnect(public_url)
    ngrok.kill()
    print("✅ Tunnel stopped")

except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\n💡 Troubleshooting:")
    print("  1. Pastikan aplikasi Flask sudah running di port 5000")
    print("  2. Cek firewall settings")
    print("  3. Pastikan pyngrok terinstall: py -m pip install pyngrok")

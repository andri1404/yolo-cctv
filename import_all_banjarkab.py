"""
Import SEMUA 53 CCTV Banjarkab ke aplikasi
Pastikan aplikasi sudah running: python app.py
"""

import json
import requests
import time

def import_all_cameras():
    print("=" * 70)
    print("🎥 IMPORT ALL BANJARKAB CAMERAS")
    print("=" * 70)
    print()

    # Load data dari JSON
    try:
        with open('banjarkab_cameras.json', 'r', encoding='utf-8') as f:
            cameras = json.load(f)
    except FileNotFoundError:
        print("❌ File banjarkab_cameras.json tidak ditemukan!")
        print("\n💡 Download dulu dengan:")
        print("   curl https://cctv.banjarkab.go.id/api/cctv_data.php > banjarkab_cameras.json")
        return

    print(f"📋 Loaded {len(cameras)} cameras from JSON\n")

    # Check if app is running
    app_url = "http://localhost:5000"
    try:
        response = requests.get(f"{app_url}/list_cameras", timeout=5)
        print(f"✅ Aplikasi running di {app_url}\n")
    except requests.exceptions.RequestException:
        print(f"❌ ERROR: Aplikasi tidak running!")
        print("\n💡 Jalankan dulu di terminal lain:")
        print("   python app.py")
        print("\nLalu jalankan script ini lagi.")
        return

    # Import each camera
    success = 0
    failed = 0
    skipped = 0

    for i, cam in enumerate(cameras, 1):
        name = cam.get('name', f'Camera {i}')
        url = cam.get('stream_url', '')

        if not url:
            print(f"⚠️  [{i}/{len(cameras)}] Skipping {name} - No URL")
            skipped += 1
            continue

        print(f"[{i}/{len(cameras)}] Adding: {name}")

        try:
            response = requests.post(
                f"{app_url}/add_camera",
                json={'name': name, 'url': url},
                timeout=10
            )

            if response.status_code == 200:
                print(f"  ✅ Success!")
                success += 1
            else:
                error = response.json().get('error', 'Unknown error')
                print(f"  ❌ Failed: {error}")
                failed += 1

        except requests.exceptions.RequestException as e:
            print(f"  ❌ Error: {str(e)}")
            failed += 1

        # Small delay to avoid overwhelming the server
        time.sleep(0.2)

    # Summary
    print("\n" + "=" * 70)
    print("📊 IMPORT SUMMARY")
    print("=" * 70)
    print(f"✅ Success: {success}")
    print(f"❌ Failed: {failed}")
    print(f"⚠️  Skipped: {skipped}")
    print(f"📋 Total: {len(cameras)}")
    print()

    if success > 0:
        print(f"🎉 {success} cameras berhasil ditambahkan!")
        print(f"🌐 Buka browser: {app_url}")
        print("\n⚠️  Note: Tidak semua camera mungkin live/online")
        print("   Cek status di aplikasi untuk melihat mana yang aktif")
    else:
        print("⚠️  Tidak ada camera yang berhasil ditambahkan")

    print("\n" + "=" * 70)

if __name__ == "__main__":
    import_all_cameras()

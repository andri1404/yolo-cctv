"""
Auto-import cameras dari Banjarkab ke aplikasi
Jalankan setelah mendapatkan URLs dari parsing
"""

import json
import requests

def import_cameras_to_app(json_file='banjarkab_cameras.json', app_url='http://localhost:5000'):
    """
    Import cameras dari JSON file ke aplikasi yang sedang running
    """
    print("=" * 70)
    print("📥 AUTO-IMPORT CAMERAS TO APP")
    print("=" * 70)
    print()

    # Load cameras from JSON
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            cameras = json.load(f)

        print(f"📋 Loaded {len(cameras)} cameras from {json_file}")
        print()

    except FileNotFoundError:
        print(f"❌ ERROR: File {json_file} tidak ditemukan!")
        print("\n💡 Jalankan dulu: python parse_banjarkab_cctv.py")
        return

    except json.JSONDecodeError:
        print(f"❌ ERROR: File {json_file} bukan format JSON yang valid!")
        return

    # Check if app is running
    try:
        response = requests.get(f"{app_url}/list_cameras", timeout=5)
        print(f"✅ Aplikasi running di {app_url}")
        print()
    except requests.exceptions.RequestException:
        print(f"❌ ERROR: Aplikasi tidak running di {app_url}")
        print("\n💡 Jalankan dulu: python app.py")
        return

    # Import each camera
    success = 0
    failed = 0

    for i, camera in enumerate(cameras, 1):
        name = camera.get('name', f'Camera {i}')
        url = camera.get('url', '')

        if not url:
            print(f"⚠️  Skipping {name} - No URL")
            failed += 1
            continue

        print(f"[{i}/{len(cameras)}] Adding: {name}")
        print(f"  URL: {url}")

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

        print()

    # Summary
    print("=" * 70)
    print("📊 IMPORT SUMMARY")
    print("=" * 70)
    print(f"✅ Success: {success}")
    print(f"❌ Failed: {failed}")
    print(f"📋 Total: {len(cameras)}")
    print()

    if success > 0:
        print(f"🎉 {success} cameras berhasil ditambahkan!")
        print(f"🌐 Buka browser: {app_url}")
    else:
        print("⚠️  Tidak ada camera yang berhasil ditambahkan")

if __name__ == "__main__":
    import sys

    # Parse arguments
    json_file = sys.argv[1] if len(sys.argv) > 1 else 'banjarkab_cameras.json'
    app_url = sys.argv[2] if len(sys.argv) > 2 else 'http://localhost:5000'

    print("Usage: python auto_import_banjarkab.py [json_file] [app_url]")
    print(f"Using: {json_file} → {app_url}")
    print()

    import_cameras_to_app(json_file, app_url)

"""
Parser khusus untuk CCTV Banjarkab
Mengekstrak stream URLs dari https://cctv.banjarkab.go.id/
"""

import requests
import json
import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def parse_banjarkab_cctv():
    """
    Parse website CCTV Banjarkab untuk mendapatkan stream URLs
    """
    base_url = "https://cctv.banjarkab.go.id/"

    print("=" * 70)
    print("🎥 PARSER CCTV BANJARKAB")
    print("=" * 70)
    print(f"Target: {base_url}")
    print()

    cameras = []

    try:
        # Setup session dengan headers yang proper
        session = requests.Session()
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
            'Accept-Language': 'id,en-US;q=0.7,en;q=0.3',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
        }

        print("📡 Fetching main page...")
        response = session.get(base_url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')

        # Metode 1: Cari script tags untuk API endpoints atau data
        print("\n🔍 Analyzing JavaScript files...")
        scripts = soup.find_all('script')

        api_endpoints = []
        for script in scripts:
            script_content = script.string if script.string else ''
            src = script.get('src', '')

            # Cari API endpoints dalam JavaScript
            api_patterns = [
                r'["\'](/api/[^"\']+)["\']',
                r'["\']([^"\']+/cameras[^"\']*)["\']',
                r'["\']([^"\']+\.json)["\']',
                r'fetch\(["\']([^"\']+)["\']',
                r'axios\.get\(["\']([^"\']+)["\']',
            ]

            for pattern in api_patterns:
                matches = re.findall(pattern, script_content)
                for match in matches:
                    full_url = urljoin(base_url, match)
                    if full_url not in api_endpoints:
                        api_endpoints.append(full_url)
                        print(f"  ✓ Found API endpoint: {full_url}")

            # Download external scripts dan analisa
            if src and not src.startswith('http'):
                src = urljoin(base_url, src)

            if src and src.startswith('http'):
                try:
                    print(f"  📥 Downloading: {src}")
                    script_response = session.get(src, headers=headers, timeout=10)
                    external_script = script_response.text

                    # Cari patterns di external script
                    for pattern in api_patterns:
                        matches = re.findall(pattern, external_script)
                        for match in matches:
                            full_url = urljoin(base_url, match)
                            if full_url not in api_endpoints:
                                api_endpoints.append(full_url)
                                print(f"    ✓ Found in external script: {full_url}")

                    # Cari stream URLs langsung di script
                    stream_patterns = [
                        r'rtsp://[^\s\'"]+',
                        r'https?://[^\s\'"]+\.m3u8',
                        r'https?://[^\s\'"]+stream[^\s\'"]*',
                    ]

                    for pattern in stream_patterns:
                        matches = re.findall(pattern, external_script)
                        for match in matches:
                            print(f"    🎥 Found stream URL: {match}")
                            cameras.append({
                                'name': f'Camera {len(cameras) + 1}',
                                'url': match,
                                'source': 'external_script'
                            })

                except Exception as e:
                    print(f"    ⚠️  Error downloading script: {str(e)}")

        # Metode 2: Try common API endpoints
        print("\n🔍 Trying common API endpoints...")
        common_endpoints = [
            '/api/cameras',
            '/api/cctv',
            '/api/streams',
            '/cameras.json',
            '/cctv.json',
            '/data/cameras.json',
            '/assets/data/cameras.json',
        ]

        for endpoint in common_endpoints:
            try:
                api_url = urljoin(base_url, endpoint)
                print(f"  Trying: {api_url}")
                api_response = session.get(api_url, headers=headers, timeout=10)

                if api_response.status_code == 200:
                    print(f"  ✅ Success! {api_url}")
                    try:
                        data = api_response.json()
                        print(f"  📊 Data type: {type(data)}")

                        # Process JSON data
                        if isinstance(data, list):
                            for item in data:
                                if isinstance(item, dict):
                                    camera_data = extract_camera_from_dict(item)
                                    if camera_data:
                                        cameras.append(camera_data)
                        elif isinstance(data, dict):
                            # Check if it's wrapped
                            for key in ['cameras', 'data', 'items', 'cctv']:
                                if key in data and isinstance(data[key], list):
                                    for item in data[key]:
                                        camera_data = extract_camera_from_dict(item)
                                        if camera_data:
                                            cameras.append(camera_data)
                                    break
                            else:
                                # Single camera object
                                camera_data = extract_camera_from_dict(data)
                                if camera_data:
                                    cameras.append(camera_data)
                    except json.JSONDecodeError:
                        print(f"  ⚠️  Not JSON format")

            except requests.exceptions.RequestException:
                pass

        # Metode 3: Cari iframes atau video tags
        print("\n🔍 Looking for iframes and video tags...")

        iframes = soup.find_all('iframe')
        for i, iframe in enumerate(iframes):
            src = iframe.get('src', '')
            if src:
                full_url = urljoin(base_url, src)
                print(f"  ✓ Iframe: {full_url}")
                cameras.append({
                    'name': iframe.get('title', f'Camera Iframe {i+1}'),
                    'url': full_url,
                    'source': 'iframe'
                })

        videos = soup.find_all('video')
        for i, video in enumerate(videos):
            sources = video.find_all('source')
            for source in sources:
                src = source.get('src', '')
                if src:
                    full_url = urljoin(base_url, src)
                    print(f"  ✓ Video: {full_url}")
                    cameras.append({
                        'name': f'Camera Video {i+1}',
                        'url': full_url,
                        'source': 'video'
                    })

        # Metode 4: Cari data attributes
        print("\n🔍 Looking for data attributes...")
        data_attrs = ['data-stream', 'data-src', 'data-video', 'data-url', 'data-camera']

        for attr in data_attrs:
            elements = soup.find_all(attrs={attr: True})
            for elem in elements:
                url = elem.get(attr)
                if url:
                    full_url = urljoin(base_url, url)
                    print(f"  ✓ {attr}: {full_url}")
                    cameras.append({
                        'name': elem.get('data-name', elem.get('title', 'Camera')),
                        'url': full_url,
                        'source': attr
                    })

        # Results
        print("\n" + "=" * 70)
        print(f"📊 HASIL: {len(cameras)} camera ditemukan")
        print("=" * 70)

        if cameras:
            print("\n📋 Daftar Camera:\n")
            for i, cam in enumerate(cameras, 1):
                print(f"{i}. {cam['name']}")
                print(f"   URL: {cam['url']}")
                print(f"   Source: {cam.get('source', 'unknown')}")
                print()

            # Save to JSON
            output_file = 'banjarkab_cameras.json'
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(cameras, f, indent=2, ensure_ascii=False)

            print(f"💾 Data disimpan ke: {output_file}")

        else:
            print("\n⚠️  TIDAK ADA CAMERA YANG DITEMUKAN")
            print("\n💡 Kemungkinan penyebab:")
            print("  1. Website menggunakan dynamic loading dengan JavaScript")
            print("  2. Memerlukan authentication/login")
            print("  3. Stream URLs di-obfuscate atau encrypted")
            print("  4. Menggunakan WebSocket atau protocol khusus")
            print("\n📝 Solusi:")
            print("  1. Gunakan Browser DevTools (F12) > Network > Media")
            print("  2. Refresh halaman dan cari request .m3u8 atau .mp4")
            print("  3. Atau gunakan Selenium untuk render JavaScript")
            print("\n🔧 Contoh manual dengan DevTools:")
            print("  1. Buka https://cctv.banjarkab.go.id/")
            print("  2. Tekan F12")
            print("  3. Tab Network → Filter: Media")
            print("  4. Klik pada camera untuk play")
            print("  5. Lihat request yang muncul")
            print("  6. Copy URL dan paste ke aplikasi")

        return cameras

    except requests.exceptions.RequestException as e:
        print(f"\n❌ ERROR: {str(e)}")
        return []

def extract_camera_from_dict(data):
    """Extract camera info from dictionary"""
    url = None
    name = None

    # Common field names for URL
    url_fields = ['url', 'stream', 'src', 'source', 'video', 'rtsp', 'hls', 'link']
    for field in url_fields:
        if field in data:
            url = data[field]
            break

    # Common field names for name
    name_fields = ['name', 'title', 'label', 'camera_name', 'location']
    for field in name_fields:
        if field in data:
            name = data[field]
            break

    if url:
        return {
            'name': name or 'Camera',
            'url': url,
            'source': 'api'
        }

    return None

if __name__ == "__main__":
    cameras = parse_banjarkab_cctv()

    if cameras:
        print("\n" + "=" * 70)
        print("✅ SUCCESS! Camera URLs ditemukan")
        print("=" * 70)
        print("\n📝 Next Steps:")
        print("  1. Buka file: banjarkab_cameras.json")
        print("  2. Copy URL camera ke aplikasi")
        print("  3. Atau import langsung ke app.py")
    else:
        print("\n" + "=" * 70)
        print("⚠️  Manual extraction diperlukan")
        print("=" * 70)

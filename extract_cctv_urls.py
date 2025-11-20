"""
Script untuk mengekstrak URL CCTV dari website
Gunakan script ini untuk debugging dan melihat stream URLs yang tersedia
"""

import requests
from bs4 import BeautifulSoup
import json
import re

def extract_cctv_urls(url):
    """
    Ekstrak URL CCTV dari berbagai sumber
    """
    print(f"🔍 Menganalisis website: {url}")
    print("=" * 60)

    try:
        # Request dengan headers yang mirip browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        cameras = []

        print("\n📹 Mencari iframe sources...")
        iframes = soup.find_all('iframe')
        for i, iframe in enumerate(iframes):
            src = iframe.get('src', '')
            if src:
                print(f"  ✓ Iframe {i+1}: {src}")
                cameras.append({
                    'type': 'iframe',
                    'name': f'Camera Iframe {i+1}',
                    'url': src
                })

        print("\n🎬 Mencari video sources...")
        videos = soup.find_all('video')
        for i, video in enumerate(videos):
            sources = video.find_all('source')
            for j, source in enumerate(sources):
                src = source.get('src', '')
                if src:
                    print(f"  ✓ Video {i+1}.{j+1}: {src}")
                    cameras.append({
                        'type': 'video',
                        'name': f'Camera Video {i+1}',
                        'url': src
                    })

        print("\n🔗 Mencari link dengan pattern stream...")
        # Cari semua link yang mengandung kata-kata terkait stream
        stream_patterns = [r'stream', r'rtsp', r'rtmp', r'hls', r'm3u8', r'mjpeg', r'mjpg', r'camera', r'cam']
        all_links = soup.find_all('a', href=True)

        for link in all_links:
            href = link.get('href', '')
            for pattern in stream_patterns:
                if re.search(pattern, href, re.IGNORECASE):
                    print(f"  ✓ Link: {href}")
                    cameras.append({
                        'type': 'link',
                        'name': link.get_text(strip=True) or 'Camera Link',
                        'url': href
                    })
                    break

        print("\n📝 Mencari data attributes...")
        # Cari elemen dengan data attributes
        for attr in ['data-stream', 'data-src', 'data-video', 'data-camera']:
            elements = soup.find_all(attrs={attr: True})
            for elem in elements:
                data_url = elem.get(attr)
                if data_url:
                    print(f"  ✓ {attr}: {data_url}")
                    cameras.append({
                        'type': 'data-attribute',
                        'name': elem.get('data-name', elem.get('title', f'Camera {attr}')),
                        'url': data_url
                    })

        print("\n🔬 Analyzing JavaScript...")
        scripts = soup.find_all('script')
        for script in scripts:
            script_content = script.string if script.string else ''

            # Cari URL patterns dalam JavaScript
            url_patterns = [
                r'rtsp://[^\s\'"]+',
                r'rtmp://[^\s\'"]+',
                r'https?://[^\s\'"]+\.m3u8',
                r'https?://[^\s\'"]+stream[^\s\'"]*',
            ]

            for pattern in url_patterns:
                matches = re.findall(pattern, script_content)
                for match in matches:
                    print(f"  ✓ Found in JS: {match}")
                    cameras.append({
                        'type': 'javascript',
                        'name': 'Camera from JS',
                        'url': match
                    })

        print("\n" + "=" * 60)
        print(f"📊 Total ditemukan: {len(cameras)} stream URLs")
        print("=" * 60)

        if cameras:
            print("\n📋 Daftar lengkap cameras:\n")
            for i, cam in enumerate(cameras, 1):
                print(f"{i}. [{cam['type'].upper()}] {cam['name']}")
                print(f"   URL: {cam['url']}\n")

            # Simpan ke file JSON
            with open('cameras_found.json', 'w', encoding='utf-8') as f:
                json.dump(cameras, f, indent=2, ensure_ascii=False)
            print("💾 Hasil disimpan ke: cameras_found.json")
        else:
            print("\n⚠️  Tidak ditemukan stream URLs")
            print("\n💡 Saran:")
            print("1. Website mungkin menggunakan JavaScript untuk load konten")
            print("2. Gunakan Browser DevTools (F12) > Network tab")
            print("3. Reload halaman dan cari request .m3u8, .mp4, atau rtsp")
            print("4. Atau gunakan Selenium untuk scraping dynamic content")

        return cameras

    except requests.RequestException as e:
        print(f"❌ Error mengakses website: {str(e)}")
        return []
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return []

def test_stream_url(url):
    """
    Test apakah stream URL bisa diakses
    """
    import cv2

    print(f"\n🧪 Testing stream: {url}")
    try:
        cap = cv2.VideoCapture(url)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print("✅ Stream berhasil diakses!")
                print(f"   Resolution: {frame.shape[1]}x{frame.shape[0]}")
                cap.release()
                return True
            else:
                print("❌ Tidak bisa membaca frame")
                cap.release()
                return False
        else:
            print("❌ Tidak bisa membuka stream")
            return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    # URL website CCTV
    cctv_website = "https://cctv.banjarkab.go.id/"

    print("🎥 CCTV URL Extractor")
    print("=" * 60)
    print()

    # Ekstrak URLs
    cameras = extract_cctv_urls(cctv_website)

    # Test streams (opsional - comment jika tidak ingin test)
    # if cameras:
    #     print("\n🧪 Testing streams...")
    #     for cam in cameras[:3]:  # Test 3 camera pertama saja
    #         test_stream_url(cam['url'])

    print("\n✅ Selesai!")

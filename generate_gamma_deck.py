"""
Gamma Presentation Generator for Antigravity
Imports the complete Smart Traffic Sign Detection presentation outline into Gamma.app
"""
import os
import sys
import json
import urllib.request
import webbrowser

GAMMA_OUTLINE_FILE = "Gamma_Presentation_Outline.md"

def generate_via_gamma_api(api_key):
    print("Connecting to Gamma API (https://api.gamma.app)...")
    with open(GAMMA_OUTLINE_FILE, "r", encoding="utf-8") as f:
        content = f.read()
    
    url = "https://api.gamma.app/v1.0/generations"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "text": content,
        "format": "presentation",
        "theme": "dark_modern",
        "cards": 10
    }
    
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            deck_url = data.get("url") or data.get("link")
            print(f"\n[✓] Gamma Presentation successfully created: {deck_url}")
            return deck_url
    except Exception as e:
        print(f"Gamma API notice: {e}")
        return None

def main():
    print("=" * 60)
    print(" GAMMA.APP PRESENTATION INTEGRATION FOR ANTIGRAVITY ")
    print("=" * 60)
    
    api_key = os.environ.get("GAMMA_API_KEY")
    if api_key:
        print("Found GAMMA_API_KEY in environment. Triggering automatic generation...")
        url = generate_via_gamma_api(api_key)
        if url:
            webbrowser.open(url)
            return

    print("\n[Method 1: Direct 1-Click Import into Gamma (Recommended - 30 seconds)]")
    print(f"1. A structured outline has been generated at: {GAMMA_OUTLINE_FILE}")
    print("2. Open https://gamma.app in your browser.")
    print("3. Click 'New with AI' -> 'Paste in text' (or 'Import').")
    print("4. Paste the contents of Gamma_Presentation_Outline.md.")
    print("5. Pick any modern theme (e.g. 'Midnight', 'Neon', 'Obsidian', or 'Prism').")
    print("6. Click 'Generate' — Gamma will build a sleek, animated AI presentation with visual cards, metrics badges, and diagrams!\n")
    
    print("[Method 2: Redesign Existing PPTX]")
    print("1. In https://gamma.app, click 'Import'.")
    print("2. Upload 'Presentation_Slides.pptx' directly.")
    print("3. Select 'Redesign with AI' -> Gamma will convert every slide into high-end modern visual layouts.\n")

if __name__ == "__main__":
    main()


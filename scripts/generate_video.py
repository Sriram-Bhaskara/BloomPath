import os
import sys
import time
import argparse
import requests
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))

RUNWAY_API_KEY = os.getenv("RUNWAYML_API_SECRET")
API_BASE = "https://api.dev.runwayml.com/v1"

def get_headers():
    if not RUNWAY_API_KEY:
        print("[ERROR] RUNWAYML_API_SECRET not found in .env file.")
        sys.exit(1)
    return {
        "Authorization": f"Bearer {RUNWAY_API_KEY}",
        "X-Runway-Version": "2024-09-13",
        "Content-Type": "application/json"
    }

def check_account_balance():
    headers = get_headers()
    try:
        r = requests.get(f"{API_BASE}/organization", headers=headers, timeout=10)
        if r.status_code == 200:
            data = r.json()
            credits = data.get("creditBalance", 0)
            return credits
    except Exception as e:
        print(f"[WARN] Could not retrieve organization info: {e}")
    return None

def generate_video(prompt: str, image_url: str = None, duration: int = 5, ratio: str = "1280:720", output_filename: str = "lesson_animation.mp4"):
    headers = get_headers()
    credits = check_account_balance()
    print(f"[*] Runway Account Credit Balance: {credits}")

    if credits == 0:
        print("\n[WARNING] Your Runway credit balance is 0. Generation requires credits in your developer account.")
        print("Please top up credits at https://dev.runwayml.com/ and re-run.\n")

    if image_url:
        endpoint = f"{API_BASE}/image_to_video"
        payload = {
            "model": "gen4_turbo",
            "promptImage": image_url,
            "promptText": prompt,
            "duration": duration,
            "ratio": ratio
        }
    else:
        endpoint = f"{API_BASE}/text_to_video"
        payload = {
            "model": "gen4.5",
            "promptText": prompt,
            "duration": duration,
            "ratio": ratio
        }

    print(f"[*] Submitting task to {endpoint} (model: {payload['model']})...")
    res = requests.post(endpoint, headers=headers, json=payload)

    if res.status_code != 200 and res.status_code != 201:
        print(f"[ERROR] API Request failed (Status {res.status_code}): {res.text}")
        sys.exit(1)

    task_id = res.json().get("id")
    print(f"[+] Task initiated! Task ID: {task_id}")
    print("[*] Waiting for video generation (polling every 5s)...")

    # Polling loop
    poll_endpoint = f"{API_BASE}/tasks/{task_id}"
    while True:
        status_res = requests.get(poll_endpoint, headers=headers)
        if status_res.status_code != 200:
            print(f"[WARN] Status check returned code {status_res.status_code}: {status_res.text}")
            time.sleep(5)
            continue

        task_data = status_res.json()
        status = task_data.get("status")
        print(f"    Current status: {status}...")

        if status == "SUCCEEDED":
            output_urls = task_data.get("output", [])
            if not output_urls:
                print("[ERROR] Generation succeeded but output list is empty.")
                sys.exit(1)

            video_url = output_urls[0]
            print(f"[+] Success! Video generated: {video_url}")

            # Save locally
            media_dir = os.path.join(BASE_DIR, "assets", "media")
            os.makedirs(media_dir, exist_ok=True)
            output_path = os.path.join(media_dir, output_filename)

            print(f"[*] Downloading video to {output_path}...")
            video_content = requests.get(video_url).content
            with open(output_path, "wb") as f:
                f.write(video_content)

            print(f"[DONE] Saved video as assets/media/{output_filename}")
            return output_path

        elif status in ["FAILED", "CANCELLED"]:
            print(f"[ERROR] Task ended with status: {status}")
            print(f"Details: {task_data.get('failure') or task_data}")
            sys.exit(1)

        time.sleep(5)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate educational animated video via Runway ML API")
    parser.add_argument("--prompt", type=str, required=True, help="Visual prompt description for the video")
    parser.add_argument("--image", type=str, default=None, help="Optional image URL for image-to-video")
    parser.add_argument("--duration", type=int, default=5, choices=[5, 10], help="Duration in seconds (5 or 10)")
    parser.add_argument("--ratio", type=str, default="1280:720", choices=["1280:720", "720:1280"], help="Aspect ratio")
    parser.add_argument("--output", type=str, default="lesson_animation.mp4", help="Output filename inside assets/media/")
    
    args = parser.parse_args()
    generate_video(
        prompt=args.prompt,
        image_url=args.image,
        duration=args.duration,
        ratio=args.ratio,
        output_filename=args.output
    )

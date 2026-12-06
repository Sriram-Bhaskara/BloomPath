# Lesson Video Generation (Runway ML)

These scripts generate short animated lesson clips via the Runway ML API, which can be dropped into `assets/media/` and either:
- Played inline in the lesson player (needs HTML change — not wired yet), or
- Used standalone in your project demo/report/video submission.

## Prerequisites

1. **Runway dev account** with credits — top up at https://dev.runwayml.com/
2. **API key** in `D:\BloomPath\.env`:
   ```
   RUNWAYML_API_SECRET=key_...
   ```
   (Already present in this folder.)
3. **Python packages**:
   ```powershell
   pip install requests python-dotenv
   ```

## Usage

### Generate all four demo clips at once
Double-click `scripts\generate_lessons.bat` — this runs four generations with pre-written educational prompts:
- `lesson_counting.mp4` — three apples being counted
- `lesson_add_subtract.mp4` — cookies plus one more
- `lesson_multiply.mp4` — plates of cookies, multiplication
- `lesson_linear_eq.mp4` — balance scale solving x + 2 = 5

### Generate one custom clip
```powershell
cd D:\BloomPath
python scripts\generate_video.py --prompt "YOUR DESCRIPTION HERE" --duration 5 --output "my_clip.mp4"
```

Flags:
- `--prompt "..."` — required, visual description
- `--duration 5|10` — seconds
- `--ratio 1280:720|720:1280` — aspect ratio
- `--image URL` — optional starting image for image-to-video
- `--output name.mp4` — saves inside `assets/media/`

## Prompt tips for lesson videos

Keep prompts specific and consistent so the generated clips feel like one series:
- Lead with style: `"A gentle 2D cartoon scene..."` or `"Soft pastel flat illustration..."`
- Name one clear subject and one simple action
- Add atmosphere words: `"warm, friendly, educational, slow"`
- End with lighting / palette: `"soft pastel colors, child-friendly"`

Avoid: text in the image (AI video struggles with text), fast motion, many characters, tiny details.

## Known limitations

- Runway costs credits per generation. A 5-second 720p clip is typically a few credits.
- Generated videos are AI — exact numbers/counts shown in the video are **not guaranteed**. Do not rely on the clip being mathematically correct; use the in-app lesson player for the actual teaching, and the video for mood/atmosphere.
- If your credit balance is 0 the script will warn and the API will reject the request.

## If you don't want to spend credits

The in-browser canvas-based lesson player inside `index.html` is the real, interactive animated teacher — procedural, consistent, free, and mathematically accurate. Screen-recording that for your demo (OBS Studio, ScreenToGif) is usually a better deliverable than AI video clips.

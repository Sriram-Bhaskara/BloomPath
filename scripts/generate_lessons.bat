@echo off
cd /d "%~dp0\.."
title BloomPath - Generate Lesson Videos via Runway

echo.
echo ========================================
echo   BloomPath Lesson Video Generator
echo ========================================
echo.
echo This will call Runway ML to generate short animated clips
echo for each topic. Requires credits in your Runway dev account.
echo.
echo Output will be saved to assets\media\
echo.
pause

python scripts\generate_video.py --prompt "A friendly cartoon scene of three red apples on a wooden table in a sunny classroom. A pointing finger counts them one by one: 1, 2, 3. Soft pastel colors, child-friendly, 2D animation style." --duration 5 --output "lesson_counting.mp4"

python scripts\generate_video.py --prompt "A cheerful 2D cartoon: two cookies on a plate, a child's hand places one more cookie, then all three together with a plus sign floating above. Bright, friendly, slow and clear." --duration 5 --output "lesson_add_subtract.mp4"

python scripts\generate_video.py --prompt "A gentle cartoon scene of three plates each with two cookies, then all six cookies gathered together with a multiplication symbol. Pastel colors, calm, educational." --duration 5 --output "lesson_multiply.mp4"

python scripts\generate_video.py --prompt "A balance scale cartoon: left side has a box labeled x plus two blocks, right side has five blocks. Blocks move to equalize. Shows x equals 3. Soft colors, 2D flat style." --duration 5 --output "lesson_linear_eq.mp4"

echo.
echo DONE. Check assets\media\ for the generated clips.
echo.
pause

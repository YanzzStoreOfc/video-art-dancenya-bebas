#!/usr/bin/env python3
import os
import sys
import time
import subprocess
from PIL import Image

def frame_to_ascii(frame_path, width=100):
    img = Image.open(frame_path).convert('L')
    img = Image.eval(img, lambda x: min(255, max(0, (x - 70) * 1.3)))
    aspect_ratio = img.height / img.width
    new_height = int(aspect_ratio * width * 0.45)
    img = img.resize((width, new_height))
    chars = "@%#*+=-:. "
    pixels = list(img.getdata())
    char_length = len(chars)
    ascii_str = ''.join([chars[min(pixel * char_length // 256, char_length - 1)] for pixel in pixels])
    return '\n'.join([ascii_str[i:i+width] for i in range(0, len(ascii_str), width)])

def play_video(video_path, fps=10, ascii_width=100):
    temp_dir = "/data/data/com.termux/files/home/tmp_frames"
    os.makedirs(temp_dir, exist_ok=True)
    os.system(f"rm -f {temp_dir}/frame_*.jpg")
    
    subprocess.run(f"ffmpeg -i '{video_path}' -vf fps={fps} {temp_dir}/frame_%04d.jpg -y", 
                   shell=True, capture_output=True)
    
    frames = sorted([f for f in os.listdir(temp_dir) if f.endswith('.jpg')])
    if not frames:
        print("Gagal ekstrak frame!")
        return
    
    for i, frame in enumerate(frames):
        start = time.time()
        frame_path = os.path.join(temp_dir, frame)
        ascii_art = frame_to_ascii(frame_path, ascii_width)
        os.system('clear')
        print(ascii_art)
        print(f"\n[{i+1}/{len(frames)}]")
        
        elapsed = time.time() - start
        if elapsed < (1.0 / fps):
            time.sleep((1.0 / fps) - elapsed)
    
    os.system(f"rm -rf {temp_dir}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python kicau.py <video.mp4> [fps] [lebar]")
        sys.exit(1)
    
    video = sys.argv[1]
    fps = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    lebar = int(sys.argv[3]) if len(sys.argv) > 3 else 100
    
    play_video(video, fps, lebar)
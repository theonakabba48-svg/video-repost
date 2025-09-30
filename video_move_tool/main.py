import os
import moviepy.editor as mp

INPUT_DIR = "to_upload"
OUTPUT_DIR = "out"

def process_video(input_path, output_path):
    clip = mp.VideoFileClip(input_path)
    # 简单处理：调整分辨率 + 增加一点音量
    clip_resized = clip.resize(height=720)
    final_clip = clip_resized.volumex(1.1)
    final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac")

def main():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    for filename in os.listdir(INPUT_DIR):
        if filename.endswith((".mp4", ".mov", ".avi")):
            input_path = os.path.join(INPUT_DIR, filename)
            output_path = os.path.join(OUTPUT_DIR, f"processed_{filename}")
            print(f"Processing {filename}...")
            process_video(input_path, output_path)
            print(f"Saved to {output_path}")

if __name__ == "__main__":
    main()

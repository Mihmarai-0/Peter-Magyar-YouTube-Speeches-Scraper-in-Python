import pandas as pd
import time
import random
import os
from yt_dlp import YoutubeDL

# --- CONFIGURATION ---
# add the path of dataset created from step 2
INPUT_FILE = r'D:\1! PythonProjects\mpdata22.csv'
ID_COLUMN = 'file_id'
OUTPUT_FILE = 'videos_with_stats_500.csv'

def process_and_save_stats(video_ids):
    ydl_opts = {
        'quiet': True, 
        'no_warnings': True,
        'skip_download': True,
        'extract_flat': False,
        'ignoreerrors': True,
    }
    
    batch_results = []
    total_count = len(video_ids)
    
    with YoutubeDL(ydl_opts) as ydl:
        for index, v_id in enumerate(video_ids):
            url = f"https://www.youtube.com/watch?v={v_id}"
            print(f"[{index+1}/{total_count}] Processing: {v_id}...", end="\r")
            
            try:
                info = ydl.extract_info(url, download=False)
                if info:
                    video_data = {
                        'video_id': v_id,
                        'views': info.get('view_count', 0),
                        'likes': info.get('like_count', 0),
                        'comments': info.get('comment_count', 0),
                        'status': 'Success'
                    }
                else:
                    video_data = {'video_id': v_id, 'status': 'Failed/Private'}
            
            except Exception as e:
                video_data = {'video_id': v_id, 'status': f'Error: {str(e)[:50]}'}

            batch_results.append(video_data)

            # --- AUTOMATIC SAVING & BREAK LOGIC ---
            if (index + 1) % 50 == 0 or (index + 1) == total_count:
                # Convert current batch to DataFrame
                temp_df = pd.DataFrame(batch_results)
                
                # Check if file exists to determine if we need a header
                file_exists = os.path.isfile(OUTPUT_FILE)
                
                # Append to CSV
                temp_df.to_csv(OUTPUT_FILE, mode='a', index=False, header=not file_exists)
                
                print(f"\n[!] Saved {index+1} records to {OUTPUT_FILE}")
                
                # Clear batch list after saving to free memory
                batch_results = []

                # Long breather every 50 videos
                if (index + 1) % 50 == 0 and (index + 1) != total_count:
                    print(f"Reached {index+1} videos. Taking a 20s breather...")
                    time.sleep(20)
            
            # Standard Anti-Ban sleep
            time.sleep(random.uniform(5.0, 10.0))

# 1. Load your data
df = pd.read_csv(INPUT_FILE)
video_ids = df[ID_COLUMN].tolist()

# 2. Run the process (Saving happens internally now)
print(f"Starting process for {len(video_ids)} videos...")

process_and_save_stats(video_ids)

print(f"\n\nTask Complete! All results are in {OUTPUT_FILE}")

# merge the step 2 dataset with step 3 dataset by the yt id
# e.g in R by using left_join() or however you want
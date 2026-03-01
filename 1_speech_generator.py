import pathlib
import csv
import speech_scraper
import random
import time

# insert path of the yt id csv from step 0
path = pathlib.Path(r"C:\Users\Acer\Desktop\mp\mp_video_data.csv")

# the output speech path is determined in speech_scraper.py
# line 27-33


lines = path.read_text().splitlines()
reader = csv.reader(lines, delimiter="|")
video_data = []
for alma in reader:
    video_data.append(alma)


successful = 0
# add slice to video data to contniue scraping after a break
# e.g if you scraped a 100 speeches but stopped
# add a 100 to the first part of the slice to continues from 101st yt id eg: (video_data[100:])
# add 100 to succesful to keep track where you are so that the counter will 
# continue to count from 100: eg: successful = 100
# also replace file_counter = 1 in speech_scraper.py by 100

for i, video in enumerate(video_data[:]):
    id = video[0]
    title = video[1]
    date = video[2]
    
    try:
        # Better delay calculation
        if i % 8 == 0 and i > 0:
            # Every 10th download, take a longer break
            delay = random.uniform(199, 219)  # 2-4 minutes
            print(f"Decoy break: {delay/60:.1f} minutes")
        else:
            # Normal delay with more spread
            delay = random.uniform(24, 53)  # 35-70 seconds
        
        time.sleep(delay)
        
        # Your existing function
        speech_scraper.get_speech(cim=title, datum=date, videoazonosito=id)
        successful += 1
        
    except Exception as e:
        print(f"Failed {id}: {e}")
        # Emergency long delay on error
        time.sleep(150)  # 5 minutes

print(f"Completed: {successful}/{len(video_data)}")
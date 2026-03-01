from youtube_transcript_api import YouTubeTranscriptApi
import time
import random


# line 31 specify the speech output folder path

# add number where you left off
file_counter = 1

def get_speech(nyelv="hu", videoazonosito="", formatum="txt", cim="", datum=""):
    """
    Add subtitle language and Youtube Id
    Return the full text subtitle in a preferred formatr
    
    """ 
    global file_counter

    try:
        ytt_api = YouTubeTranscriptApi()
        speech = ytt_api.fetch(languages=[f"{nyelv}"], video_id=f"{videoazonosito}")

        full_speech = ""
        counter = 0

        for line in speech:
            full_speech += f"{line.text}\n"


            # add the place where you want to create the speeches folder
        with open(rf"C:\Users\Acer\Desktop\mp\speeches\{videoazonosito}_{datum}_{cim}_{file_counter}.{formatum}", "w", encoding="utf-8") as f:
                f.write(full_speech)

        file_counter += 1
        timegenerator = random.randint(20,35)
        time.sleep(timegenerator)
    except:
         file_counter += 1
         pass
         




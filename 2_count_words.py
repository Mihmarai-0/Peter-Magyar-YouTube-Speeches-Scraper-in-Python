import pathlib
import csv
import re
import crime_val_vocab
import econ_val_vocab
import pub_val_vocab
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# check line 74 for imporatnt information

# add the path of the speeches folder (determiend in speech_scraper.py line 31)
folderpath = pathlib.Path(r"C:\Users\Acer\Desktop\mp\speeches")

#add path of the yt video id data from step 0
path_to_video_id = pathlib.Path(r"C:\Users\Acer\Desktop\mp\mp_video_data.csv")
lines = path_to_video_id.read_text().splitlines()
video_id_reader = csv.reader(lines, delimiter="|")
video_id_data = []
for video_id in video_id_reader:
    video_id_data.append(video_id)

clean_data = {}
results = []


#count valence words
for current_speech in folderpath.glob("*txt"):

    speech =  current_speech.read_text(encoding="utf-8").split()
    total_lenght = len(speech)

    # counters 
    current_date = ""
    total_valence_score = 0 
    econ_valence = 0
    crime_valence = 0
    pub_valence = 0
    campaign = ""
    
    # count crime related valence
    crime_valence_vocab = crime_val_vocab.corruption_crime_single_words
    crime_valence_vocab_counter = {word: 0 for word in crime_valence_vocab}

    for word in speech:
        for valence in crime_valence_vocab:
            if valence in word.lower():
                total_valence_score += 1
                crime_valence += 1
                crime_valence_vocab_counter[valence] +=1

    # count economic related valence
    econ_valence_vocab = econ_val_vocab.economic_valence_words
    econ_valence_vocab_counter = {word: 0 for word in econ_valence_vocab}
    for word in speech:
        for valence in econ_valence_vocab:
            if valence in word.lower():
                total_valence_score += 1
                econ_valence += 1
                econ_valence_vocab_counter[valence] +=1

    # count public services related valence
    pub_valence_vocab = pub_val_vocab.public_services_valence_words
    pub_valence_vocab_counter = {word: 0 for word in pub_valence_vocab}
    for word in speech:
        for valence in pub_valence_vocab:
            if valence in word.lower():
                total_valence_score += 1
                pub_valence += 1
                pub_valence_vocab_counter[valence] +=1

    # getting the date and formatting it for each speech
    # replace slice numbers so that they slice the yt id out of path
    # e.g.: C:\Users\Acer\Desktop\mp\speeches\nSJW85tTs2o_20240417_Békéscsaba.Talpra Magyarok!_5.txt
    # slice is [34:45] from file path to get yt id

    current_video_id = str(current_speech)[34:45]

    for video_id in video_id_data:
        if video_id[0] == current_video_id:
            current_date = video_id[2]

    proper_date = datetime.strptime(current_date, r"%Y%m%d")
    jo_datum = proper_date.date()

    # calculate relative valence scores
    relative_valence = total_valence_score / total_lenght
    rel_econ_valence = econ_valence / total_lenght 
    rel_crime_valence = crime_valence / total_lenght 
    rel_pub_valence = pub_valence / total_lenght 




    # putting the data into a dict
    clean_data[jo_datum] = [total_valence_score,
                            relative_valence,
                            rel_crime_valence,
                            rel_econ_valence,
                            rel_pub_valence] 
    
    # add anything you might want to get out of the title

    if "Talpra, Magyarok!" in str(current_speech):
        campaign = "Talpra, Magyarok!"
    elif "Nemzet Hangja" in str(current_speech):
        campaign = "Nemzet Hangja"
    elif "80 nap alatt Magyarország körül" in str(current_speech):
        campaign = "80 nap alatt Magyarország körül"
    elif "80 nap Magyarország körül" in str(current_speech):
        campaign = "80 nap alatt Magyarország körül"
    else:
        campaign = "No Specific Campaign"

        
    row_data = {
        'date': jo_datum,
        'total_words': total_lenght,
        'total_valence_score': total_valence_score,
        'relative_valence': relative_valence,
        'rel_crime_valence': rel_crime_valence,
        'rel_econ_valence': rel_econ_valence, 
        'rel_pub_valence': rel_pub_valence,
        'file_id': current_video_id,
        "campaign": campaign
    }
    
    results.append(row_data)
    

total = {}
econ = {}
crime = {}
pub = {}

for key, value in clean_data.items():
    total[key] = value[1]
    econ[key] = value[3]
    crime[key] = value[2]
    pub[key] = value[4]

#save results to csv
df = pd.DataFrame(results)
df.to_csv('mpdata22.csv', index=False, encoding='utf-8')
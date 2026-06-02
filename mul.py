# modules importing

import streamlit as st
import pandas as pd
import os
import base64
from gtts import gTTS
from mtranslate import translate

# read the dataframe
df=pd.read_csv(r"C:\Users\vanda\Downloads\13th  - NLP project\MULTIPLE LANGUAGE TRANSLATION\language.csv")
#df.dropna(inplace="True")
lang=df['name'].to_list()
langlist=tuple(lang)

langcode=df['iso'].to_list()

# creation dectionary

lang_array={lang[i]:langcode[i] for i in range(len(langcode))}

# streamlit UI 

st.title("Language Translator")
input_text=st.text_area("Hi please text here translate",height=200)
choice=st.sidebar.radio("Select language",langlist)

speech_langs={
    "af": "Afrikaans",
    "ar": "Arabic",
    "bg": "Bulgarian",
    "bn": "Bengali",
    "bs": "Bosnian",
    "ca": "Catalan",
    "cs": "Czech",
    "cy": "Welsh",
    "da": "Danish",
    "de": "German",
    "el": "Greek",
    "en": "English",
    "eo": "Esperanto",
    "es": "Spanish",
    "et": "Estonian",
    "fi": "Finnish",
    "fr": "French",
    "gu": "Gujarati",
    "od" : "odia",
    "hi": "Hindi",
    "hr": "Croatian",
    "hu": "Hungarian",
    "hy": "Armenian",
    "id": "Indonesian",
    "is": "Icelandic",
    "it": "Italian",
    "ja": "Japanese",
    "jw": "Javanese",
    "km": "Khmer",
    "kn": "Kannada",
    "ko": "Korean",
    "la": "Latin",
    "lv": "Latvian",
    "mk": "Macedonian",
    "ml": "Malayalam",
    "mr": "Marathi",
    "my": "Myanmar (Burmese)",
    "ne": "Nepali",
    "nl": "Dutch",
    "no": "Norwegian",
    "pl": "Polish",
    "pt": "Portuguese",
    "ro": "Romanian",
    "ru": "Russian",
    "si": "Sinhala",
    "sk": "Slovak",
    "sq": "Albanian",
    "sr": "Serbian",
    "su": "Sundanese",
    "sv": "Swedish",
    "sw": "Swahili",
    "ta": "Tamil",
    "te": "Telugu",
    "th": "Thai",
    "tl": "Filipino",
    "tr": "Turkish",
    "uk": "Ukrainian",
    "ur": "Urdu",
    "vi": "Vietnamese",
    "zh-CN": "Chinese"
    
}

# function decode

def get_binary_file_downloader_html(bin_file,file_label="file"):
    with open(bin_file,"rb")as f:
        data=f.read()
    bin_str=base64.base64encode(data).decode()
    href=f'{'<a href="data:application/octet-stream;base64"{bin_str}download="{os.path.basename{(bin_file)}">{file_label}</a>'}'
    return href

c1,c2=st.columns([4,3])
if(len(input_text))>0:
    try:
        output=translate(input_text,lang_array[choice])
        with c1:
            st.text_area("Translate text",output,height=200)
        if lang_array[choice]in speech_langs.keys():
            with c2:
                aud_file=gTTS(text=output,lang=lang_array[choice],slow=False)
                file_path="audio.mp3"
                aud_file.save(file_path)

                aud_file=open(file_path,'rb')
                audio_bytes=aud_file.read()
                st.audio(audio_bytes,format="audio.mp3")
                st.markdown(get_binary_file_downloader_html("file_path","aud_file"),unsafe_allow_html=False)
    except Exception as e:
        st.error(e)

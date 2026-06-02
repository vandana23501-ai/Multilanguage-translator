from gtts import gTTS
from playsound import playsound
languange="en"
audio="speech.mp3"
sp=gTTS(text="my name is vandana i am from andhrapradesh",lang=languange,slow=False)
sp.save(audio)
playsound(audio)

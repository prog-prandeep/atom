import pyaudio
import numpy as np
import time


FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100
THRESHOLD = 20000  
DEBOUNCE_TIME = 0.5  
CHUNK = 1024  
a = 0
last_clap_time = 0

def detect_clap_or_snap(data, current_time):
    global last_clap_time, a
    audio_data = np.frombuffer(data, dtype=np.int16)
    peak = np.abs(audio_data).max()
    if peak > THRESHOLD and (current_time - last_clap_time) > DEBOUNCE_TIME:
        last_clap_time = current_time
        print("Clap or Snap detected!")
        a += 1
        print(a)

def main():
    audio = pyaudio.PyAudio()
    stream = audio.open(format=FORMAT, channels=CHANNELS,
                        rate=RATE, input=True,
                        frames_per_buffer=CHUNK)

    data = stream.read(CHUNK)
    current_time = time.time()
    detect_clap_or_snap(data, current_time)



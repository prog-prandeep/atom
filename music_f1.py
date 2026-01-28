import os
from pygame import mixer

def play_music(keyword, music_dir):

    
    if not os.path.exists(music_dir):
        print(f"Directory not found: {music_dir}")
        return

    
    music_files = [f for f in os.listdir(music_dir) if f.endswith(('.mp3', '.wav', '.ogg'))]

    
    for file in music_files:
        if keyword.lower() in file.lower():
            file_path = os.path.join(music_dir, file)

            
            if not mixer.get_init():
                mixer.init()

            
            if mixer.music.get_busy():
                mixer.music.stop()
                
           
            mixer.music.load(file_path)
            mixer.music.play()
            print(f"Now playing: {file}")
            return

    print(f"No music found for keyword: {keyword}")

if __name__ == "__main__":
    music_directory = "c:/Users/PC/Desktop/atom2/music"

    while True:
        user_input = input().strip()

        if 'stop' in user_input:
            if mixer.get_init() and mixer.music.get_busy():
                mixer.music.stop()
                print("Music stopped.")
            else:
                print("No music is currently playing.")
        else:
            play_music(user_input, music_directory)

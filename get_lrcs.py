from mutagen import File
import pathlib
from pathlib import Path
import os
#import subprocess
import syncedlyrics

def get_lyrics(artist_name, song_name, song_file):
    #run = subprocess.run(['syncedlyrics', f'"{artist_name} {song_name}"', '-o', f'./lyrics/{song_name}.lrc'], capture_output=True, text=True)
    
    #if run.returncode == 0:
    #    print(f"Lyrics saved to ./lyrics/{song_name}.lrc")
    #else:
    #    print(f"Error: {run.returncode}")

    if (syncedlyrics.search(f"{song_name} {artist_name}", save_path=f"{song_file.parent}/{song_name}.lrc")):
        print(f"Lyrics saved to {song_file.parent}/{song_name}.lrc")

def get_song_details(file_path):
    audio_file = File(file_path)
    if audio_file is not None:
        title = audio_file.get('TIT2') or audio_file.get('TITLE')
        artist = audio_file.get('TPE1') or audio_file.get('ARTIST')
        song_name = str(title[0]) if title else None
        artist_name = str(artist[0]) if artist else None
        return song_name, artist_name
    return None

def load_album(album_path):
    
    album_songs = []

    for song_file in pathlib.Path(album_path).rglob('*.flac') or pathlib.Path(album_path).rglob('*.mp3'):
        album_songs.append(song_file)
        #print(str(song_file.parent))

    for _, song in enumerate(album_songs):
        song_name, artist_name = get_song_details(song)

        if song_name:
            get_lyrics(artist_name, song_name, song)
        else:
            print("Song name not found")

if __name__ == '__main__':
    get_path = input("Enter album path: ")

    album_path = os.path.abspath(Path(get_path))
    print(album_path)
    
    load_album(album_path)
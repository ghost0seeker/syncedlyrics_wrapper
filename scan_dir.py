import pathlib

def load_album(album_path):
    
    album_songs = []

    for flac_file in pathlib.Path(album_path).glob('*.flac') or pathlib.Path(album_path).glob('*.mp3'):
        album_songs.append(flac_file)

    for idx, song in enumerate(album_songs):
        print(f"{idx}: {song}")

if __name__ == '__main__':

    album_path = input("Enter album path: ")

    load_album(album_path)

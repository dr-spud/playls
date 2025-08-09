import subprocess
import os
from yt_dlp import YoutubeDL

class song:
    def __init__(self, name, artist, duration):
        self.name = name
        self.artist = artist
        self.duration = duration


class playlist:
    def __init__(self, name):
        self.name = name
        self.contents = []

    def add(self, song):
        self.contents.append(song)
    
    def see_contents(self):
        return self.contents
    
    def __repr__(self):
        return self.name



def add_song(link, no_playlist=True, playlist='downloads'):
    playlist_folder = f"playlists/{playlist}"
    playlist_error_handling = not no_playlist

    ydl_opts = {
        'quiet': True,
        'format': 'bestaudio',
        'outtmpl': os.path.join(playlist_folder, '%(title)s.%(ext)s'),
        'noplaylist': no_playlist,

        'ignoreerrors': playlist_error_handling,
        'continuedl': playlist_error_handling,
        'nooverwrites': playlist_error_handling,
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(link, download=True)
    
    if playlist is None:
        print(f"{info['title']} ")

    
    


def sync():
    pass

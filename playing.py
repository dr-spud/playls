import os
from songs import playlist


def load_playlists():
    playlists = []

    playlist_path = os.path.abspath('playlists')

    for playlist_name in os.listdir(playlist_path):
        pl = playlist(playlist_name)

        for song in os.listdir(os.path.join(playlist_path, playlist_name)):
            pl.add(song)
        
        playlists.append(pl)
    
    return playlists

load_playlists()


        
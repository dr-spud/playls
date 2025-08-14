import os
from songs import playlist
import mpv


def load_playlists():
    playlists = []

    playlist_path = os.path.abspath('playlists')

    for playlist_name in os.listdir(playlist_path):
        pl = playlist(playlist_name)

        for song in os.listdir(os.path.join(playlist_path, playlist_name)):
            pl.add(song)
        
        playlists.append(pl)
    
    return playlists

def play(song):
    player = mpv.MPV()
    player.play(song)
    player.wait_for_playback()


        
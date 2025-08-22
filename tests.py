from classes import playlist, song
import os


def sync():
    playlists = []
    for pl in os.listdir("playlists"):
        playlist_object = playlist(pl)
        playlists.append(playlist_object)

        for s in os.listdir(os.path.join("playlists", pl)):
            song_title = s.rstrip(".webm")
            song_path = os.path.join("playlists", pl, s)
            song_object = song(song_title, playlist_object, song_path)

            playlist_object.add_song(song_object)

    return playlists

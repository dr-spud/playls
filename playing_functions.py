import os
from songs import playlist
import mpv
import sys
import subprocess
from classes import song, playlist


def sync():
    playlists = []
    for pl in os.listdir("playlists"):
        playlist_object = playlist(pl)
        playlists.append(playlist_object)

        for s in os.listdir(os.path.join("playlists", pl)):
            song_title = os.path.splitext(s)[0]
            song_path = os.path.join("playlists", pl, s)
            song_object = song(song_title, playlist_object, song_path)

            playlist_object.add_song(song_object)

    return playlists

def play(song):
    

    def my_log(loglevel, component, message):
        # print('[{}] {}: {}'.format(loglevel,component,message))
        pass

    player = mpv.MPV(
        log_handler=my_log,
        input_default_bindings=True,
        input_vo_keyboard=True
    )

    @player.property_observer('filename/no-ext')
    def name_observer(_name, value):
        if value is not None:
            print(f"Currently playing: {value}")

    @player.property_observer('time-pos')
    def time_observer(_name, value):
        if value is not None:
            formatted_time = f"{value:.2f} s"
            print(formatted_time, "/", str(player.duration).strip(), "s", end='\r')

    subprocess.run(['clear'])

    player.play(song)
    player.wait_for_playback()
    
    print(song)
    print("finished playing")


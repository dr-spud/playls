import os
import subprocess

from songs import add_song

from playing import load_playlists, play
from menu_functions import (
    add_song_menu,
    playlist_menu,
    open_playlist_menu,
)

def main():

    if not os.path.exists('./playlists'):
        os.makedirs('./playlists')

    playlists = load_playlists()
    subprocess.run(['clear'])
    print(open("menus/play-ls_ascii.txt").read())
    print(open("menus/start.txt").read())

    response = input("::::").lower()
    match response:
        case "a":
            add_song_menu()
        case "c":
            print("opening playlist menu")
            playlist_menu(playlists)
        case "q":
            print("goodbye!")
            return
        case _:
            main()




if __name__ == "__main__":
    main()
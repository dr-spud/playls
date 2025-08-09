import os
import subprocess

from songs import add_song

from playing import load_playlists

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


def add_song_menu():
    subprocess.run(['clear'])
    print("ADD A SONG:")
    URL = input("url to download: \n")
    no_playlist = False if input("Download entire playlist? (y/N)\n").lower() == "y" else True
    playlist = input("Which playlist would you like to download to?\n")


    print("Downloading...")
    add_song(URL, no_playlist, playlist)
    print("Finished!")
    load_playlists()

def playlist_menu(playlists):
    num = 1
    subprocess.run(['clear'])
    print("YOUR PLAYLISTS: \n")
    for pl in playlists:
        print(f"{num}: {pl}\n--------------------------------\n")
        num += 1

    print(open("menus/playlist_menu.txt").read())

    response = input("::::").lower()

    match response:
        case "b":
            main()

def open_playlist_menu(playlist):
    pass



if __name__ == "__main__":
    main()
import os
import subprocess

from playing import load_playlists, play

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
    playlists_dict = {}
    print("YOUR PLAYLISTS: \n")

    for pl in playlists:
        playlists_dict[num] = pl
        print(f"{num}: {pl}\n--------------------------------\n")
        num += 1
        

    print(open("menus/playlist_menu.txt").read())
    print(playlists_dict)
    response = input("::::").lower()

    match response:
        case "b":
            main()
        case "s":
            choosing = True
            while choosing is True:
                playlist_selection = input("Which playlist would yo like to select?")
                if int(playlist_selection) < (len(playlists) + 1) and int(playlist_selection) > 0:
                    choosing = False
                    open_playlist_menu(playlists_dict[int(playlist_selection)])
                else:
                    print("invalid choice")
            
        case _:
            playlist_menu(playlists)

def open_playlist_menu(playlist):
    subprocess.run(['clear'])
    path = os.path.join(os.path.abspath("./playlists"), str(playlist))

    song_dict = {}
    num = 1

    for song in os.listdir(path):
        song_dict[num] = os.path.join(str(path), str(song))
        print(f"{num} -|- {song.rstrip(".webm")}")
        num += 1
    
    print(open("menus/song_menu.txt").read())

    user_input = input("::::").lower()
    match user_input:
        case "p":
            song_choice = input("which song would you like to play?")
            chosen_song = song_dict[int(song_choice)]
            play(chosen_song)


def playing_menu():
    pass
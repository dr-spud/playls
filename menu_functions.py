import os
import subprocess

from playing_functions import play, sync

playlists = sync()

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

def starting_menu():

    if not os.path.exists('./playlists'):
        os.makedirs('./playlists')

    subprocess.run(['clear'])
    print(open("menus/play-ls_ascii.txt").read())
    print(open("menus/start.txt").read())

    response = input("::::").lower()
    match response:
        case "a":
            add_song_menu()
        case "c":
            print("opening playlist menu")
            playlist_menu()
        case "q":
            print("goodbye!")
            return
        case _:
            starting_menu()

def playlist_menu():
    num = 1
    subprocess.run(['clear'])
    playlists_dict = {}
    print("YOUR PLAYLISTS: \n")

    for pl in playlists:
        playlists_dict[num] = pl
        print(f"{num}: {pl.title}\n--------------------------------\n")
        num += 1
        

    print(open("menus/playlist_menu.txt").read())
    response = input("::::").lower()

    match response:
        case "b":
            starting_menu()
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
            playlist_menu()

def open_playlist_menu(playlist):
    subprocess.run(['clear'])
    song_dict = {}
    
    for s in playlist.songs:
        print(f"{s.num}|{s.title}")
        song_dict[s.num] = s
    
    print(open("menus/song_menu.txt").read())

    user_input = input("::::").lower()
    match user_input:
        case "p":
            print(song_dict)
            song_choice = input("which song would you like to play?")
            chosen_song = song_dict[int(song_choice)]
            play(chosen_song.fullpath)
            print("goodbye")
        case "b":
            playlist_menu()


def playing_menu(metadata):
    subprocess.run(["clear"])
    print("Currently playing")
    print(metadata)
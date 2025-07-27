import os
import subprocess

from songs import add_song

def main():

    if not os.path.exists('./playlists'):
        os.makedirs('./playlists')

    subprocess.run(['clear'])
    2
    print(open("play-ls_ascii.txt").read())
    URL = input("url to download: \n")
    no_playlist = False if input("Download entire playlist? (y/N)\n").lower() == "y" else True
    playlist = input("Which playlist would you like to download to?\n")


    print("Downloading...")
    add_song(URL, no_playlist, playlist)
    print("Finished!")

if __name__ == "__main__":
    main()

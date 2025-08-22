import os
import subprocess

class playlist:
    def __init__(self, title=None):
        self.title = title
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)
        song.num = len(self.songs)

    def view_songs(self):
        print(self.songs)
    
    def __repr__(self):
        return (f"playlist: {self.title}")

class song:
    def __init__(self, title, playlist, fullpath):
        self.title = title
        self.playlist = playlist
        self.fullpath = fullpath
        self.num = 0


    def set_num(self):
        pass
    def __repr__(self):
        return (self.title + "from: " + self.playlist.title + "\n")
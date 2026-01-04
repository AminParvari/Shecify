from llist import dllist
#import main
class song_library:

    library = dllist()

    def __init__(self, name, artist, year, duration):
        self.name = name 
        self.artist = artist
        self.year = year
        self.duration = duration 

    def add_song(self):
        song_library.library.append(self)
        print(f"Added {self.name} by {self.artist}")



song1 = song_library("ghased", "ebi", 1970, 200)
song1.add_song()
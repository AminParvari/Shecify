from llist import dllist
import main
class song_library:

    library = dllist()
    id = 1

    def __init__(self, name, artist, year, duration):
        self.name = name 
        self.artist = artist
        self.year = year
        self.duration = duration 
        self.id = song_library.id
        song_library.id +=1

    def add_song(self):
        song_library.library.append(self)
        print(f"Added {self.name} by {self.artist}, ID:{self.id}")

    def delete_song(self, song_id):
        found = False
        for song in song_library.library:
            if song.id == song_id:
                song_library.library.remove(song)
                print(f"Deleted {self.name} by {self.artist}, ID: {self.id}")
                found = True
                break
        if not found:
            print(f"No song found with id: {self.id}")

    def search_song(self, keyword):
        found = False
        keyword = keyword.lower()
        for song in song_library.library:
            if keyword in song.name.lower() or song.artist.lower():
                print(f"Founded: ID: {song.id}, Name: {song.id}, Artist: {song.artist}")
                found = True
        if not found:
            print(f"No songs found matching: '{keyword}'")


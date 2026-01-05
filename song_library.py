from llist import dllist

class song_library:

    library = dllist()
    id = 1

    def __init__(self, name, artist, year, duration):
        self.name = name 
        self.artist = artist
        self.year = year
        self.duration = duration 
        self.id = song_library.id
        song_library.id += 1

    def add_song(self):
        song_library.library.append(self)
        print(f"Added: {self.name} - {self.artist} (ID:{self.id})")

    def delete_song(self, song_id):
        found = False
        for song in song_library.library:
            if song.id == song_id:
                song_library.library.remove(song)
                print(f"Deleted: {song.name} - {song.artist} (ID: {song.id})")
                found = True
                break
        if not found:
            print(f"No song found with ID: {song_id}")

    def search_song(self, keyword):
        found = False
        keyword = keyword.lower()
        for song in song_library.library:
            if keyword in song.name.lower() or keyword in song.artist.lower():
                print(f"Found: ID: {song.id}, Name: {song.name}, Artist: {song.artist}")
                found = True
        if not found:
            print(f"No songs found matching: '{keyword}'")

    def get_next_song(self, current_song):
        if not self.library:
            print("Song library is empty!")
            return None
        if current_song is None:
            return self.library.first.value
        
        node = self.library.first
        while node:
            if node.value == current_song:
                if node.next:
                    return node.next.value
                else:
                    print("Reached end of the song list")
                    return None
            node = node.next
        print("Current song not found in library")
        return None

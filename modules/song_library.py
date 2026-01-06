from llist import dllist

class song_library:

    # Doubly linked list to store all song objects
    library = dllist() 
    id = 1

    def __init__(self, name, artist, year, duration):
        self.name = name
        self.artist = artist
        self.year = year
        self.duration = duration
        self.id = song_library.id
        self.play_count = 0
        song_library.id += 1

    def add_song(self):
        # Append this song object to the library
        song_library.library.append(self) 
        print(f"Added: {self.name} - {self.artist} (ID:{self.id})")

    def delete_song(self, song_id):
        # Iterate through library and remove the song with matching ID
        found = False
        node = song_library.library.first
        while node:
            if node.value.id == song_id:
                song_library.library.remove(node)
                print(f"Deleted: {node.value.name} - {node.value.artist} (ID: {node.value.id})")
                found = True
                break
            node = node.next
        if not found:
            print(f"No song found with ID: {song_id}")


    def search_song(self, keyword):
        # Search library for songs matching the keyword in name or artist
        found = False
        keyword = keyword.lower()
        for song in song_library.library:
            if keyword in song.name.lower() or keyword in song.artist.lower():
                print(f"Found: ID: {song.id}, Name: {song.name}, Artist: {song.artist}")
                found = True
        if not found:
            print(f"No songs found matching: '{keyword}'")

    def get_next_song(self, current_song):
        # Return the next song in the library after current_song
        # If current_song is None, return the first song
        if not song_library.library:
            print("Song library is empty!")
            return None
        if current_song is None:
            return song_library.library.first.value
        node = song_library.library.first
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

    def show_playlist(self):
        # Display all songs in the library with details and play count
        if not song_library.library:
            print("Playlist is empty")
            return
        print("Playlist:")
        for song in song_library.library:
            print(f"Name: {song.name}, Artist: {song.artist}, ID: {song.id}, Year: {song.year}, Duration: {song.duration}s, Played: {song.play_count}")

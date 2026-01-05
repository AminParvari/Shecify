from song_library import song_library

class create_queue:

    def __init__(self):
        self.items = []

    def add_to_queue(self, song_id):
        for song in song_library.library:
            if song_id == song.id:
                self.items.append(song)
                print(f"Added to queue: {song.name} - {song.artist} (ID: {song.id})")
                return
        print(f"No song found with ID: {song_id}")

    def dequeue(self):
        if self.items:
            song = self.items.pop(0)
            print(f"Removed from queue: {song.name} - {song.artist} (ID: {song.id})")
            return song
        print("Queue is empty!")
        return None
    
    def is_empty(self):
        return len(self.items) == 0

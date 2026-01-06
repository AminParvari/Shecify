from song_library import song_library

class queue:

    def __init__(self):
        # Initialize an empty queue to store songs
        self.items = []

    def add_to_queue(self, song_id):
        # Find the song by ID in the library and add it to the queue
        for song in song_library.library:
            if song.id == song_id:
                self.items.append(song)
                print(f"Added to queue: {song.name} - {song.artist} (ID: {song.id})")
                return
        print(f"No song found with ID: {song_id}")

    def dequeue(self):
        # Remove and return the first song in the queue (FIFO)
        if self.items:
            song = self.items.pop(0)
            print(f"Removed from queue: {song.name} - {song.artist} (ID: {song.id})")
            return song
        print("Queue is empty!")
        return None

    def is_empty(self):
        # Return True if the queue has no songs
        return len(self.items) == 0

    def show_queue(self):
        # Display all songs currently in the queue with details
        if not self.items:
            print("Queue is empty.")
            return
        print("Current Queue:")
        # Enumerate the queue to show position (1-based index) along with song details
        for i, song in enumerate(self.items, start=1):
            print(f"{i}. {song.name} - {song.artist} (ID: {song.id}, Duration: {song.duration}s, Played: {song.play_count} times)")

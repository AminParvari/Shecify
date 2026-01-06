from song_library import song_library

class player:
    def __init__(self, library, queue, history):
        # Initialize the player with library, queue, and history stack
        self.library = library
        self.queue = queue
        self.history = history
        self.current_song = None  # Track the currently playing song

    def play_next(self):
        # Play the next song either from the queue or the library
        if not self.queue.is_empty():
            song = self.queue.dequeue()  # Get next song from the queue
        else:
            song = self.library.get_next_song(self.current_song)  # Get next song from library

        if song:
            self.current_song = song
            song.play_count += 1  # Increment play count
            self.history.push(song)  # Add song to history
            print(f"Now Playing: {song.name} - {song.artist} (ID: {song.id})")
        else:
            print("No song to play.")

    def play_previous(self):
        # Play the most recently played song from history
        song = self.history.pop()
        if song:
            self.current_song = song
            print(f"Now Playing (Previous): {song.name} - {song.artist} (ID: {song.id})")
        else:
            print("History is empty.")

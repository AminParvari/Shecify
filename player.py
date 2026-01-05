class player:
    def __init__(self, library, queue, history):
        self.library = library
        self.queue = queue
        self.history = history
        self.current_song = None

    def play_next(self):
        if not self.queue.is_empty():
            song = self.queue.dequeue()
        else:
            song = self.library.get_next_song(self.current_song)

        if song:
            self.current_song = song
            song.playCount = getattr(song, 'playCount', 0) + 1
            self.history.push(song)
            print(f"Now Playing: {song.name} - {song.artist} (ID: {song.id})")
        else:
            print("No song to play.")

    def play_previous(self):
        song = self.history.pop()
        if song:
            self.current_song = song
            print(f"Now Playing (Previous): {song.name} - {song.artist} (ID: {song.id})")
        else:
            print("History is empty.")

class historystack:
    def __init__(self):
        # Initialize an empty list to store played songs (history)
        self.items = []

    def push(self, song):
        # Add a song to the top of the history stack
        self.items.append(song)
        print(f"Added to history: {song.name} - {song.artist} (ID: {song.id})")

    def pop(self):
        # Remove and return the most recently played song (LIFO)
        if self.items:
            song = self.items.pop()
            print(f"Removed from history: {song.name} - {song.artist} (ID: {song.id})")
            return song
        print("History is empty")
        return None

    def is_empty(self):
        # Return True if no songs are in the history
        return len(self.items) == 0

    def show_history(self):
        # Display playback history from most recent to oldest
        if not self.items:
            print("History is empty.")
            return
        print("Playback History:")
        # Enumerate the queue to show position (1-based index) along with song details
        for i, song in enumerate(reversed(self.items), start=1):
            print(f"{i}. {song.name} - {song.artist} (ID: {song.id}, Duration: {song.duration}s, Played: {song.play_count} times)")

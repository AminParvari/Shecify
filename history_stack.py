class historystack:
    def __init__(self):
        self.items = []

    def push(self, song):
        self.items.append(song)
        print(f"Added to history: {song.name} - {song.artist} (ID: {song.id})")

    def pop(self):
        if self.items:
            song = self.items.pop()
            print(f"Removed from history: {song.name} - {song.artist} (ID: {song.id})")
            return song
        print("History is empty")
        return None

    def is_empty(self):
        return len(self.items) == 0

class PlaylistIterator:
    def __init__(self, songs):
        self.songs = songs
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        """Play the next song, loop back to start if at end."""
        if not self.songs:
            raise StopIteration("No songs in playlist")

        song = self.songs[self.index]
        self.index = (self.index + 1) % len(self.songs)  # Loop
        return song

    def prev(self):
        """Play the previous song, loop to last if at beginning."""
        if not self.songs:
            return None

        # Move one step back (circular)
        self.index = (self.index - 1) % len(self.songs)
        return self.songs[self.index]
playlist = ["Song A", "Song B", "Song C"]

player = PlaylistIterator(playlist)

print(next(player))  # Song A
print(next(player))  # Song B
print(next(player))  # Song C
print(next(player))  # Song A (loops back)

print(player.prev()) # Song C
print(player.prev()) # Song 
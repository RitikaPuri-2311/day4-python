
class PlaylistManager:

    def __init__(self):
        self.songs = []
        self.index = 0

    def add_item(self, song):
        self.songs.append(song)

    def remove_item(self, song):

        if song in self.songs:
            self.songs.remove(song)

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        return self.songs[index]

    def __contains__(self, item):
        return item in self.songs

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):

        if self.index >= len(self.songs):
            raise StopIteration

        song = self.songs[self.index]
        self.index += 1

        return song

    def __add__(self, other):

        new_playlist = PlaylistManager()
        new_playlist.songs = self.songs + other.songs

        return new_playlist
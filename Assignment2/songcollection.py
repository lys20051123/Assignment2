"""..."""

# TODO: Create your SongCollection class in this file
import json
from operator import attrgetter
from song import Song

class SongCollection:

    def __init__(self):
        self.songs = []

    def __str__(self):
        return "\n".join(str(song) for song in self.songs)

    def add_song(self, song):
        self.songs.append(song)

    def get_number_of_unlearned_songs(self):
        return sum(1 for song in self.songs if not song.is_learned)

    def get_number_of_learned_songs(self):
        return sum(1 for song in self.songs if song.is_learned)

    def load_songs(self, filename):
        try:
            with open(filename, 'r') as file:
                songs_data = json.load(file)
                for song_data in songs_data:
                    song = Song(
                        song_data['title'],
                        song_data['artist'],
                        song_data['year'],
                        song_data['is_learned']
                    )
                    self.songs.append(song)
        except FileNotFoundError:
            print(f"File {filename} not found. Starting with empty song list.")

    def save_songs(self, filename):
        songs_data = []
        for song in self.songs:
            songs_data.append({
                'title': song.title,
                'artist': song.artist,
                'year': song.year,
                'is_learned': song.is_learned
            })

        with open(filename, 'w') as file:
            json.dump(songs_data, file, indent=2)

    def sort(self, key):
        if key == 'year':
            self.songs.sort(key=attrgetter('year', 'title'))
        elif key == 'title':
            self.songs.sort(key=attrgetter('title'))
        elif key == 'artist':
            self.songs.sort(key=attrgetter('artist', 'title'))
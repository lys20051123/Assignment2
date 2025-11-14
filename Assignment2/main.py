"""""
Name: Liu Yangshuo
Date Started: 11.1
Brief Project Description: Song List 2.0 - A GUI application for managing songs
GitHub URL:
"""
# TODO: Create your main program in this file, using the SongListApp class

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.button import Button
from kivy.properties import StringProperty, ListProperty
from songcollection import SongCollection

class SongListApp(App):
    status_text = StringProperty()
    sort_options = ListProperty()

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.song_collection = SongCollection()
        self.current_sort = "Title"
        self.sort_options = ["Title", "Artist", "Year"]

    def build(self):
        self.title = "Song List 2.0 - by Liu Yangshuo"
        self.load_songs()
        self.update_status()
        return Builder.load_file('app.kv')

    def load_songs(self):
        self.song_collection.load_songs('songs.json')
        self.sort_songs(self.current_sort)

    def on_stop(self):
        self.song_collection.save_songs('songs.json')

    def sort_songs(self, sort_key):
        key_map = {
            "Title": "title",
            "Artist": "artist",
            "Year": "year"
        }

        internal_key = key_map.get(sort_key, "title")

        self.current_sort = sort_key

        self.song_collection.sort(internal_key)
        self.update_song_buttons()

    def update_song_buttons(self):
        if hasattr(self, 'root') and self.root and hasattr(self.root.ids, 'songs_layout'):
            song_list_layout = self.root.ids.songs_layout
            song_list_layout.clear_widgets()

            for song in self.song_collection.songs:
                button_text = f"{song.title} by {song.artist} ({song.year})"
                if song.is_learned:
                    button_text += " (learned)"

                button = Button(
                    text=button_text,
                    size_hint_y=None,
                    height=40
                )

                if song.is_learned:
                    button.background_color = (0, 1, 0, 1)
                else:
                    button.background_color = (1, 0, 0, 1)

                button.song = song
                button.bind(on_release=self.handle_song_click)

                song_list_layout.add_widget(button)

    def handle_song_click(self, button):
        song = button.song
        if song.is_learned:
            song.mark_unlearned()
        else:
            song.mark_learned()

        self.update_song_buttons()
        self.update_status()

    def add_song(self):
        if not hasattr(self, 'root') or not self.root:
            return

        title_input = self.root.ids.title_input
        artist_input = self.root.ids.artist_input
        year_input = self.root.ids.year_input
        status_label = self.root.ids.bottom_status

        title = title_input.text.strip()
        artist = artist_input.text.strip()
        year_text = year_input.text.strip()

        if not title or not artist or not year_text:
            status_label.text = "All fields must be completed"
            return

        try:
            year = int(year_text)
        except ValueError:
            status_label.text = "Please enter a valid number"
            return

        if year <= 0:
            status_label.text = "Year must be > 0"
            return

        from song import Song
        new_song = Song(title, artist, year, False)
        self.song_collection.add_song(new_song)
        self.sort_songs(self.current_sort)

        title_input.text = ""
        artist_input.text = ""
        year_input.text = ""
        status_label.text = ""

        self.update_status()

    def clear_inputs(self):
        if not hasattr(self, 'root') or not self.root:
            return

        self.root.ids.title_input.text = ""
        self.root.ids.artist_input.text = ""
        self.root.ids.year_input.text = ""
        self.root.ids.bottom_status.text = ""

    def update_status(self):
        learned = self.song_collection.get_number_of_learned_songs()
        unlearned = self.song_collection.get_number_of_unlearned_songs()
        self.status_text = f"To learn: {unlearned} Learned: {learned}"

if __name__ == '__main__':
    SongListApp().run()
"""..."""


# TODO: Create your Song class in this file

class Song:

    def __init__(self, title="", artist="", year=0, is_learned=False):
        """Initialize a Song instance."""
        self.title = title
        self.artist = artist
        self.year = year
        self.is_learned = is_learned

    def __str__(self):
        status = " (learned)" if self.is_learned else ""
        return f"{self.title} by {self.artist} ({self.year}){status}"

    def mark_learned(self):
        self.is_learned = True

    def mark_unlearned(self):
        self.is_learned = False
"""(Incomplete) Tests for SongCollection class."""
from songcollection import SongCollection
from song import Song

def run_tests():
    """Test SongCollection class."""

    # Test empty SongCollection (defaults)
    print("Test empty SongCollection:")
    song_collection = SongCollection()
    print(song_collection)
    assert song_collection.songs == []

    # Test adding a new Song
    print("\nTest adding new song:")
    test_song = Song("Test Song", "Test Artist", 2000, False)
    song_collection.add_song(test_song)
    print(song_collection)
    assert len(song_collection.songs) == 1

    # Test counting learned/unlearned songs
    print("\nTest counting songs:")
    song_collection.add_song(Song("Learned Song", "Artist", 1999, True))
    unlearned = song_collection.get_number_of_unlearned_songs()
    learned = song_collection.get_number_of_learned_songs()
    print(f"Unlearned: {unlearned}, Learned: {learned}")
    assert unlearned == 1
    assert learned == 1

    # Test sorting songs
    print("\nTest sorting - year:")
    song_collection.sort('year')
    print(song_collection)

    print("\nTest sorting - title:")
    song_collection.sort('title')
    print(song_collection)

    # Test saving and loading (you'll need to check the file manually)
    print("\nTest saving and loading:")
    song_collection.save_songs('test_songs.json')

    new_collection = SongCollection()
    new_collection.load_songs('test_songs.json')
    print(f"Loaded {len(new_collection.songs)} songs")

    print("All tests passed!")
run_tests()

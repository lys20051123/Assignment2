"""..."""
# TODO: Copy your first assignment to this file, commit, then update to use Song class
# Use SongCollection class if you want to

from song import Song
from songcollection import SongCollection

FILENAME = "songs.json"
MENU_STRING = "Menu:\nD - Display songs\nA - Add new song\nC - Complete a song\nQ - Quit"


def main():
    """Main function for song list program."""
    print("Song List 1.0 - by Liu Yangshuo")

    song_collection = SongCollection()
    song_collection.load_songs(FILENAME)
    print(f"{len(song_collection.songs)} songs loaded.")

    print(MENU_STRING)
    choice = input(">>> ").upper()
    while choice != 'Q':
        if choice == 'D':
            display_songs(song_collection)
        elif choice == 'A':
            add_song(song_collection)
        elif choice == 'C':
            complete_song(song_collection)
        else:
            print("Invalid menu choice")
        print(MENU_STRING)
        choice = input(">>> ").upper()

    song_collection.save_songs(FILENAME)
    print(f"{len(song_collection.songs)} songs saved to {FILENAME}")
    print("Make some music!")


def display_songs(song_collection):
    """Display all songs in the collection."""
    if not song_collection.songs:
        print("No songs in list.")
        return

    # Sort by year then title
    song_collection.sort('year')

    print("\nSong List:")
    for i, song in enumerate(song_collection.songs, 1):
        marker = '*' if not song.is_learned else ' '
        print(f"{i:2}. {marker}{song.title:<30} - {song.artist:<20} ({song.year})")

    learned_count = song_collection.get_number_of_learned_songs()
    unlearned_count = song_collection.get_number_of_unlearned_songs()
    print(f"{learned_count} songs learned, {unlearned_count} songs still to learn.\n")


def add_song(song_collection):
    """Add a new song to the collection."""
    print("Enter details for a new song.")
    title = get_non_empty_input("Title: ")
    artist = get_non_empty_input("Artist: ")
    year = get_positive_integer("Year: ")

    # Create new Song object and add to collection
    new_song = Song(title, artist, year, False)
    song_collection.add_song(new_song)
    print(f"{title} by {artist} ({year}) added to song list.\n")


def complete_song(song_collection):
    """Mark a song as learned."""
    # Get unlearned songs
    unlearned_songs = [song for song in song_collection.songs if not song.is_learned]

    if not unlearned_songs:
        print("No more songs to learn!")
        return

    print("Enter the number of a song to mark as learned.")

    # Sort for display
    song_collection.sort('year')

    # Display only unlearned songs with their actual position
    display_index = 1
    index_mapping = {}
    for i, song in enumerate(song_collection.songs):
        if not song.is_learned:
            print(f"{display_index:2}. {song.title} by {song.artist} ({song.year})")
            index_mapping[display_index] = i
            display_index += 1

    song_number = get_valid_song_number(len(unlearned_songs))

    # Get the actual index in the song collection
    actual_index = index_mapping[song_number]
    selected_song = song_collection.songs[actual_index]

    if selected_song.is_learned:
        print(f"You have already learned {selected_song.title}")
        return

    selected_song.mark_learned()
    print(f"{selected_song.title} by {selected_song.artist} learned\n")


def get_non_empty_input(prompt):
    """Get non-empty input from user."""
    value = input(prompt).strip()
    while not value:
        print("Input can not be blank.")
        value = input(prompt).strip()
    return value


def get_positive_integer(prompt):
    """Get positive integer from user."""
    is_valid_input = False
    while not is_valid_input:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Number must be > 0.")
            else:
                is_valid_input = True
        except ValueError:
            print("Invalid input; enter a valid number.")
    return value


def get_valid_song_number(max_songs):
    """Get valid song number from user."""
    is_valid_input = False
    while not is_valid_input:
        try:
            number = int(input(">>> "))
            if number <= 0:
                print("Number must be > 0.")
            elif number > max_songs:
                print("Invalid song number")
            else:
                is_valid_input = True
        except ValueError:
            print("Invalid input; enter a valid number.")
    return number


if __name__ == '__main__':
    main()
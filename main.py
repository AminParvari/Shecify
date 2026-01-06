from modules.song_library import song_library
from modules.create_queue import queue
from modules.history_stack import historystack
from modules.player import player

def show_menu():
    print("----- shecify music system -----")
    print(
        """1. Add Song
2. Delete Song
3. Search Song 
4. Add to Queue
5. Play Next
6. Play Previous
7. Show Playlist
8. Show Queue
9. Show History
0. Exit
"""
    )

def main():
    # Dummy object to access class methods
    library = song_library("", "", 0, 0) 
    q = queue()
    history = historystack()
    p = player(library, q, history)

    while True:
        show_menu()
        try:
            choice = int(input("Enter Your Choice: "))
        except:
            print("Please enter a number")
            continue

        if choice == 1:
            name = input("Name: ")
            artist = input("Artist: ")
            year = int(input("Year: "))
            duration = int(input("Duration(second): "))
            song = song_library(name, artist, year, duration)
            song.add_song()

        elif choice == 2:
            song_id = int(input("Enter ID: "))
            temp = song_library("", "", 0, 0)
            temp.delete_song(song_id)

        elif choice == 3:
            keyword = input("Enter keyword to search: ")
            temp = song_library("", "", 0, 0)
            temp.search_song(keyword)

        elif choice == 4:
            song_id = int(input("Song ID: "))
            q.add_to_queue(song_id)

        elif choice == 5:
            p.play_next()

        elif choice == 6:
            p.play_previous()

        elif choice == 7:
            library.show_playlist()

        elif choice == 8:
            q.show_queue()

        elif choice == 9:
            history.show_history()

        elif choice == 0:
            print("Goodbye")
            break

        else:
            print("Enter a correct number")

if __name__ == "__main__":
    main()

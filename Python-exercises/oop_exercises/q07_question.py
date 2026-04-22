"""
QUESTION 7: The DJ's Playlist

Zeynep is a weekend DJ at a local cafe. She manages her playlists on
paper but wants a digital version where she can do cool things like
combine playlists, compare them, and loop through songs.

Here's what Zeynep needs:

- A Song class with title and artist. Two songs are equal if they have
  the same title AND artist. Songs should print nicely:
    "Yıldız Tilbe - Yürü Yüreğim"
- A Playlist class with a name and a list of songs. It should support:
    - len(playlist) -> returns the number of songs
    - playlist[0] -> returns the song at index 0
    - playlist1 + playlist2 -> returns a NEW playlist that combines both
      (no duplicate songs)
    - "Yürü Yüreğim" in playlist -> returns True if any song title matches
    - for song in playlist -> iterates over all songs
    - print(playlist) -> shows the playlist name and all songs, like:
        "Cafe Vibes (3 songs):
         1. Yıldız Tilbe - Yürü Yüreğim
         2. Tarkan - Kuzu Kuzu
         3. Sezen Aksu - Hadi Bakalım"
    - playlist1 == playlist2 -> True if they have the exact same songs
      (order doesn't matter)

Create both classes with the magic methods described above.

Test with:
    s1 = Song("Yürü Yüreğim", "Yıldız Tilbe")
    s2 = Song("Kuzu Kuzu", "Tarkan")
    s3 = Song("Hadi Bakalım", "Sezen Aksu")
    s4 = Song("Şımarık", "Tarkan")

    p1 = Playlist("Cafe Vibes", [s1, s2, s3])
    p2 = Playlist("Turkish Hits", [s2, s4])

    print(len(p1))           # 3
    print(p1[1])             # Tarkan - Kuzu Kuzu
    print("Kuzu Kuzu" in p1) # True
    print(p1)                # full playlist

    p3 = p1 + p2             # merged, no duplicates
    print(p3)

    for song in p1:
        print(song)

OOP Concepts: __len__, __getitem__, __add__, __contains__, __iter__, __eq__, __str__
"""

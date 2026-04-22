"""
SOLUTION 7: The DJ's Playlist
Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Direct dunder method implementation
# ============================================================
class SongV1:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def __str__(self):
        return f"{self.artist} - {self.title}"

    def __repr__(self):
        return f"Song('{self.title}', '{self.artist}')"

    def __eq__(self, other):
        if not isinstance(other, SongV1):
            return NotImplemented
        return self.title == other.title and self.artist == other.artist

    def __hash__(self):
        return hash((self.title, self.artist))


class PlaylistV1:
    def __init__(self, name, songs=None):
        self.name = name
        self.songs = list(songs) if songs else []

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        return self.songs[index]

    def __contains__(self, title):
        return any(song.title == title for song in self.songs)

    def __iter__(self):
        return iter(self.songs)

    def __add__(self, other):
        if not isinstance(other, PlaylistV1):
            return NotImplemented
        combined_name = f"{self.name} + {other.name}"
        seen = set()
        combined = []
        for song in self.songs + other.songs:
            if song not in seen:
                seen.add(song)
                combined.append(song)
        return PlaylistV1(combined_name, combined)

    def __eq__(self, other):
        if not isinstance(other, PlaylistV1):
            return NotImplemented
        return set(self.songs) == set(other.songs)

    def __str__(self):
        header = f"{self.name} ({len(self)} songs):"
        lines = [f"  {i}. {song}" for i, song in enumerate(self.songs, 1)]
        return header + "\n" + "\n".join(lines)


# ============================================================
# APPROACH 2: Using a helper method for deduplication + slicing support
# ============================================================
class SongV2:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def __str__(self):
        return f"{self.artist} - {self.title}"

    def __repr__(self):
        return f"Song('{self.title}', '{self.artist}')"

    def __eq__(self, other):
        if isinstance(other, str):
            return self.title == other
        if isinstance(other, SongV2):
            return self.title == other.title and self.artist == other.artist
        return NotImplemented

    def __hash__(self):
        return hash((self.title, self.artist))


class PlaylistV2:
    def __init__(self, name, songs=None):
        self.name = name
        self._songs = list(songs) if songs else []

    def add(self, song):
        if song not in self._songs:
            self._songs.append(song)

    def remove(self, song):
        self._songs.remove(song)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return PlaylistV2(f"{self.name} (slice)", self._songs[index])
        return self._songs[index]

    def __contains__(self, item):
        if isinstance(item, str):
            return any(song.title == item for song in self._songs)
        return item in self._songs

    def __iter__(self):
        return iter(self._songs)

    def __add__(self, other):
        new_playlist = PlaylistV2(f"{self.name} + {other.name}", self._songs[:])
        for song in other:
            new_playlist.add(song)
        return new_playlist

    def __eq__(self, other):
        if not isinstance(other, PlaylistV2):
            return NotImplemented
        return set(self._songs) == set(other._songs)

    def __str__(self):
        header = f"{self.name} ({len(self)} songs):"
        lines = [f"  {i}. {song}" for i, song in enumerate(self._songs, 1)]
        return header + "\n" + "\n".join(lines)


# ============================================================
# APPROACH 3: Using dataclass-style Song + reversed/bool support
# ============================================================
class SongV3:
    __slots__ = ("title", "artist")

    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def __str__(self):
        return f"{self.artist} - {self.title}"

    def __repr__(self):
        return f"Song('{self.title}', '{self.artist}')"

    def __eq__(self, other):
        if not isinstance(other, SongV3):
            return NotImplemented
        return self.title == other.title and self.artist == other.artist

    def __hash__(self):
        return hash((self.title, self.artist))


class PlaylistV3:
    def __init__(self, name, songs=None):
        self.name = name
        self._songs = list(songs) if songs else []

    def __len__(self):
        return len(self._songs)

    def __bool__(self):
        return len(self._songs) > 0

    def __getitem__(self, index):
        return self._songs[index]

    def __setitem__(self, index, song):
        self._songs[index] = song

    def __delitem__(self, index):
        del self._songs[index]

    def __contains__(self, item):
        if isinstance(item, str):
            return any(s.title == item for s in self._songs)
        return item in self._songs

    def __iter__(self):
        return iter(self._songs)

    def __reversed__(self):
        return reversed(self._songs)

    def __add__(self, other):
        if not isinstance(other, PlaylistV3):
            return NotImplemented
        seen = []
        seen_set = set()
        for song in self._songs + other._songs:
            if song not in seen_set:
                seen_set.add(song)
                seen.append(song)
        return PlaylistV3(f"{self.name} + {other.name}", seen)

    def __eq__(self, other):
        if not isinstance(other, PlaylistV3):
            return NotImplemented
        return set(self._songs) == set(other._songs)

    def __str__(self):
        header = f"{self.name} ({len(self)} songs):"
        lines = [f"  {i}. {song}" for i, song in enumerate(self._songs, 1)]
        return header + "\n" + "\n".join(lines)


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Direct Dunder Methods ===")
    s1 = SongV1("Yürü Yüreğim", "Yıldız Tilbe")
    s2 = SongV1("Kuzu Kuzu", "Tarkan")
    s3 = SongV1("Hadi Bakalım", "Sezen Aksu")
    s4 = SongV1("Şımarık", "Tarkan")

    p1 = PlaylistV1("Cafe Vibes", [s1, s2, s3])
    p2 = PlaylistV1("Turkish Hits", [s2, s4])

    print(f"Length: {len(p1)}")
    print(f"Index 1: {p1[1]}")
    print(f"'Kuzu Kuzu' in p1: {'Kuzu Kuzu' in p1}")
    print(p1)
    print()
    p3 = p1 + p2
    print(p3)

    print("\n=== Approach 2: Add/Remove + Slicing ===")
    s5 = SongV2("Yürü Yüreğim", "Yıldız Tilbe")
    s6 = SongV2("Kuzu Kuzu", "Tarkan")
    s7 = SongV2("Hadi Bakalım", "Sezen Aksu")

    p4 = PlaylistV2("My Mix", [s5, s6, s7])
    first_two = p4[0:2]
    print(f"First two: {first_two.name} -> {len(first_two)} songs")
    for song in first_two:
        print(f"  {song}")

    print("\n=== Approach 3: Full Protocol (reversed, bool, del) ===")
    s8 = SongV3("Yürü Yüreğim", "Yıldız Tilbe")
    s9 = SongV3("Kuzu Kuzu", "Tarkan")
    s10 = SongV3("Hadi Bakalım", "Sezen Aksu")

    p5 = PlaylistV3("Night Set", [s8, s9, s10])
    print(f"Bool: {bool(p5)}")
    print("Reversed:")
    for song in reversed(p5):
        print(f"  {song}")

    empty = PlaylistV3("Empty")
    print(f"Empty bool: {bool(empty)}")

class Track:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        
    
        mins, secs = duration.split(":")
        self.seconds = int(mins) * 60 + int(secs)

    @property
    def formatted_duration(self):
        mins = self.seconds // 60
        secs = self.seconds % 60
        return f"{mins}:{secs:02d}"

    def __str__(self):
        return f"{self.title} by {self.artist} [{self.formatted_duration}]"


class Playlist:
    def __init__(self, name):
        self.name = name
        self.tracks = []

    def add(self, track):
        self.tracks.append(track)

    def remove(self, track):
        if track in self.tracks:
            self.tracks.remove(track)

    def format_time(self, total_seconds):
        mins = total_seconds // 60
        secs = total_seconds % 60
        return f"{mins}:{secs:02d}"

    def total_duration(self):
        total = sum(track.seconds for track in self.tracks)
        return self.format_time(total)

    def longest_track(self):
        return max(self.tracks, key=lambda t: t.seconds)

    def shortest_track(self):
        return min(self.tracks, key=lambda t: t.seconds)

    def average_duration(self):
        avg = sum(track.seconds for track in self.tracks) // len(self.tracks)
        return self.format_time(avg)

    def tracks_under(self, seconds):
        return [track.title for track in self.tracks if track.seconds < seconds]

    def summary(self):
        print(
            f"{self.name} | {len(self.tracks)} tracks | "
            f"Total: {self.total_duration()} | "
            f"Avg: {self.average_duration()}"
        )

tracks = [
    Track("Blinding Lights", "The Weeknd", "3:20"),
    Track("Levitating", "Dua Lipa", "3:23"),
    Track("Stay", "Kid LAROI", "2:21"),
    Track("Peaches", "Justin Bieber", "3:18"),
    Track("Good 4 U", "Olivia Rodrigo", "2:58"),
]

playlist = Playlist("Evening Vibes")

for t in tracks:
    playlist.add(t)

print(str(tracks[0]))                # Blinding Lights by The Weeknd [3:20]
print(tracks[0].seconds)             # 200

print(playlist.total_duration())     # 15:20
print(playlist.longest_track())      # Levitating by Dua Lipa [3:23]
print(playlist.shortest_track())     # Stay by Kid LAROI [2:21]
print(playlist.average_duration())   # 3:04
print(playlist.tracks_under(200))    # ['Stay', 'Good 4 U']

playlist.summary()
# Evening Vibes | 5 tracks | Total: 15:20 | Avg: 3:04
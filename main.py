from src.scraper import get_playlist_data
from src.utils import total_duration, average_length, get_extremes

url = input("Enter playlist URL: ")

titles, durations = get_playlist_data(url)

# create video dicts (for extremes)
videos = [{"title": t, "duration": d} for t, d in zip(titles, durations)]

print("\n📊 Playlist Analysis\n")

print("Total Videos:", len(titles))
print("Total Duration:", total_duration(durations))
print("Average Duration:", average_length(durations))

longest, shortest = get_extremes(videos)

print("Longest Video:", longest)
print("Shortest Video:", shortest)
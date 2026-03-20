import yt_dlp

def get_playlist_data(url):
    ydl = yt_dlp.YoutubeDL({'extract_flat': True})

    titles = []
    durations = []

    with ydl:
        info = ydl.extract_info(url, download=False)

        for video in info['entries']:
          if not video:
            continue
          titles.append(video.get('title'))
          durations.append(video.get('duration'))

    return titles, durations
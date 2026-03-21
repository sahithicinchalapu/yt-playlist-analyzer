def duration_convert(durations):
    formatted = []

    for duration in durations:
        if duration is None:
            formatted.append("0:00:00")
            continue

        h = duration // 3600
        m = (duration % 3600) // 60
        s = duration % 60

        formatted.append(f"{h}:{m:02d}:{s:02d}")

    return formatted


def total_duration(durations):
    total = sum(d for d in durations if d)

    h = total // 3600
    m = (total % 3600) // 60
    s = total % 60

    return f"{h}h {m:02d}m {s:02d}s"


def total_videos(videos):
    return len(videos)


def average_length(durations):
    valid = [d for d in durations if d]

    if not valid:
        return "0h 00m 00s"

    avg = sum(valid) / len(valid)

    h = int(avg // 3600)
    m = int((avg % 3600) // 60)
    s = int(avg % 60)

    return f"{h}h {m:02d}m {s:02d}s"


def get_extremes(videos):
    valid = [v for v in videos if v.get('duration')]

    if not valid:
        return None, None

    longest = max(valid, key=lambda x: x['duration'])
    shortest = min(valid, key=lambda x: x['duration'])

    return longest['title'], shortest['title']

def estimate_watch_time(durations, speed=1.0):
    total = sum(d for d in durations if d)

    adjusted = total / speed

    h = int(adjusted // 3600)
    m = int((adjusted % 3600) // 60)
    s = int(adjusted % 60)

    return f"{h}h {m:02d}m {s:02d}s"
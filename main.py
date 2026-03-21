from flask import Flask, render_template, request
from src.scraper import get_playlist_data
from src.utils import total_duration, average_length, get_extremes, estimate_watch_time
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form["url"]

        titles, durations = get_playlist_data(url)
        videos = [{"title": t, "duration": d} for t, d in zip(titles, durations)]

        return render_template(
            "index.html",
            count=len(titles),
            total=total_duration(durations),
            avg=average_length(durations),
            longest=get_extremes(videos)[0],
            shortest=get_extremes(videos)[1],
            speed1=estimate_watch_time(durations, 1),
            speed125=estimate_watch_time(durations, 1.25),
            speed15=estimate_watch_time(durations, 1.5),
            speed175=estimate_watch_time(durations, 1.75),
            speed2=estimate_watch_time(durations, 2),
        )

    return render_template("index.html")

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
# 🎥 YouTube Playlist Analyzer

A simple and useful web app that analyzes any YouTube playlist and gives meaningful insights like total duration, average video length, and estimated watch time at different speeds.

---

## 🌐 Live Demo

👉 Add your deployed link here

---

## 🚀 Features

* 📊 Total number of videos in the playlist
* ⏱ Total duration of the playlist
* 📉 Average video length
* 🔥 Longest and shortest videos
* 🎯 Watch time estimation at:

  * 1x
  * 1.25x
  * 1.5x
  * 1.75x
  * 2x

---

## 🛠 Tech Stack

* Python
* Flask
* yt-dlp
* HTML, CSS

---

## ⚙️ How it works

* The user enters a YouTube playlist URL
* The backend uses `yt-dlp` to extract metadata
* The data is processed to compute durations and statistics
* Results are displayed in a clean UI

---

## 📦 Installation (Run Locally)

```bash
git clone https://github.com/sahithicinchalapu/yt-playlist-analyzer.git
cd yt-playlist-analyzer
pip install -r requirements.txt
python main.py
```

Then open:
http://127.0.0.1:5000

---

## 📁 Project Structure

```
YT-PLAYLIST-ANALYZER/
│
├── src/
│   ├── scraper.py
│   ├── utils.py
│
├── static/
│   ├── style.css
│
├── templates/
│   ├── index.html
│
├── main.py
├── requirements.txt
├── README.md
```

---

## 💡 Why I built this

I wanted a quick way to estimate how long a playlist (especially courses) would take to complete.
Also, to build something I use in real life.

---

## 🔮 Future Improvements

* Loading animation while fetching data
* Export results (PDF / CSV)
* Playlist topic analysis (keywords)
* Better UI/UX enhancements

---

## 🙌 Acknowledgements

* yt-dlp for reliable data extraction
* Flask for lightweight backend

---

## ⭐ If you like this project

Give it a star — it motivates me to build more 🚀

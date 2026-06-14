from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Songs dataset with working images, Spotify embed, trailers
songs = [
    {"title": "Naatu Naatu", "movie": "RRR", "mood": "energetic",
     "cover": "https://m.media-amazon.com/images/M/MV5BYzEyZGY5YjAtZDg5Mi00MjljLWFlMzEtNTc3ZjUxMzM1MDJmXkEyXkFqcGdeQXVyODAzNzAwOTU@._V1_.jpg",
     "spotify_url": "https://open.spotify.com/embed/track/4iKGu3xtvm90eBw0EIPWJP",
     "trailer": "https://www.youtube.com/watch?v=NgBoMJy386M"},

    {"title": "Kannamma", "movie": "Kaala", "mood": "sad",
     "cover": "https://mir-s3-cdn-cf.behance.net/project_modules/1400/8ed07d55063823.59758ae2d0ef7.jpg",
     "spotify_url": "https://open.spotify.com/embed/track/63cPca1CG2YaHCTQVnEIVA",
     "trailer": "https://youtu.be/ugkjeXAyrJE?si=iXFNbvjDGl-k9MM5"},

    {"title": "Pillaa Raa", "movie": "RX100", "mood": "romantic",
     "cover": "https://mir-s3-cdn-cf.behance.net/project_modules/max_1200/6f6ff7146247907.62aca9c941904.jpg",
     "spotify_url": "https://open.spotify.com/embed/track/6xSuenHgNaeQDRiHr8qKpm",
     "trailer": "https://youtu.be/IbPL4FUTvXY?si=yrRocziDCgSFCywS"},

    {"title": "Chitti", "movie": "Jathi Ratnalu", "mood": "comedy",
     "cover": "https://images.plex.tv/photo?size=medium-360&scale=2&url=https:%2F%2Fmetadata-static.plex.tv%2Fb%2Fgracenote%2Fb38e03fdb68260404e30f5dbf495bcbf.jpg",
     "spotify_url": "https://open.spotify.com/embed/track/3dUAyP58gBCiqCHCMCRnuQ",
     "trailer": "https://youtu.be/Hgc07_BX4_8?si=a-GcGsvC79VVRWWV"},

    {"title": "Oh Sita Hey Rama", "movie": "Sita Ramam", "mood": "dreamy",
     "cover": "https://wallpapercave.com/wp/wp11393569.jpg",
     "spotify_url": "https://open.spotify.com/embed/track/1hYaQRlsuEW4kMjjmjyow3",
     "trailer": "https://youtu.be/Ljk6tGZ1l3A?si=qnvZ7H-LBX9XHaDt"},

    {"title": "Butta Bomma", "movie": "Ala Vaikunthapurramuloo", "mood": "happy",
     "cover": "https://motivatevalmorgan.com/wp-content/uploads/2018/02/Ala-Vaikunthapurramuloo-Telugu-Movie-Poster.jpg",
     "spotify_url": "https://open.spotify.com/embed/track/6UnLE8pmu1IhbciV27BrL9",
     "trailer": "https://youtu.be/SkENAjfVoNI?si=G5J66cQ-i1U7qCNO"},

    {"title": "Life of Ram", "movie": "96", "mood": "motivational",
     "cover": "https://mir-s3-cdn-cf.behance.net/project_modules/max_1200/693483181365721.651b08b9a4fe8.jpg",
     "spotify_url": "https://open.spotify.com/embed/track/3e9nzIcjJwt58xb8Lt9tGa",
     "trailer": "https://youtu.be/boAAQmcgjlw?si=Gg2JNVpZ1y8wfZvJ"},

    {"title": "Inkem Inkem", "movie": "Geetha Govindam", "mood": "chill",
     "cover": "https://image.tmdb.org/t/p/original/2w4YlrPemW2uBIglh102R1w4yaP.jpg",
     "spotify_url": "https://open.spotify.com/embed/track/5YMBmxKfzxs4jwwrb8FLcy",
     "trailer": "https://youtu.be/OYK2eJ0oeg8?si=TYF1f8wIi8coyDZb"}
]

# Mood emojis
moods = {
    "happy": "😊",
    "romantic": "❤️",
    "sad": "😢",
    "energetic": "🔥",
    "comedy": "😂",
    "dreamy": "💭",
    "motivational": "💪",
    "chill": "🌙"
}

@app.route("/")
def index():
    return render_template("index.html", moods=moods)

@app.route("/recommend", methods=["POST"])
def recommend():
    mood = request.form.get("mood")
    filtered = [s for s in songs if s["mood"] == mood]
    song = random.choice(filtered) if filtered else None
    return render_template("recommend.html", song=song, mood=mood, emoji=moods[mood])

if __name__ == "__main__":
    app.run(debug=True)

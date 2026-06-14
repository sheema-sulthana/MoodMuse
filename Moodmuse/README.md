# 🌈 MoodMuse 🎶

MoodMuse is a fun and interactive mood-based music recommendation web application built with Flask.

The application allows users to select their current mood and instantly receive a personalized song recommendation along with:

🎵 Spotify Music Preview  
🎬 Movie Trailer  
🖼 Movie Poster  
😊 Mood-Based Suggestions

---

## ✨ Features

### 🎭 Mood Selection

Choose from multiple moods including:

- 😊 Happy
- ❤️ Romantic
- 😢 Sad
- 🔥 Energetic
- 😂 Comedy
- 💭 Dreamy
- 💪 Motivational
- 🌙 Chill

---

### 🎵 Smart Song Recommendations

Each mood is linked to carefully selected songs and movies.

The application automatically:

- Detects selected mood
- Filters matching songs
- Randomly recommends a suitable track

---

### 🎧 Spotify Integration

Users can instantly preview songs using embedded Spotify players.

---

### 🎬 Trailer Integration

Every recommendation includes a direct movie trailer link.

---

### 🃏 Interactive Flip Card UI

The recommendation page uses animated flip cards to create a more engaging experience.

---

## 📸 Screenshots

### Home Page

Added screenshots here:
you can check the screenshots in the folder

## 🛠️ Tech Stack

### Backend

- Python
- Flask

### Frontend

- HTML5
- CSS3
- Jinja2 Templates

### Integrations

- Spotify Embedded Player
- YouTube Trailers

---

## 📂 Project Structure

```bash
MoodMuse/
│
├── app.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   └── recommend.html
│
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/sheema-sulthana/MoodMuse.git
```
### Navigate to Project Folder

```bash
cd MoodMuse
```

### Create Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install flask
```

### Run Application

```bash
python app.py
```

---

## 🚀 Usage

1. Open the application.
2. Select your current mood.
3. Receive a personalized music recommendation.
4. Listen using Spotify.
5. Watch the corresponding movie trailer.
6. Explore different moods for new recommendations.

---

## 🎯 Supported Moods

| Mood | Emoji |
|--------|--------|
| Happy | 😊 |
| Romantic | ❤️ |
| Sad | 😢 |
| Energetic | 🔥 |
| Comedy | 😂 |
| Dreamy | 💭 |
| Motivational | 💪 |
| Chill | 🌙 |

---

## 💡 Future Enhancements

### Version 2.0

- User Login System
- AI Mood Detection
- Mood Detection from Text
- Mood Detection from Facial Expressions
- Playlist Recommendations
- Music Streaming API Integration
- Dark Mode
- Favorites System
- User Recommendation History
- Multi-language Support

---

## 🧠 How It Works

```text
User Selects Mood
        │
        ▼
Flask Receives Mood
        │
        ▼
Filter Songs Dataset
        │
        ▼
Random Recommendation
        │
        ▼
Display Song + Spotify + Trailer
```

---

## 🌟 Project Highlights

✅ Beginner Friendly

✅ Interactive UI

✅ Real-world API Integration

✅ Clean Flask Architecture

✅ Mood-Based Recommendation Logic

✅ Responsive Design

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository

2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push changes

```bash
git push origin feature-name
```

5. Open Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---
## ⭐ Show Your Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

📢 Share it with your friends

---

Made with ❤️ and Music 🎶
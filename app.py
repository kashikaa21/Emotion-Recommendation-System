from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load the trained model and vectorizer
model = joblib.load("emotion_model.joblib")
vectorizer = joblib.load("vectorizer.joblib")

# Hindi song recommendations for each emotion
music_dict = {
    "happy": [
        {"title": "Badtameez Dil - Yeh Jawaani Hai Deewani", "link": "https://www.youtube.com/watch?v=Tv1VXN9WkeI"},
        {"title": "Kar Gayi Chull - Kapoor & Sons", "link": "https://www.youtube.com/watch?v=NTTTh-hVYhM"}
    ],
    "sad": [
        {"title": "Channa Mereya - Ae Dil Hai Mushkil", "link": "https://www.youtube.com/watch?v=284Ov7ysmfA"},
        {"title": "Tujhe Kitna Chahne Lage - Kabir Singh", "link": "https://www.youtube.com/watch?v=02T_rJ7hTZo"}
    ],
    "angry": [
        {"title": "Jai Jai Shivshankar - War", "link": "https://www.youtube.com/watch?v=CDJXhxP2T1w"},
        {"title": "Malang - Title Track", "link": "https://www.youtube.com/watch?v=egq7d7ZnHQA"}
    ],
    "excited": [
        {"title": "Gallan Goodiyaan - Dil Dhadakne Do", "link": "https://www.youtube.com/watch?v=6Q46cV0GzK4"},
        {"title": "Zinda - Bhaag Milkha Bhaag", "link": "https://www.youtube.com/watch?v=LrGgRj0b3s0"}
    ]
}

@app.route('/', methods=['GET', 'POST'])
def home():
    emotion = None
    songs = []
    if request.method == 'POST':
        text = request.form['text']
        text_vec = vectorizer.transform([text])
        emotion = model.predict(text_vec)[0].strip().lower()  # normalize emotion

        # Get songs based on predicted emotion
        songs = music_dict.get(emotion, [])

    return render_template('index.html', emotion=emotion, songs=songs)

if __name__ == "__main__":
    app.run(debug=True)

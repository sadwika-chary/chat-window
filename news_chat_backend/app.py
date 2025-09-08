from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

NEWS_API_KEY = "ec659086a9dc424a988f5f633ffa959c"

@app.route("/get_news", methods=["POST"])
def get_news():
    data = request.get_json()
    query = data.get("message", "")

    url = f"https://newsapi.org/v2/everything?q={query}&sortBy=publishedAt&apiKey={NEWS_API_KEY}"

    response = requests.get(url)
    news_data = response.json()

    articles = news_data.get("articles", [])
    top_articles = articles[:5]

    reply = "Here are the latest news:\n"
    for i, article in enumerate(top_articles):
        title = article.get("title", "No title")
        url = article.get("url", "")
        reply += f"{i+1}. {title}\n{url}\n\n"

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

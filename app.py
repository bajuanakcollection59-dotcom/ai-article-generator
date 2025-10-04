from flask import Flask, render_template, request
import openai
import os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    article = ""
    if request.method == "POST":
        topic = request.form["topic"]
        style = request.form["style"]
        prompt = f"Buat artikel SEO tentang '{topic}' dengan gaya '{style}'. Sertakan heading dan paragraf yang terstruktur."

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1000
        )
        article = response.choices[0].message.content
    return render_template("index.html", article=article)
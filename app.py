from flask import Flask, render_template, request, jsonify
from summarizer import generate_summary

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/summarize", methods=["POST"])
def summarize():
    data = request.get_json()
    text = data.get("text", "")
    length = data.get("length", "medium")  # Default is medium
    summary = generate_summary(text, length)
    return jsonify({"summary": summary})

if __name__ == "__main__":
    app.run(debug=True)

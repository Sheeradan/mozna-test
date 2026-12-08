import json
from flask import Flask, render_template, request, Response
from search import fetch_raw, parse_results

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    query = request.form["query"]
    results = parse_results(fetch_raw(query))
    data = json.dumps(results, ensure_ascii=False, indent=2)
    return Response(
        data,
        mimetype="application/json",
        headers={"Content-Disposition": "attachment; filename=results.json"},
    )
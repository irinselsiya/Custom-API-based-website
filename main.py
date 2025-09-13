from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_URL = "https://api.openbrewerydb.org/v1/breweries"

@app.route("/", methods=["GET", "POST"])
def home():
    breweries = []
    city = None
    if request.method == "POST":
        city = request.form.get("city")
        if city:
            response = requests.get(API_URL, params={"by_city": city, "per_page": 10})
            if response.status_code == 200:
                breweries = response.json()
    return render_template("index.html", breweries=breweries, city=city)

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request, redirect
from dotenv import load_dotenv
from scraper import fetch_case_data
from database import log_query
import os

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv("cb22de83fef6d789d7995074bd076df2")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        case_type = request.form["case_type"]
        case_number = request.form["case_number"]
        filing_year = request.form["filing_year"]

        try:
            result = fetch_case_data(case_type, case_number, filing_year)
            log_query(case_type, case_number, filing_year, result["raw_html"])
            return render_template("result.html", data=result)
        except Exception as e:
            return render_template("index.html", error=str(e))
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)

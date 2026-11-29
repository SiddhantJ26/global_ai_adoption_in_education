from flask import Flask, render_template

app = Flask(__name__)

# Tableau Public workbook (from your published dashboard links)
BASE = "https://public.tableau.com/views/GlobalAIAdoptioninEducation_17958758698150"
OPTIONS = "?:showVizHome=no&:embed=true"

VIZ = {
    "overview": f"{BASE}/GlobalOverview{OPTIONS}",
    "usage": f"{BASE}/UsageAnalysis{OPTIONS}",
    # Story link from Tableau Public (Share > Copy Link)
    "story": "https://public.tableau.com/shared/8YXRQ4BZG?:showVizHome=no&:embed=true",
}


@app.route("/")
def home():
    return render_template("index.html", viz=VIZ)


if __name__ == "__main__":
    app.run(debug=True)
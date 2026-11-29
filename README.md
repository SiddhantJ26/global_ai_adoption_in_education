# Global AI Adoption in Education: A Comprehensive Global Performance Intelligence Report

An interactive Tableau analytics project, delivered through a Flask web page, that shows how AI is being adopted in education across 10 countries and 6 regions from 2015 to 2026.

**Live app:** https://sushant2727.pythonanywhere.com

**Demo video:** https://drive.google.com/file/d/1cPVyDXtF36XeVOVAoVOGR-bGp9lDJuBT/view?usp=sharing

## Project Overview
AI use in education is growing quickly, but it is hard to see how it is used, how evenly it is spread, and where gaps exist. This project turns the Global AI in Education dataset into dashboards and a data story for three users:
- an educational technology director comparing adoption across regions,
- an EdTech product manager studying tool competition and trends,
- an AI-in-education researcher looking for patterns in global adoption.

## Dataset
- 1,360 monthly records, 16 fields, 10 countries, 6 regions (January 2015 to April 2026)
- No missing values or duplicates; "None" in `government_ai_policy` means no policy and is kept as a valid category
- Source: https://drive.google.com/file/d/1m-BpmDp9oWII4NeIzuKlg__axJZZJTuW/view

## What Was Built
- **9 visualizations:** KPI cards, world map, daily usage by country, student vs teacher usage, AI tool share, adoption trend (2015 to 2026), rural vs urban usage, adoption by region, adoption level breakdown
- **2 dashboards** with Region, Year, AI Tool, and Country filters
- **A 7-scene Tableau Story** ending with conclusions and recommendations
- **A Flask web page** that embeds the dashboards and story

## Tableau Public Links
- Dashboard 1 (Global Overview): https://public.tableau.com/views/GlobalAIAdoptioninEducation_17958758698150/GlobalOverview
- Dashboard 2 (AI Usage Analysis): https://public.tableau.com/views/GlobalAIAdoptioninEducation_17958758698150/UsageAnalysis
- Story: https://public.tableau.com/shared/8YXRQ4BZG

## Key Findings
- About 31% of students, 30% of teachers, and 29% of schools use AI, with about 33 minutes of daily use.
- School adoption grew from 3.4% (2015) to 59.3% (early 2026).
- Adoption is almost identical across regions (29.25% to 29.63%).
- Students use AI slightly more than teachers in all 10 countries.
- Urban usage (63.6%) is ahead of rural usage (50.6%) by about 12 to 13 points since 2017.
- ChatGPT leads tool share (26.7%), but all four tools are within 3 points.
- Half of the records (680 of 1,360) are still at Low adoption.

## Run Locally
1. Clone the repository and open the folder.
2. Create and activate a virtual environment:
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
3. Install the requirements: `pip install -r requirements.txt`
4. Start the app: `python scripts/app.py`
5. Open http://127.0.0.1:5000

## Project Structure
- `books/`: Tableau workbook (.twb) with the visualizations, dashboards, and story
- `dataset/`: Global AI in Education dataset (CSV)
- `docs/Phases/`: project documentation for each phase (ideation, requirements, design, planning, development, performance testing, final report, demonstration)
- `scripts/`: Flask application
  - `app.py`: Flask app with the Tableau Public links
  - `templates/index.html`: page layout with the embedded dashboards and story
  - `static/style.css`: page styling

## Tools
Tableau Public, Python, Flask, HTML/CSS, PythonAnywhere (hosting)

## Limitations and Future Scope
- Only 10 countries; 2026 covers January to April only; the dashboards show patterns, not causes.
- Next steps: policy analysis, internet penetration and education index correlations, gender gap analysis, forecasting, and more data.

## Author
Siddhant Jadhav

System monitoring dashboard tracks live computer resource usage using Python and Flask.

What it does
This project monitors CPU, memory, and disk usage in real time. It saves metrics to an SQLite database and shows them on a web page with charts and tables.

How it works
A Python script collects system stats using the psutil library every few seconds. Flask serves these metrics to a frontend dashboard built with Chart.js. Users can view live stats and past data records easily.

Tech stack
- Python
- Flask
- SQLite
- Chart.js
- Matplotlib
- psutil

How to run it
1. Clone the repository.
2. Create and activate a virtual environment.
3. Install the dependencies from requirements.txt.
4. Run the metric collection script.
5. Start the Flask application and open your browser.

Dashboard Preview
![Dashboard Preview](images/dashboard_preview.png)

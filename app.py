from flask import Flask, render_template, request, redirect
import csv
import os

app = Flask(__name__)

GOAL = 500

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "runs.csv")


def load_runs():
    runs = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, newline="") as file:
            reader = csv.reader(file)
            next(reader, None)
            for row in reader:
                date, distance = row
                runs.append((date, float(distance)))
    return runs


def save_run(date, distance):
    file_exists = os.path.exists(DATA_FILE)
    with open(DATA_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Date", "Distance"])
        writer.writerow([date, distance])


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        date = request.form["date"]
        distance = float(request.form["distance"])
        save_run(date, distance)
        return redirect("/")

    runs = load_runs()
    total = sum(distance for _, distance in runs)
    progress = round((total / GOAL) * 100, 2)
    remaining = max(GOAL - total, 0)

    return render_template("index.html",
                           runs=runs,
                           total=total,
                           progress=progress,
                           remaining=remaining,
                           goal=GOAL)


if __name__ == "__main__":
    app.run(debug=True)

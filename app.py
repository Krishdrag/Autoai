from flask import Flask, render_template, request, send_file
import os
import csv
import json

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FILE = "output.json"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def clean_key(key):
    return key.strip().lower().replace(" ", "_")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files.get("file")

        if not file:
            return "No file uploaded", 400

        filename = file.filename
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        if filename.endswith(".csv"):
            with open(filepath, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                data = []

                for row in reader:
                    cleaned_row = {
                        clean_key(k): v.strip() for k, v in row.items()
                    }
                    data.append(cleaned_row)

            # ✅ Save JSON
            with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
                json.dump(data, out, indent=2)

            return render_template("index.html", show_download=True)

        return "Unsupported file type"

    return render_template("index.html", show_download=False)

@app.route("/download")
def download():
    return send_file(OUTPUT_FILE, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)

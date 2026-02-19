from flask import Flask, render_template_string, request
from datetime import datetime
import re

app = Flask(__name__)

# HTML template for input & output
template = """
<!DOCTYPE html>
<html>
<head>
    <title>Age Calculator</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f0f4f8; text-align: center; padding: 50px; }
        input[type=date], input[type=submit] { padding: 10px; font-size: 16px; margin: 10px; }
        .output { margin-top: 20px; font-size: 20px; color: #e75480; }
    </style>
</head>
<body>
    <h1>🧮 Age Calculator</h1>
    <form method="post">
        <label>Enter your date of birth:</label><br>
        <input type="date" name="dob" required><br>
        <input type="submit" value="Calculate Age">
    </form>
    {% if age %}
    <div class="output">
        Your Age: {{ age.years }} years, {{ age.months }} months, {{ age.days }} days
    </div>
    {% elif error %}
    <div class="output" style="color:red;">
        {{ error }}
    </div>
    {% endif %}
</body>
</html>
"""

# Function to calculate exact age
def calculate_age(dob):
    today = datetime.today()
    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    if days < 0:
        months -= 1
        days += (datetime(today.year, today.month, 1) - datetime(today.year, today.month-1, 1)).days
    if months < 0:
        years -= 1
        months += 12

    return {"years": years, "months": months, "days": days}

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        dob_str = request.form.get("dob")
        try:
            dob = datetime.strptime(dob_str, "%Y-%m-%d")
            if dob > datetime.today():
                return render_template_string(template, error="❌ Date cannot be in the future!")
            age = calculate_age(dob)
            return render_template_string(template, age=age)
        except ValueError:
            return render_template_string(template, error="❌ Invalid date format!")
    return render_template_string(template)

if __name__ == "__main__":
    app.run(debug=True)

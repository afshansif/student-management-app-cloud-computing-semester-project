from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = [
    {"name": "Ali Khan", "roll": "BSCS-01"},
    {"name": "Sara Ahmed", "roll": "BSSE-02"},
]


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        roll = request.form.get("roll", "").strip()
        if name and roll:
            students.append({"name": name, "roll": roll})
        return redirect("/")
    return render_template("index.html", students=students)


if __name__ == "__main__":
    app.run(debug=True)
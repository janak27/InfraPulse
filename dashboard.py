from datetime import datetime

from flask import Flask, render_template, request

from diagnostics.diagnose import run_diagnostics

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    host = ""

    timestamp = None

    if request.method == "POST":

        host = request.form["host"].strip()

        result = run_diagnostics(host)

        timestamp = datetime.now().strftime(
            "%d %b %Y %H:%M:%S"
        )

    return render_template(

        "index.html",

        result=result,

        host=host,

        timestamp=timestamp
    )


if __name__ == "__main__":

    app.run(
        debug=True
    )
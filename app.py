from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():

    df = pd.read_csv("crypto_data.csv")
    total_rows = len(df)

    crypto = df.to_dict(orient="records")

    return render_template(
        "index.html",
        crypto=crypto,
        total_rows=total_rows
    )

if __name__ == "__main__":
    app.run(debug=True)
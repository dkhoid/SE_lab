from flask import Flask, render_template


app = Flask(__name__)

@app.route('/')
def run():
    return render_template('index.html',msg="GGGG")


if __name__ =="__main__":
    app.run()
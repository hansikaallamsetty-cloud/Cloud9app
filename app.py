from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "<center><big>Qs_Flaskapp</big></center>"

if __name__ == '__main__':
    app.run(debug=True)

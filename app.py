from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Git - based source code management updated!"

if __name__ == '__main__':
    app.run(debug=True)

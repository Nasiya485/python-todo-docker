from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return '<h1>Todo App is Working!</h1><p>If you see this, the server is running.</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5005, debug=False)

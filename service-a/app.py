from flask import Flask
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return f"Hello from Service A - Version 1.1! Updated at {datetime.datetime.now()}"

@app.route('/health')
def health():
    return {"status": "healthy", "version": "1.1"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
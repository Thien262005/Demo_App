from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return '<h1>Hệ thống Demo đang chạy trên Docker Container!</h1><p>Phát triển bởi Đức Thiện.</p>'

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
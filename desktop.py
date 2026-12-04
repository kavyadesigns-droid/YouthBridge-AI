import webview
from threading import Thread
from app import app

def start_flask():
    app.run(port=5000, debug=False, use_reloader=False)

Thread(target=start_flask, daemon=True).start()

webview.create_window(
    "YouthBridge AI - Career Guidance",
    "http://127.0.0.1:5000",
    width=1200,
    height=800
)

webview.start()
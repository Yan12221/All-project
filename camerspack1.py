import cv2
from flask import Flask, Response, render_template_string

app = Flask(__name__)
camera = None

def gen_frames():
    global camera
    if camera is None:
        camera = cv2.VideoCapture(0)
    while True:
        success, frame = camera.read()
        if not success:
            break
        else:
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    return render_template_string('''
    <html>
    <head><title>Камера на Flask</title></head>
    <body>
        <h1>Видео с камеры</h1>
        <img src="{{ url_for('video_feed') }}" width="640" height="480">
    </body>
    </html>
    ''')

@app.route('/video_feed')
def video_feed():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if name == '__main__':
    app.run(debug=True)
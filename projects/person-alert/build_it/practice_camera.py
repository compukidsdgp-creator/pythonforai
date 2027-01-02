"""No old phone at hand? This program plays one: it sends door.mp4 through your network in the same way as the app IP Webcam.
  python practice_camera.py     then, in a second terminal, my_guard.py with Camera("http://127.0.0.1:8080/video")
Only this computer can see it. Stop: Ctrl + C"""
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import cv2

from camera import Camera


class Phone(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/video":
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=picture")
        self.end_headers()
        camera = Camera("door.mp4")
        try:
            while True:
                jpg = cv2.imencode(".jpg", camera.read())[1].tobytes()
                self.wfile.write(b"--picture\r\nContent-Type: image/jpeg\r\nContent-Length: %d\r\n\r\n" % len(jpg) + jpg + b"\r\n")
        except OSError:                                                      # the guard has stopped
            pass

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8080), Phone)
    server.daemon_threads = True
    print("The practice camera is on:  http://127.0.0.1:8080/video     Stop: Ctrl + C", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass

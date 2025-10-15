import os
import time
import json
import socket
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from utils.encryption import encrypt_log

LOG_DIR = "/var/log/"
SERVER_IP = "127.0.0.1"
SERVER_PORT = 5050

class LogHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory:
            return
        try:
            with open(event.src_path, 'r') as file:
                lines = file.readlines()[-10:]  # only last 10 lines
                for line in lines:
                    data = {
                        "source": event.src_path,
                        "timestamp": time.time(),
                        "log": line.strip()
                    }
                    send_to_server(data)
        except Exception as e:
            print("Error reading log:", e)

def send_to_server(data):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((SERVER_IP, SERVER_PORT))
        encrypted = encrypt_log(json.dumps(data))
        sock.sendall(encrypted.encode())
        sock.close()
    except Exception as e:
        print("Failed to send:", e)

if __name__ == "__main__":
    observer = Observer()
    event_handler = LogHandler()
    observer.schedule(event_handler, LOG_DIR, recursive=True)
    observer.start()
    print("Agent started... watching logs")
    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

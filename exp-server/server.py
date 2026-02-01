#!/usr/bin/env python3
"""Simple TCP server that replies HELLO to any connection.

Usage:
  python3 server.py

Then from another machine/container:
  nc <host> 8080
Should receive: HELLO
"""
import socket
import sys

HOST = "0.0.0.0"
PORT = 8082

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f"Listening on {HOST}:{PORT}")
        try:
            while True:
                conn, addr = s.accept()
                with conn:
                    print(f"Connection from {addr}")
                    try:
                        conn.sendall(b"HELLO\n")
                    except BrokenPipeError:
                        pass
        except KeyboardInterrupt:
            print("Shutting down")

if __name__ == "__main__":
    main()


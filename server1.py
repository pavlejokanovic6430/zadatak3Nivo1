'''
1. Server2 šalje Serveru1 vreme poslednje izmene svog data.txt.
Server1 proverava da li je njegov fajl noviji.
Ako jeste, ispisuje poruku: „Server1 ima noviju verziju“.
Ako nije, ispisuje „Server2 ima noviju verziju“
 ili „Fajlovi su sinhronizovani“ ako je vreme isto.
'''

IP = '127.0.0.1'
PORT = 5001

import socket
import os

def izmenaFajla(folder):
    file_path = os.path.join(folder, "data.txt")
    return os.path.getmtime(file_path)


if __name__ == '__main__':
    socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    socket.bind((IP, PORT))
    socket.listen()

    conn, addr = socket.accept()

    data = conn.recv(1024).decode()



    if float(data) == izmenaFajla("server1"):
        print("fajlovi su sinhronizovani")
    elif float(data) > izmenaFajla("server1"):
        print("server2 ima noviju verziju")
    else:
        print("server1 ima noviju verziju")





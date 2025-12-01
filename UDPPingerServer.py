# UDPPingerServer.py
# Server ini mensimulasikan packet loss dan delay

import random
from socket import *
import time # <<< KOREKSI: Modul time ditambahkan
import sys

# Server berjalan di port 12000
serverPort = 12000
# Buat socket UDP
serverSocket = socket(AF_INET, SOCK_DGRAM)
# Bind socket ke port
serverSocket.bind(('', serverPort))

print(f"UDP Pinger Server berjalan di port {serverPort}...")

while True:
    # Hasilkan angka acak antara 0 hingga 10
    rand = random.randint(0, 10)
    
    try:
        # Terima pesan (buffer size 1024)
        message, address = serverSocket.recvfrom(1024)
    except Exception as e:
        print(f"Error menerima paket: {e}")
        continue
    
    # Uppercase pesan yang diterima
    message = message.decode().upper()
    
    # Jika rand < 3, kita asumsikan paket hilang (30% loss)
    if rand < 3:
        print(f"Server menerima: {message} dari {address} (Paket Hilang)")
        continue
    
    # Jika rand < 7, server menunggu (delay) selama 50 hingga 100 milidetik
    if rand < 7:
        time.sleep(0.05 + random.random() * 0.05)
        
    # Jika paket tidak hilang, kirim balasan (echo) ke klien
    serverSocket.sendto(message.encode(), address)
    print(f"Server menerima dan membalas: {message} dari {address}")
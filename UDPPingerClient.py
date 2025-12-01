# UDPPingerClient.py - Koreksi Final untuk Assignment 2

from socket import *
import time
import sys

serverName = '127.0.0.1' 
serverPort = 12000 
TIMEOUT = 1 
total_ping = 10

clientSocket = socket(AF_INET, SOCK_DGRAM)
clientSocket.settimeout(TIMEOUT)

rtt_list = []
paket_hilang = 0

print(f"Mengirim {total_ping} ping ke {serverName}:{serverPort} (Timeout: {TIMEOUT}s)")

for sequence_number in range(1, total_ping + 1):
    time_sent = time.time()
    message = f"PING {sequence_number} {time.strftime('%Y-%m-%d %H:%M:%S')}" 
    
    try:
        clientSocket.sendto(message.encode(), (serverName, serverPort))
        
        modifiedMessage, serverAddress = clientSocket.recvfrom(1024)
        time_received = time.time()
        
        rtt = (time_received - time_sent) * 1000
        rtt_list.append(rtt)
        
        print(f"Ping {sequence_number}: RTT = {rtt:.2f} ms")
        
    except timeout:
        paket_hilang += 1
        print(f"Ping {sequence_number}: Request timed out")
    except Exception as e:
        # Menangani error koneksi (10054), tetapi TIDAK MENGHENTIKAN LOOP
        print(f"Ping {sequence_number}: Error non-timeout terjadi ({e}). Mencoba ping berikutnya...")
        paket_hilang += 1
        # Lanjut ke iterasi berikutnya (tanpa break)
        continue 

# Tampilkan Statistik Akhir
print("\n--- Statistik Ping Akhir ---")
print(f"Total paket dikirim: {total_ping}")
# ... (lanjutan perhitungan statistik sama)
clientSocket.close()
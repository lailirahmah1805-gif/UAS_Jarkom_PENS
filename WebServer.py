# WebServer.py - Kode Final Tugas 1.b (Multithreaded Server) di Port 9000

from socket import *
import sys
import threading # <<< Modul WAJIB untuk Multithreading

# --- FUNGSI PENANGANAN KLIEN (HandleClient) ---
# Fungsi ini dijalankan di thread terpisah untuk setiap klien
def handle_client(connectionSocket):
    
    try:
        # Menerima Permintaan HTTP
        message = connectionSocket.recv(1024).decode()
        
        if not message.strip():
            return

        # Mendapatkan nama file yang diminta
        filename = message.split()[1] 
        
        # Membuka file (filename[1:] menghilangkan karakter '/')
        f = open(filename[1:])
        outputdata = f.read()
        
        # 1. Mengirim Header 200 OK
        connectionSocket.send("HTTP/1.1 200 OK\r\n".encode())
        connectionSocket.send("Content-Type: text/html\r\n\r\n".encode())
        
        # 2. Mengirim Konten File
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
            
        connectionSocket.send("\r\n".encode())

    except IOError:
        # Mengirim Header 404 Not Found
        print(f"File {filename} tidak ditemukan. Mengirim 404.")
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n\r\n".encode())
        connectionSocket.send("<html><body><h1>404 Not Found</h1>Permintaan file tidak ditemukan.</body></html>\r\n".encode())
    
    except Exception as e:
        print(f"Error saat memproses permintaan: {e}")
        
    finally:
        # Menutup koneksi TCP (wajib di setiap thread)
        connectionSocket.close()
        print(f"Thread selesai, koneksi ditutup.")


# --- KODE UTAMA (THREAD UTAMA) ---
try:
    serverSocket = socket(AF_INET, SOCK_STREAM)
    serverPort = 9000 # PORT DIATUR KE 9000
    
    serverSocket.bind(('', serverPort))
    serverSocket.listen(5) # Mulai mendengarkan koneksi
    print(f"Socket berhasil di-bind dan mendengarkan di port {serverPort}.")

except Exception as e:
    print(f"FATAL ERROR: Gagal inisialisasi socket! ({e})")
    sys.exit() 


while True:
    print('\nReady to serve, waiting for clients (Multithreaded)...')
    
    # Menerima koneksi baru
    connectionSocket, addr = serverSocket.accept()
    
    print(f"Koneksi dari {addr[0]}:{addr[1]} diterima.")
    
    # Membuat dan memulai thread baru untuk memproses permintaan
    client_thread = threading.Thread(target=handle_client, args=(connectionSocket,))
    client_thread.start()
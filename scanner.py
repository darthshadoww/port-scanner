import socket
import sys
import threading
from datetime import datetime

def scan_port(ip, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1) 
        result = s.connect_ex((ip, port))
        if result == 0:
            print(f"[+] Port {port} is OPEN")
        s.close()
    except Exception:
        pass

def main():
    print("-" * 50)
    print("Python Port Scanner")
    print("-" * 50)

    target = input("Enter target IP to scan (e.g., 127.0.0.1): ")
    
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("\n[!] Error: Hostname could not be resolved.")
        sys.exit()

    print(f"\nScanning started on: {target_ip}")
    print(f"Time started: {str(datetime.now())}\n")

    try:
        threads = []
        # Scanning the first 1024 well-known ports
        for port in range(1, 1025):
            t = threading.Thread(target=scan_port, args=(target_ip, port))
            threads.append(t)
            t.start()
            
        for t in threads:
            t.join()
            
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")
        sys.exit()

    print("\nScanning completed.")

if __name__ == "__main__":
    main()
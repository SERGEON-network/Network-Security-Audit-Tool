# NetSecAudit - Network Security Audit Tool
# Author: Yenuka Ranathunga
# GitHub: https://github.com/DARKALFAXTEAM

import socket
import subprocess
import platform
import threading
from datetime import datetime

# ---------- Utility Functions ----------

def scan_port(host, port):
    """Check if a port is open on the host."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        sock.close()
        if result == 0:
            print(f"[OPEN] Port {port} is open on {host}")
        return result == 0
    except Exception as e:
        return False

def ping_host(host):
    """Ping a host to check if it's alive."""
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "1", host]
    return subprocess.call(command, stdout=subprocess.DEVNULL) == 0

# ---------- Feature Functions ----------

def port_scanner():
    host = input("Enter target IP or hostname: ")
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))

    print(f"\nScanning {host} from port {start_port} to {end_port}...\n")
    open_ports = []

    threads = []

    def scan_thread(port):
        if scan_port(host, port):
            open_ports.append(port)

    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_thread, args=(port,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("\n--- Scan Complete ---")
    if open_ports:
        print(f"Open ports on {host}: {open_ports}")
    else:
        print(f"No open ports found on {host}.")

def ping_sweep():
    subnet = input("Enter subnet (e.g., 192.168.1.): ")
    active_hosts = []

    print(f"\nPerforming ping sweep on {subnet}0/24...\n")

    def ping_thread(ip):
        if ping_host(ip):
            print(f"[ALIVE] {ip}")
            active_hosts.append(ip)

    threads = []
    for i in range(1, 255):
        ip = f"{subnet}{i}"
        t = threading.Thread(target=ping_thread, args=(ip,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("\n--- Ping Sweep Complete ---")
    if active_hosts:
        print(f"Active hosts: {active_hosts}")
    else:
        print("No active hosts found.")

def service_detection():
    print("\n[Placeholder] Service Detection feature coming soon!\n")

def vulnerability_check():
    print("\n[Placeholder] Vulnerability Check feature coming soon!\n")

def generate_report():
    print("\n[Placeholder] Report generation feature coming soon!\n")

# ---------- Main CLI Menu ----------

def main_menu():
    while True:
        print("\n=== NetSecAudit - Network Security Audit Tool ===")
        print("1. Port Scanner")
        print("2. Ping Sweep")
        print("3. Service Detection")
        print("4. Vulnerability Check")
        print("5. Generate Report")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            port_scanner()
        elif choice == "2":
            ping_sweep()
        elif choice == "3":
            service_detection()
        elif choice == "4":
            vulnerability_check()
        elif choice == "5":
            generate_report()
        elif choice == "6":
            print("Exiting NetSecAudit. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

# ---------- Entry Point ----------

if __name__ == "__main__":
    main_menu()

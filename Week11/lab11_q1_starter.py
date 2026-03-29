# ============================================================
#  WEEK 11 LAB — Q1: PORT SCANNER CLASS
#  COMP2152 — Hayden Markusich
# ============================================================
#
#  You already know how to scan ports from Assignment 2.
#  Now you'll wrap that same logic inside a CLASS.
#  The scanning code doesn't change — just the organization.
#
# ============================================================

import socket

class PortScanner:
    def __init__(self, target):
        self.target = target
        self.open_ports = []

    def scan_port(self, port):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)

            result = sock.connect_ex((self.target, port))

            if result == 0:
                print(f"  Port {port}: OPEN")
                self.open_ports.append(port)
                return True
            else:
                return False

        finally:
            sock.close()

    def scan_range(self, start_port, end_port):
        for port in range(start_port, end_port + 1):
            self.scan_port(port)

    def display_results(self):
        print(f"\nResults for {self.target}:")
        if not self.open_ports:
            print("  No open ports found.")
        else:
            for port in self.open_ports:
                print(f"  Port {port}")


if __name__ == "__main__":
    target = "127.0.0.1"
    scanner = PortScanner(target)

    print(f"Scanning {target}...\n")

    scanner.scan_range(75, 85)
    scanner.display_results()
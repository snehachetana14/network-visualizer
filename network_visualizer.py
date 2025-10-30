import psutil
import socket
from prettytable import PrettyTable
from colorama import Fore, Style, init
import time

init()  # enable color on Windows

def is_private_ip(ip):
    private_ranges = [
        ("10.",),
        ("172.",),
        ("192.168.",),
        ("127.",)
    ]
    return ip.startswith(tuple([p[0] for p in private_ranges]))

def show_connections():
    table = PrettyTable(["Process", "Local Address", "Remote Address", "State"])
    
    for conn in psutil.net_connections(kind='inet'):
        try:
            proc = psutil.Process(conn.pid).name() if conn.pid else "System"
        except:
            proc = "Unknown"

        if conn.laddr:
            local = f"{conn.laddr.ip}:{conn.laddr.port}"
        else:
            local = "N/A"

        if conn.raddr:
            remote = f"{conn.raddr.ip}:{conn.raddr.port}"
        else:
            remote = "N/A"

        state = conn.status

        # COLOR LOGIC
        if remote == "N/A":
            color = Fore.YELLOW  # listening / waiting
        elif is_private_ip(conn.raddr.ip):
            color = Fore.GREEN  # safe internal network
        else:
            color = Fore.RED  # external / potentially suspicious

        table.add_row([
            color + proc + Style.RESET_ALL,
            color + local + Style.RESET_ALL,
            color + remote + Style.RESET_ALL,
            color + state + Style.RESET_ALL
        ])

    print(table)

def show_data_usage():
    net = psutil.net_io_counters()
    print(f"Bytes Sent: {net.bytes_sent / (1024*1024):.2f} MB")
    print(f"Bytes Received: {net.bytes_recv / (1024*1024):.2f} MB")

while True:
    print("\n=== Active Network Connections ===")
    show_connections()
    print("\n=== Network I/O Statistics ===")
    show_data_usage()
    time.sleep(3)

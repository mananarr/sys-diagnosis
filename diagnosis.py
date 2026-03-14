#!/usr/bin/env python3
"""
J.A.R.V.I.S. - Just A Rather Very Intelligent System (Diagnostic CLI)
A cross-platform system health check tool for IT Support.
"""

import os
import sys
import platform
import subprocess
import time

# Attempt to import psutil. If not installed, provide a friendly error message.
try:
    import psutil
except ImportError:
    print("\n[!] ERROR: The 'psutil' library is not installed.")
    print("Please install it by running: pip install psutil")
    sys.exit(1)

# Enable ANSI escape sequences on Windows 10+
if platform.system() == "Windows":
    os.system("")

# ANSI Color Codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_banner():
    """Prints the CLI banner."""
    banner = f"""{Colors.OKCYAN}{Colors.BOLD}
      _    _    ___ __   __ ___  ___ 
     | |  / \\  | _ \\\\ \\ / /|_ _|/ __|
  _  | | / _ \\ |   / \\ V /  | | \\__ \\
 | |_| |/_/ \\_\\|_|_\\  \\_/  |___||___/
  \\___/                              
    {Colors.ENDC}
    {Colors.BOLD}System Diagnostic Protocol Initiated...{Colors.ENDC}
    """
    print(banner)

def get_size(bytes_val, suffix="B"):
    """Scales bytes to its proper format (e.g., MB, GB, TB)."""
    factor = 1024
    for unit in ["", "K", "M", "G", "T", "P"]:
        if bytes_val < factor:
            return f"{bytes_val:.2f}{unit}{suffix}"
        bytes_val /= factor

def check_system_info():
    """Gathers basic OS and hardware information."""
    print(f"{Colors.HEADER}--- System Information ---{Colors.ENDC}")
    uname = platform.uname()
    print(f"OS:         {uname.system} {uname.release}")
    print(f"Node Name:  {uname.node}")
    print(f"Version:    {uname.version}")
    print(f"Machine:    {uname.machine}")
    print(f"Processor:  {uname.processor}")
    
    # Boot time
    boot_time_timestamp = psutil.boot_time()
    bt = time.localtime(boot_time_timestamp)
    print(f"Boot Time:  {bt.tm_year}/{bt.tm_mon}/{bt.tm_mday} {bt.tm_hour}:{bt.tm_min}:{bt.tm_sec}\n")

def check_cpu():
    """Checks CPU usage and core count."""
    print(f"{Colors.HEADER}--- CPU Status ---{Colors.ENDC}")
    print(f"Physical Cores: {psutil.cpu_count(logical=False)}")
    print(f"Total Cores:    {psutil.cpu_count(logical=True)}")
    
    cpu_usage = psutil.cpu_percent(interval=1)
    status_color = Colors.OKGREEN if cpu_usage < 75 else Colors.WARNING if cpu_usage < 90 else Colors.FAIL
    print(f"CPU Usage:      {status_color}{cpu_usage}%{Colors.ENDC}\n")

def check_memory():
    """Checks RAM usage."""
    print(f"{Colors.HEADER}--- Memory Status ---{Colors.ENDC}")
    svmem = psutil.virtual_memory()
    print(f"Total:      {get_size(svmem.total)}")
    print(f"Available:  {get_size(svmem.available)}")
    
    status_color = Colors.OKGREEN if svmem.percent < 75 else Colors.WARNING if svmem.percent < 90 else Colors.FAIL
    print(f"Used:       {get_size(svmem.used)} ({status_color}{svmem.percent}%{Colors.ENDC})\n")

def check_disk():
    """Checks disk space on the main partition."""
    print(f"{Colors.HEADER}--- Disk Status ---{Colors.ENDC}")
    # Get the root partition depending on OS
    partition = "C:\\" if platform.system() == "Windows" else "/"
    
    try:
        partition_usage = psutil.disk_usage(partition)
        print(f"Drive:      {partition}")
        print(f"Total Size: {get_size(partition_usage.total)}")
        print(f"Free Space: {get_size(partition_usage.free)}")
        
        status_color = Colors.OKGREEN if partition_usage.percent < 80 else Colors.WARNING if partition_usage.percent < 95 else Colors.FAIL
        print(f"Used Space: {get_size(partition_usage.used)} ({status_color}{partition_usage.percent}%{Colors.ENDC})\n")
    except PermissionError:
        print(f"{Colors.FAIL}Permission denied when accessing disk stats.{Colors.ENDC}\n")

def check_network():
    """Checks internet connectivity by pinging Google's public DNS."""
    print(f"{Colors.HEADER}--- Network Connectivity ---{Colors.ENDC}")
    host = "8.8.8.8"
    print(f"Pinging {host}...")
    
    # Adjust ping command based on OS (-n for Windows, -c for Unix)
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '1', host]
    
    # Hide output by redirecting stdout and stderr
    try:
        output = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if output.returncode == 0:
            print(f"Status:     {Colors.OKGREEN}ONLINE (Connection Successful){Colors.ENDC}\n")
        else:
            print(f"Status:     {Colors.FAIL}OFFLINE (Host Unreachable){Colors.ENDC}\n")
    except Exception as e:
        print(f"Status:     {Colors.FAIL}ERROR ({e}){Colors.ENDC}\n")

def main():
    try:
        print_banner()
        check_system_info()
        check_cpu()
        check_memory()
        check_disk()
        check_network()
        print(f"{Colors.OKCYAN}{Colors.BOLD}Diagnostic Complete.{Colors.ENDC}")
    except KeyboardInterrupt:
        print(f"\n{Colors.WARNING}Diagnostic aborted by user.{Colors.ENDC}")
        sys.exit(0)

if __name__ == "__main__":
    main()
# J.A.R.V.I.S. — System Diagnostic CLI

> A lightweight, cross-platform command-line tool built in Python. Designed for IT Support Specialists and Systems Administrators to perform rapid, one-touch health checks on local machines.

---

## 🚀 Features

| Feature | Description |
|---|---|
| **Cross-Platform** | Runs seamlessly on Windows, macOS, and Linux |
| **System Profiling** | Fetches OS version, kernel/release info, and machine architecture |
| **Hardware Utilization** | Real-time CPU and RAM percentage readouts |
| **Storage Checks** | Monitors the primary drive (`C:\` on Windows, `/` on Unix) |
| **Network Connectivity** | Validates outbound internet access by pinging external DNS |
| **Color-Coded Output** | ⚠️ Yellow warnings and 🔴 red critical flags for fast visual triage |

---

## 🛠️ Prerequisites

- Python **3.6+**
- [`psutil`](https://pypi.org/project/psutil/) — handles cross-platform hardware querying

---

## 📦 Installation

**1. Clone the repository:**

```bash
git clone https://github.com/yourusername/jarvis-cli.git
cd jarvis-cli
```

**2. Install dependencies:**

> It's recommended to use a virtual environment, but you can install globally.

```bash
pip install -r requirements.txt
```

---

## 💻 Usage

Run the script directly from your terminal or command prompt:

```bash
python jarvis_diag.py
```

### Example Output

```
      _    _    ___ __   __ ___  ___ 
     | |  / \  | _ \\ \ / /|_ _|/ __|
  _  | | / _ \ |   / \ V /  | | \__ \
 | |_| |/_/ \_\|_|_\  \_/  |___||___/
  \___/                              
    
    System Diagnostic Protocol Initiated...

--- System Information ---
OS:         Windows 10
Node Name:  DESKTOP-IT-SUPPORT
Version:    10.0.19041
Machine:    AMD64
Processor:  Intel64 Family 6 Model 158 Stepping 10, GenuineIntel
Boot Time:  2023/10/24 08:15:32

--- CPU Status ---
Physical Cores: 4
Total Cores:    8
CPU Usage:      12.4%

--- Memory Status ---
Total:      15.86GB
Available:  8.42GB
Used:       7.44GB (46.9%)

--- Disk Status ---
Drive:      C:\
Total Size: 476.32GB
Free Space: 112.14GB
Used Space: 364.18GB (76.4%)

--- Network Connectivity ---
Pinging 8.8.8.8...
Status:     ONLINE (Connection Successful)

Diagnostic Complete.
```

---

## 🧠 Why I Built This

This tool was built to demonstrate an understanding of operating system architectures, resource management, and process automation using Python. It shifts the paradigm from manual GUI-based troubleshooting (Task Manager / Activity Monitor) to a scriptable, automatable workflow — making it a useful addition to any IT support portfolio.

---

## 📝 Roadmap

- [ ] Export reports to JSON or CSV for audit logging
- [ ] Add an `--uptime` flag to check for pending reboots
- [ ] Integrate a network speed test module
- [ ] Auto-detect and list the top 3 processes consuming the most memory

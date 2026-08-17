# 🔎 Port Scanner

> A lightweight Python TCP port scanner built to practice networking and cybersecurity concepts.

---

## 📌 Overview

**Port Scanner** is a command-line cybersecurity tool written in Python that checks TCP ports on a specified IP address and reports which ports are open.

The project was created as a hands-on exercise to better understand **TCP connections, sockets, IP addressing, port numbers, and basic network reconnaissance**.

> ⚠️ **AUTHORIZED USE ONLY**
> Only scan systems that you own or have explicit permission to test. Unauthorized scanning may be illegal.

---

## ✨ Features

| Feature                    | Description                                          |
| --------------------------- | ----------------------------------------------------- |
| 🌐 IPv4                     | Supports IPv4 addresses                                |
| 🌐 IPv6                     | Supports IPv6 addresses                                |
| 🔢 Port Range               | Scan every port within a specified range               |
| 🎯 Specific Ports           | Select individual ports to scan                        |
| 🔍 Open Port Detection      | Identifies ports accepting TCP connections              |
| ✅ Input Validation          | Validates IP addresses and port numbers                 |
| 🚫 Duplicate Protection     | Prevents duplicate ports in custom scans                |
| ⏱️ Scan Time Estimate       | Warns you how long a range scan may take before it runs |
| 📊 Scan Results             | Displays open ports and total count                     |
| 🎨 Colored Output           | Uses terminal colors for easier reading                 |
| 🔄 Repeat Scans             | Allows multiple scans without restarting                |

---

## 🖥️ How It Works

The scanner uses Python's built-in `socket` module to attempt TCP connections to the selected ports.

Conceptually:

```text
                 Target IP
                     │
                     ▼
              ┌─────────────┐
              │ Port Scanner│
              └──────┬──────┘
                     │
          ┌──────────┼──────────┐
          ▼          ▼          ▼
        Port 22    Port 80    Port 443
          │          │          │
          ▼          ▼          ▼
        OPEN       CLOSED      OPEN
```

For each port, the program attempts a TCP connection using `connect_ex()`.

If the connection succeeds (return value `0`), the port is reported as **OPEN**.

---

## 🎯 Scanning Modes

### 1️⃣ Scan a Port Range

Choose a starting and ending port:

```text
Start Port: 20
End Port: 100
```

Before scanning, the tool estimates how long the scan may take and asks for confirmation:

```text
Warning:
Scanning ports 20 to 100 Can Take Up To 0 Minutes And 80 Seconds

Do You Want To Continue? (y/n): y
```

The scanner then checks every port between the two values.

---

### 2️⃣ Scan Specific Ports

Enter individual ports:

```text
Enter Port Number And Press Enter (or press Enter to finish): 22
Enter Port Number And Press Enter (or press Enter to finish): 80
Enter Port Number And Press Enter (or press Enter to finish): 443
```

Press **Enter** on an empty line when you're finished adding ports, then confirm with `y` to start scanning.

The scanner then checks only the selected ports.

---

## 🛠️ Technologies

```text
Python 3
│
├── socket
├── ipaddress
└── sys
```

### Built-in Python modules used

* `socket` — TCP socket connections
* `ipaddress` — IP address validation
* `sys` — terminal output handling

**No external Python packages are required.**

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/Tade2020/Port-Scanner.git
```

### Enter the project directory

```bash
cd Port-Scanner
```

### Run the scanner

```bash
python port_scanner.py
```

---

## 💻 Example

```text
Select Mode:
1. Scan Specific Port Range    2. Scan Specific Port(s): 1

Enter Target IP Address (e.g. 192.168.1.1): 127.0.0.1

Start Port: 1
End Port: 100

Warning:
Scanning ports 1 to 100 Can Take Up To 0 Minutes And 99 Seconds

Do You Want To Continue? (y/n): y

[+] Port 22 is open
[+] Port 80 is open

Scanning 127.0.0.1 Completed!
Ports 1 to 100 scanned.
Open port(s): [22, 80]

Total open ports: 2
```

---

## 🧠 What I Learned

Building this project helped me practice:

* Python socket programming
* TCP networking
* IPv4 and IPv6 addressing
* Port numbers and TCP connections
* IP address validation
* User input validation
* Error handling
* Functions and loops
* Terminal-based user interfaces
* Git and GitHub version control

---

## 🔮 Future Improvements

Ideas for future versions:

* [ ] Multithreaded scanning
* [ ] Configurable connection timeout
* [ ] Service/banner detection
* [ ] Port-to-service identification
* [ ] Export scan results
* [ ] Detailed scan reports
* [ ] Graphical user interface
* [ ] Better scan progress indicator
* [ ] Hostname (DNS) resolution support
* [ ] Graceful `Ctrl+C` handling

---

## 📁 Project Structure

```text
Port-Scanner/
│
├── port_scanner.py
└── README.md
```

---

## 📌 Version

**v1.0**

Current version focuses on reliable TCP port scanning, input validation, scan-time estimation, and a simple command-line interface.

---

## ⚠️ Disclaimer

This project was created for **educational purposes and authorized security testing**.

Do not use this tool to scan systems, networks, or IP addresses without permission.

The author is not responsible for misuse of this software.

---

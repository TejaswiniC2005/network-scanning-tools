# Network Scanning Automation

This project is done as part of my cybersecurity internship assignment. In this assignment, I implemented basic network scanning tools like Ping, ARP and Nmap using Python and subprocess module.

---

## Tools Used
- Python 3
- Nmap
- Ping and ARP commands (built-in)

---

## Files Included
- ping_scanner.py → used to check whether a host is reachable or not
- arp_scanner.py → used to display IP and MAC address mapping
- nmap_scanner.py → used to perform different types of network scans

---

## Installation

To install Nmap (if not already installed):

sudo apt install nmap

To check installation:

nmap --version

---

## How to Run

Ping Scanner:
python3 ping_scanner.py

ARP Scanner:
sudo python3 arp_scanner.py

Nmap Scanner:
python3 nmap_scanner.py

---

## Ping Scanner Output

![Ping Output](screenshots/ping_output.jpeg)

The above output shows that the given host is reachable and the average response time is displayed.

---

## ARP Scanner Output

![ARP Output](screenshots/arp_output.jpeg)

This output shows the IP address and MAC address mapping of devices available in the network along with total entries.

---

## Nmap Scanner Output

![Nmap Output 1](screenshots/nmap_output(1).jpeg)
![Nmap Output 2](screenshots/nmap_output(2).jpeg)
![Nmap Output 3](screenshots/nmap_output(3).jpeg)
![Nmap Output 4](screenshots/nmap_output(4).jpeg)

The above outputs show different scan types such as host discovery, port scan, service version detection and OS detection.

---

## Note
This project is done for educational purpose only. I tested it on my own system and local network.
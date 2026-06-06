# 🖧 Cisco Switch Dashboard

A lightweight web dashboard for real-time monitoring of Cisco IOS switches via SSH. Built with Flask and Netmiko, it provides a clean interface for tracking port status, CPU/memory utilization, uptime, and system logs.

![Dashboard Preview](images/website.png)

---

## Features

- **Port Status Overview** — Visual grid of all switch ports with color-coded speed indicators (1000 Mbps / 10/100 Mbps / Down / Disabled)
- **Interface Detail** — Click any port to instantly view VLAN, speed, and duplex settings
- **CPU & Memory Usage** — Live circular gauges showing current utilization
- **Device Uptime** — Displays how long the switch has been running
- **System Activity Log** — Color-coded log viewer with severity levels 0–7, accessible from both the dashboard and a dedicated logs page
- **Responsive Design** — Works on both desktop and mobile

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.12+, Flask |
| SSH / CLI | Netmiko |
| Frontend | Jinja2 templates, Tailwind CSS, Vanilla JS |
| Parsing | TextFSM (via Netmiko) |

---

## Requirements

- Python 3.12 or newer
- Network access to the target Cisco switch via SSH
- A user account with sufficient privileges

---

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/cisco-switch-dashboard.git
   cd cisco-switch-dashboard
   ```

2. **Install dependencies using `uv` (recommended)**

   ```bash
   uv sync
   ```

   Or with pip:

   ```bash
   pip install flask netmiko
   ```

3. **Configure the target device**

   Edit the `device` dictionary in `src/main.py`:

   ```python
   device = {
       "device_type": "cisco_ios",
       "host": "192.168.1.163",   # Switch IP address
       "username": "admin",
       "password": "admin",
       "port": 22,
   }
   ```

4. **Run the app**

   ```bash
   uv run src/main.py
   ```

   Or:

   ```bash
   python src/main.py
   ```

   The dashboard will be available at `http://127.0.0.1:5000`.

---

## Supported Devices

Tested on:

- **Cisco Catalyst WS-C2960-48TT-L** running IOS 12.2(55)SE11

Any Cisco IOS device supported by Netmiko with `show interfaces status` and TextFSM templates should work.

---

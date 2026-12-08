
# CPU & System Health Monitor

A Python-based desktop application that monitors CPU, RAM, and disk usage in real time. It provides a visual system health dashboard with dynamic indicators and desktop notifications for high CPU usage.

## Features

- Real-time CPU usage monitoring
- RAM utilization tracking
- Disk usage monitoring
- Dynamic progress bars with green, yellow, and red indicators
- Desktop notification when CPU usage exceeds 80%
- Automatic refresh every second
- Dark-themed graphical interface

## Technologies Used

- Python
- Tkinter
- Psutil
- Plyer

## Project Structure

```text
cpu-health-monitor/
├── system_health_monitor.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/subhamrao2003/cpu-health-monitor.git
```

### 2. Navigate to the project directory

```bash
cd cpu-health-monitor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python system_health_monitor.py
```

## How It Works

The application uses Psutil to retrieve system resource utilization and Tkinter to display the information through a graphical interface.

The monitoring process refreshes every second. When CPU usage exceeds 80%, the application displays a warning and attempts to send a desktop notification.

## Learning Outcomes

- Working with Python system-monitoring libraries
- Building a desktop GUI using Tkinter
- Retrieving CPU, memory, and disk statistics
- Implementing threshold-based alerts
- Managing Python project dependencies

## Future Improvements

- Add CPU temperature monitoring where hardware support is available
- Introduce historical usage graphs
- Add configurable alert thresholds
- Improve dashboard customization

---

**Developed by Shubham Rao**

[GitHub Profile](https://github.com/subhamrao2003)

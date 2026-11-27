# NetWatch – Network Monitoring Tool

A Python-based network monitoring application that tracks website availability, local network device reachability, and response times through an interactive Streamlit dashboard.

## Overview

NetWatch is a network monitoring tool designed to monitor both external websites and local network devices from your computer.

It provides real-time connectivity checks, response-time measurements, monitoring history, and visual analytics to help users understand network availability and performance.

## Features

- **Website Monitoring:** Check the availability of websites using HTTP/HTTPS requests.
- **Local Network Monitoring:** Monitor local devices such as Wi-Fi routers using IP addresses and ping.
- **Live Status Monitoring:** Identify whether monitored targets are ONLINE or OFFLINE.
- **Response-Time Tracking:** Measure and visualize network response times.
- **Interactive Dashboard:** View network health and monitoring statistics through Streamlit.
- **Monitoring History:** Store and review previous monitoring results.
- **Response-Time Visualization:** Analyze performance trends using interactive charts.
- **CSV Export:** Download monitoring records for further analysis.
- **Target Management:** Add and delete monitoring targets.
- **SQLite Database:** Store monitoring records locally.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard |
| SQLite | Local database |
| Pandas | Data handling |
| Plotly | Data visualization |
| Requests | Website availability checks |
| Ping | Local host connectivity checks |

## Project Structure

```text
NetWatch/
│
├── tests/
│   └── test_monitor.py
│
├── .gitignore
├── app.py
├── database.py
├── monitor.py
├── netwatch.db
├── README.md
├── requirements.txt
└── venv/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/NetWatch.git
```

### 2. Navigate to the project directory

```bash
cd NetWatch
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## How to Use

1. Launch the NetWatch application.
2. Navigate to the Targets section.
3. Add a website URL or local network IP address.
4. Select the appropriate target type.
5. Click **Run checks now** to perform connectivity checks.
6. View the target status and response time on the dashboard.
7. Open the History section to review previous monitoring results.
8. Analyze response-time trends through the chart.
9. Download monitoring records using the CSV export option.

## Sample Monitoring Results

| Target | Type | Status | Result |
|---|---|---|---|
| WiFi Router | Host | ONLINE | Ping successful |
| Google | Website | ONLINE | HTTP 200 |

*Sample results from local project testing. Actual response times and availability may vary.*

## Testing

The project includes a separate test directory:

```text
tests/
└── test_monitor.py
```

This file contains tests for the monitoring functionality.

## Future Enhancements

- Automated periodic monitoring
- Email or desktop notifications for downtime
- More detailed network performance analytics
- Multi-device monitoring
- Historical uptime reports

## Project Status

**Completed:** Core monitoring functionality, Streamlit dashboard, target management, SQLite history, response-time visualization, and CSV export.

## Author

**Veronika S.**

B.Tech – Computer Science and Engineering Student


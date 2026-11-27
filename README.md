# 🌐 NetWatch — Network Monitoring Tool

\<p align="center">
&#x20; \<strong>Monitor. Analyze. Stay Connected.\</strong>
&#x20; \<br/>
&#x20; A Python-powered network monitoring platform for tracking website availability, local network devices, and connection performance.
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-blue?logo=python\&logoColor=white)" alt="Python"/>
&#x20; \<img src="[https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit\&logoColor=white)" alt="Streamlit"/>
&#x20; \<img src="[https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite\&logoColor=white)" alt="SQLite"/>
&#x20; \<img src="[https://img.shields.io/badge/Status-Completed-success](https://img.shields.io/badge/Status-Completed-success)" alt="Status"/>
\</p>

---

## 📌 Overview

**NetWatch** is a network monitoring application built with Python and Streamlit that helps users monitor the availability and performance of websites and local network devices.

It performs connectivity checks, measures response times, records monitoring history, and presents network information through an interactive dashboard.

Whether monitoring an external website or checking the availability of a local Wi-Fi router, NetWatch provides a simple way to observe network health.

## ✨ Key Features

| Feature                      | Description                                            |
| ---------------------------- | ------------------------------------------------------ |
| 🌍 Website Monitoring        | Monitor website availability using HTTP/HTTPS requests |
| 🖥️ Local Network Monitoring | Check local devices using IP addresses and ping        |
| 🟢 Live Status Detection     | Identify ONLINE and OFFLINE targets                    |
| ⚡ Response-Time Tracking     | Measure connectivity response times                    |
| 📊 Interactive Dashboard     | View monitoring statistics and visual insights         |
| 📈 Performance Analytics     | Analyze response-time trends using charts              |
| 🗂️ Monitoring History       | Store and review previous monitoring results           |
| 📥 CSV Export                | Export monitoring records for further analysis         |
| ⚙️ Target Management         | Add and remove monitoring targets                      |
| 💾 Data Persistence          | Store monitoring records using SQLite                  |

## 🛠️ Technology Stack

\<p align="center">   \<img src="[https://skillicons.dev/icons?i=python,sqlite](https://skillicons.dev/icons?i=python,sqlite)" alt="Technology icons"/> \</p>

| Technology  | Application                        |
| ----------- | ---------------------------------- |
| Python      | Core application logic             |
| Streamlit   | Interactive web dashboard          |
| SQLite      | Local data storage                 |
| Pandas      | Data processing and manipulation   |
| Plotly      | Interactive data visualization     |
| Requests    | HTTP/HTTPS website monitoring      |
| Ping / ICMP | Local host connectivity monitoring |

## 📂 Project Structure

```text
NetWatch/
│
├── tests/
│   └── test_monitor.py
│
├── .gitignore
├── README.md
├── app.py
├── database.py
├── monitor.py
└── requirements.txt
```

### Core Modules

- **app.py** — Streamlit dashboard and user interface.
- **monitor.py** — Website and local host monitoring logic.
- **database.py** — SQLite database operations and monitoring history.
- **tests/** — Monitoring functionality tests.
- **requirements.txt** — Python project dependencies.
- **.gitignore** — Excludes unnecessary and sensitive local files.

## 🚀 Getting Started

Follow these steps to run NetWatch on your local machine.

### Prerequisites

- Python 3.x
- Git
- Internet connection for website monitoring

### 1. Clone the repository

```bash
git clone https://github.com/Vero1410/NetWatch.git
```

### 2. Navigate to the project folder

```bash
cd NetWatch
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt**

```cmd
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Launch NetWatch

```bash
streamlit run app.py
```

Open your browser and navigate to:

```text
http://localhost:8501
```

## 💻 How It Works

1. Add a website URL or local network IP address as a monitoring target.
2. Select the appropriate target type.
3. Execute connectivity checks.
4. NetWatch measures response time and determines the target status.
5. Monitoring results are stored in the SQLite database.
6. View results, historical records, and performance trends on the dashboard.
7. Export monitoring history as a CSV file.

## 📊 Sample Monitoring Results

| Target      | Type    | Status    | Response        |
| ----------- | ------- | --------- | --------------- |
| WiFi Router | Host    | 🟢 ONLINE | Ping successful |
| Google      | Website | 🟢 ONLINE | HTTP 200        |

*Example results obtained during local testing. Response times and availability may vary depending on network conditions.*

## 🧪 Testing

NetWatch includes a dedicated test module:

```text
tests/
└── test_monitor.py
```

The test module covers monitoring functionality.

## 🔮 Future Enhancements

- Automated periodic monitoring
- Email and desktop downtime notifications
- Advanced network performance analytics
- Monitoring multiple network devices
- Historical uptime and availability reports

## 🎯 Project Status

\<p>   \<img src="[https://img.shields.io/badge/Core_Monitoring-Complete-success](https://img.shields.io/badge/Core_Monitoring-Complete-success)" alt="Core monitoring"/>   \<img src="[https://img.shields.io/badge/Dashboard-Complete-success](https://img.shields.io/badge/Dashboard-Complete-success)" alt="Dashboard"/>   \<img src="[https://img.shields.io/badge/CSV_Export-Complete-success](https://img.shields.io/badge/CSV_Export-Complete-success)" alt="CSV export"/> \</p>

The core monitoring system, interactive dashboard, target management, SQLite history, response-time visualization, and CSV export have been implemented and tested.

## 👩‍💻 Author

**Veronika S.**

B.Tech — Computer Science and Engineering

**GitHub:** [@Vero1410](https://github.com/Vero1410)

---

\<p align="center">
&#x20; \<strong>NetWatch — Keeping an eye on your network.\</strong>
&#x20; \<br/>
&#x20; If you find this project interesting, consider giving it a ⭐ on GitHub!
\</p>

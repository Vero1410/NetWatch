# NetWatch — Network Monitoring Tool

A Python + Streamlit dashboard for checking website availability and local network host reachability.

## Features
- HTTP/HTTPS website checks with status code and response time
- Local host reachability using the system `ping` command
- SQLite storage for monitoring history
- Overview dashboard, latency trend and CSV export
- Add/remove targets from the UI
- Works on Windows, macOS and Linux (ping flags are selected by OS)

## Requirements
- Python 3.10 or newer
- VS Code
- Internet access for website checks

## Run in VS Code (Windows PowerShell)

```powershell
# 1. Open the NetWatch folder in VS Code
# 2. Create and activate a virtual environment
py -m venv .venv
.venv\Scripts\Activate.ps1

# If PowerShell blocks activation, run:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1

# 3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. Start the dashboard
streamlit run app.py
```

The browser dashboard normally opens at `http://localhost:8501`.

## First demo
1. Open **Targets** and add `https://www.google.com` as a Website.
2. Add your router IP (often `192.168.1.1`) as a Host. Use the actual gateway address for your network.
3. Click **Run checks now** in the sidebar.
4. Return to Overview to show status and latency.
5. Open History and export the CSV.

## How it works
- Website: sends an HTTP GET request and records HTTP status + elapsed time.
- Host: sends one ICMP ping using the computer's native ping utility.
- Database: stores targets and check results in `netwatch.db` in the project directory.

## Important limitations
- This starter version runs checks when you click **Run checks now**; it is not a continuously running 24/7 monitoring agent.
- Host reachability depends on ICMP being allowed. Some devices/firewalls block ping even when the device is working.
- Website availability is measured from the computer running NetWatch.
- The availability percentage on the overview is a snapshot of the latest result per target, not historical uptime SLA.
- Do not scan networks or hosts unless you own them or have permission.

## Tests
```powershell
pytest -q
```

## GitHub upload
```powershell
git init
git add .
git commit -m "Build NetWatch network monitoring dashboard"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/NetWatch.git
git push -u origin main
```
Create an empty repository named `NetWatch` on GitHub first. Do not commit `netwatch.db`, `.venv`, passwords or API keys.

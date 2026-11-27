import platform
import subprocess
import time
from urllib.parse import urlparse

import requests


def check_website(address: str, timeout: int = 5) -> dict:
    url = address.strip()
    if not urlparse(url).scheme:
        url = "https://" + url
    started = time.perf_counter()
    try:
        response = requests.get(
            url,
            timeout=timeout,
            allow_redirects=True,
            headers={"User-Agent": "NetWatch/1.0 network-monitor"},
        )
        latency = (time.perf_counter() - started) * 1000
        ok = 200 <= response.status_code < 400
        return {
            "is_up": ok,
            "latency_ms": round(latency, 2),
            "message": f"HTTP {response.status_code}",
        }
    except requests.exceptions.Timeout:
        return {"is_up": False, "latency_ms": None, "message": "Request timed out"}
    except requests.exceptions.SSLError:
        return {"is_up": False, "latency_ms": None, "message": "SSL certificate error"}
    except requests.exceptions.RequestException as exc:
        return {"is_up": False, "latency_ms": None, "message": str(exc)[:180]}


def check_host(address: str, timeout: int = 5) -> dict:
    count_flag = "-n" if platform.system().lower() == "windows" else "-c"
    wait_flag = "-w" if platform.system().lower() == "windows" else "-W"
    wait_value = str(max(1, int(timeout * 1000))) if platform.system().lower() == "windows" else str(max(1, int(timeout)))
    command = ["ping", count_flag, "1", wait_flag, wait_value, address.strip()]
    started = time.perf_counter()
    try:
        completed = subprocess.run(command, capture_output=True, text=True, timeout=timeout + 2)
        latency = (time.perf_counter() - started) * 1000
        output = (completed.stdout + completed.stderr).lower()
        success = completed.returncode == 0
        message = "Ping successful" if success else "No ping response"
        if "could not find host" in output or "name or service not known" in output:
            message = "Hostname could not be resolved"
        return {"is_up": success, "latency_ms": round(latency, 2) if success else None, "message": message}
    except subprocess.TimeoutExpired:
        return {"is_up": False, "latency_ms": None, "message": "Ping timed out"}
    except FileNotFoundError:
        return {"is_up": False, "latency_ms": None, "message": "Ping utility not found"}
    except Exception as exc:
        return {"is_up": False, "latency_ms": None, "message": str(exc)[:180]}


def check_target(target_type: str, address: str, timeout: int = 5) -> dict:
    if target_type == "website":
        return check_website(address, timeout)
    if target_type == "host":
        return check_host(address, timeout)
    return {"is_up": False, "latency_ms": None, "message": "Unsupported target type"}

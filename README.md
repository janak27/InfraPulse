# ⚡ InfraPulse

InfraPulse is a Python-based network monitoring and diagnostic toolkit that automates common infrastructure troubleshooting tasks through a command-line interface and a Flask dashboard.

![Dashboard](images/dashboard.png)

## Features

- 🌐 DNS Lookup
- 📡 ICMP Ping
- ❤️ HTTP Health Checks
- 🔓 Multi-threaded TCP Port Scanner
- 🩺 Unified Diagnostics Command
- 📄 JSON Report Generation
- 📝 Centralized Logging
- ⏱️ Scheduled Monitoring
- 🖥️ Flask Dashboard

## Project Structure

```text
InfraPulse
├── app.py
├── dashboard.py
├── scheduler.py
├── diagnostics/
├── utils/
├── templates/
├── reports/
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone <repo-url>

cd InfraPulse

python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt
```

## Usage

### Ping

```bash
python app.py ping google.com
```

### DNS Lookup

```bash
python app.py dns github.com
```

### Health Check

```bash
python app.py health https://api.github.com
```

### Port Scan

```bash
python app.py scan github.com
```

### Full Diagnostics

```bash
python app.py diagnose github.com
```

### Save Report

```bash
python app.py diagnose github.com --save
```

### Scheduled Monitoring

```bash
python scheduler.py github.com --interval 30
```

### Dashboard

```bash
python dashboard.py
```

Open:

```text
http://127.0.0.1:5000
```

## Tech Stack

Python • Flask • Requests • Schedule • Tailwind CSS
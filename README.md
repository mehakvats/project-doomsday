# 🛡️ Project Doomsday — The Mirror Dimension Defense

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-IsolationForest-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![WebSockets](https://img.shields.io/badge/WebSockets-Real--Time-00D8FF?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active_Prototype-00E676?style=flat-square)

> **Don't just block attackers—trap them.**  
> A real-time, 3-layer **Deception-as-a-Service** cyber defense platform that detects anomalous traffic bursts with unsupervised AI and silently redirects attackers into an isolated **Mirror Dimension** honeypot—protecting production servers with zero downtime.

Built solo by **Mehak Vats** (**Team Dr. Doom**) for **Track 01 (Project Doomsday – The Multiverse Protocol)**, Dunesday Hackathon (Protégé, IGDTUW).

---

## 📌 Table of Contents
- [The Problem](#-the-problem)
- [The Solution](#-the-solution)
- [System Architecture](#-system-architecture)
- [Key Features](#-key-features)
- [Engineering Challenges & Solutions](#-engineering-challenges--solutions)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [API & WebSocket Endpoints](#-api--websocket-endpoints)
- [Getting Started](#-getting-started)
- [Live Testing](#-live-testing)
- [Roadmap](#-roadmap)
- [Author](#-author)

---

## 🚨 The Problem

Traditional intrusion defense fails in three predictable ways:

1. **Attacks hide in plain sight** — Malicious request bursts blend into thousands of legitimate visits buried inside raw log streams nobody can read fast enough.
2. **Blocking tips attackers off** — Returning a blunt `403 Forbidden` tells the attacker they were detected, prompting immediate IP rotation and another attempt.
3. **Hard shutdowns hurt real users** — Panicking and taking a service offline stops the threat at the cost of locking out legitimate users.

---

## 💡 The Solution

**Project Doomsday** replaces reactive blocking with **silent, active deception**:

- **Layer 01 — Edge Inspection:** Every incoming request is captured by a lightweight FastAPI gateway and scored in real time by an unsupervised `IsolationForest` anomaly engine.
- **Layer 02 — Protected Core:** Normal traffic passes through cleanly to production with **zero latency spikes or downtime**.
- **Layer 03 — Mirror Dimension (Deception Trap):** The moment an IP crosses the anomaly threshold, it is silently routed into an isolated **1:1 fake decoy environment** featuring a fake **Core-DB Admin Portal** (`HTTP 403`). Every username, password, IP, and timestamp is logged live and streamed straight to the command HUD.

---

## 🏗️ System Architecture

```text
                    [ Incoming Traffic ]
              (Live Mobile / Browser Requests)
                             │
                             ▼
               ┌───────────────────────────┐
               │   Layer 01: FastAPI Edge  │
               │   (/api/ping ingestion)   │
               └─────────────┬─────────────┘
                             │
                             ▼
               ┌───────────────────────────┐
               │   AI Anomaly Engine       │
               │   IsolationForest Model   │
               │   (Real-time Scoring)     │
               └───────┬───────────┬───────┘
                       │           │
           (Normal)    │           │   (Anomaly Detected)
                       ▼           ▼
       ┌───────────────────┐   ┌───────────────────────────────┐
       │  Layer 02: Core   │   │  Layer 03: Mirror Dimension   │
       │  Real Servers     │   │  Fake "Core-DB Admin Portal"  │
       │  Zero Downtime    │   │  Silent Credential Trap       │
       └───────────────────┘   └───────────────┬───────────────┘
                                               │
                                               ▼
                               ┌───────────────────────────────┐
                               │  WebSocket Stream (/ws)       │
                               │  Live JSON Events & Alerts    │
                               └───────────────┬───────────────┘
                                               │
                                               ▼
                               ┌───────────────────────────────┐
                               │  3D Command HUD (Canvas)      │
                               │  Vector POV Chase-Cam         │
                               │  Time-Stone Rewind Timeline   │
                               └───────────────────────────────┘
```

---

## ✨ Key Features

- **Real-Time Unsupervised AI Scoring:** Detects abnormal traffic bursts without relying on brittle, hardcoded signature rules.
- **Silent Mirror Dimension Redirection:** Attackers believe they have breached the system while interacting solely with an isolated decoy sandbox.
- **Live Credential Harvesting & Forensics:** Captures unauthorized login attempts (`IP`, timestamp, submitted form data) via the fake admin portal and exposes them for incident review.
- **Interactive 3D Command HUD:** Dark, Stark-inspired visual telemetry canvas built with pure HTML5/CSS3/JS showing all three network layers simultaneously.
- **Vector POV Chase-Cam:** Smoothly tracks an attack packet from initial edge impact into the Mirror trap.
- **Time-Stone Rewind Timeline:** Scrub backward through recorded attack timelines like a video player for post-incident analysis.
- **Zero Impact on Legitimate Users:** Production routes remain untouched during active mitigation.

---

## 🛠️ Engineering Challenges & Solutions

| Challenge | Root Cause | Engineering Fix |
| :--- | :--- | :--- |
| **Missed real burst attacks** | Initial AI cutoff (`0.70`) was too strict; real mobile burst attacks peaked around `0.645` and slipped through. | Calibrated the `IsolationForest` decision threshold to **`0.55`**, cleanly separating normal baseline traffic (`0.00–0.40`) from attack bursts. |
| **Real attacker IPs buried on screen** | Simulated background traffic fired every `0.8s` and immediately overwrote live device IPs in the HUD. | Implemented a **10-second hold window** whenever a real hit arrives so the attacker's IP remains pinned for inspection. |
| **Decoy form capture failures** | Submitting form data from the fake **Core-DB Admin Portal** broke the FastAPI backend without multipart parsing. | Integrated `python-multipart` for reliable form capture and added state-guarded camera locking so live alerts never disrupt the 3D view. |
| **Choppy 3D camera transitions** | Hard jumps between network layers made the chase-cam feel jarring. | Replaced discrete snaps with **smoothstep continuous blending** and frame-rate independent damping for fluid 60fps rendering. |

---

## 🧰 Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend & API** | Python, FastAPI, Uvicorn (ASGI), WebSockets, `python-multipart` |
| **AI / ML Engine** | `scikit-learn` (`IsolationForest` unsupervised anomaly detection) |
| **Frontend & HUD** | HTML5, CSS3, Vanilla JavaScript, Custom 3D Canvas Rendering |
| **Testing & Validation** | Real-device mobile hotspot burst testing, live IP capture |

---

## 📂 Project Structure

```text
project-doomsday/
├── backend/
│   ├── main.py              # FastAPI app, API routes, & WebSocket broadcaster
│   ├── detector.py          # IsolationForest anomaly detection & threshold scoring
│   ├── decoy_router.py      # Layer 03 Mirror Dimension & fake login credential trap
│   ├── timeline_store.py    # In-memory event store powering Time-Stone rewind
│   └── traffic_sim.py       # Background baseline traffic generator
├── frontend/
│   └── index.html           # 3D Command HUD, chase-cam, & rewind timeline UI
├── requirements.txt         # Python dependencies
├── .gitignore               # Excludes venv/, __pycache__/, logs, and .env
└── README.md                # Project documentation
```

---

## 🔌 API & WebSocket Endpoints

| Endpoint | Method / Type | Purpose |
| :--- | :--- | :--- |
| `/api/ping` | `GET` / `POST` | Edge ingestion endpoint capturing IP, request rate, and headers |
| `/decoy/login` | `POST` | Layer 03 fake portal form handler capturing attacker credentials |
| `/decoy/logs` | `GET` | Forensic endpoint returning captured Mirror Dimension trap logs |
| `/ws` | `WebSocket` | Real-time broadcast stream feeding telemetry to the 3D Command HUD |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- `pip`

### Installation & Local Run

1. **Clone the repository**
   ```bash
   git clone [https://github.com/mehakvats/project-doomsday.git](https://github.com/mehakvats/project-doomsday.git)
   cd project-doomsday
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # macOS / Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the backend server**
   ```bash
   cd backend
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

5. **Launch the 3D Command HUD**  
   Open `frontend/index.html` in your browser (or navigate to `http://localhost:8000` if serving static files via FastAPI).

---

## 📱 Live Testing

To validate real-device interception:
1. Connect a smartphone to the same local network or mobile hotspot as the host machine.
2. Send rapid burst requests from the mobile browser to `http://<HOST_LOCAL_IP>:8000/api/ping`.
3. Watch the anomaly score spike, the **Layer 03 Mirror Dimension** lock onto the device IP for 10 seconds, and the fake admin portal capture any submitted credentials live on the HUD.

---

## 🗺️ Roadmap

- **Stage 1 — Live Network Ingestion:** Replace simulated baseline traffic with real enterprise telemetry streams (`eBPF`, `Zeek`, `Suricata`).
- **Stage 2 — Persistent Forensic Storage:** Store trapped IPs, burst timelines, and captured credentials in `PostgreSQL` / `TimescaleDB` with one-click exportable incident reports.
- **Stage 3 — Adaptive Automated Decoys:** Dynamically generate service-specific fake portals (SSH, API gateways, admin panels) tailored to the attacker's target.
- **Stage 4 — Cloud-Scale Operations:** Containerize with `Docker` and orchestrate across `Kubernetes` with live threshold controls, one-click trap resets, and Slack/SIEM alerts.

---

## 👤 Author

**Mehak Vats** — Solo Developer & Architect (**Team Dr. Doom**)  
- B.Tech CSE-AI, Indira Gandhi Delhi Technical University for Women (IGDTUW)  
- GitHub: [@mehakvats](https://github.com/mehakvats)

---

*Protect real users. Trap real threats. Zero downtime.*

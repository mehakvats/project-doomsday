import asyncio
import time
from collections import defaultdict, deque

from fastapi import FastAPI, Form, HTTPException, Request, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse 

from fastapi import FastAPI, HTTPException, Request, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from decoy_router import DecoyRouter
from detector import AnomalyDetector
from timeline_store import TimelineStore
from traffic_sim import TrafficSimulator

ANOMALY_THRESHOLD = 0.55

app = FastAPI(title="Project Doomsday // Multiverse Defense Protocol")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

detector = AnomalyDetector()
simulator = TrafficSimulator()
decoy_router = DecoyRouter()
timeline = TimelineStore(maxlen=300)

active_connections: list[WebSocket] = []
ip_hit_windows: dict[str, deque[float]] = defaultdict(deque)

last_live_hit_time = 0.0

def evaluate_and_build_packet(event: dict) -> dict:
    score = detector.score(
        pkts_per_sec=event["rate"],
        unique_ports=event["unique_ports"],
        failed_logins=event["failed_logins"],
        error_rate=event["error_rate"],
    )
    is_anomalous = score >= ANOMALY_THRESHOLD or decoy_router.is_trapped(event["ip"])

    if score >= ANOMALY_THRESHOLD:
        decoy_router.flag_ip(
            ip=event["ip"],
            target=event["target"],
            attack_type=event["attack_type"],
            anomaly_score=score,
        )

    if is_anomalous:
        status = "DECOY"
        layer = 3
        decoy_router.log_decoy_hit(event["ip"], event["target"], event["attack_type"])
    else:
        status = "NORMAL"
        layer = 2

    packet = {
        "timestamp": event["timestamp"],
        "ip": event["ip"],
        "target": event["target"],
        "rate": event["rate"],
        "attack_type": event["attack_type"],
        "anomaly_score": score,
        "status": status,
        "layer": layer,
        "model": "IsolationForest",
        "source": event.get("source", "simulator"),
        "trapped_ips": list(decoy_router.decoy_ips.keys()),
    }
    packet["timeline_index"] = timeline.record(packet)
    return packet


async def broadcast(packet: dict):
    stale = []
    for ws in active_connections:
        try:
            await ws.send_json(packet)
        except Exception:
            stale.append(ws)
    for ws in stale:
        active_connections.remove(ws)


async def background_traffic_loop():
    while True:
        # Pause simulator for 10 seconds after any real phone hotspot hit
        if time.time() - last_live_hit_time > 10.0:
            event = simulator.next_event()
            packet = evaluate_and_build_packet(event)
            await broadcast(packet)
        await asyncio.sleep(0.8)


@app.on_event("startup")
async def startup_event():
    asyncio.create_task(background_traffic_loop())


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    active_connections.append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        if websocket in active_connections:
            active_connections.remove(websocket)


@app.post("/attack/{attack_type}")
async def trigger_attack(attack_type: str):
    try:
        simulator.trigger_attack(attack_type)
        return {"ok": True, "triggered": attack_type.upper()}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

FAKE_ADMIN_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Core-DB Admin Console</title>
  <style>
    body {
      margin: 0; height: 100vh; display: grid; place-items: center;
      background: #0b0f17; color: #e2e8f0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    .card {
      width: 90%; max-width: 340px; padding: 28px;
      background: #111827; border: 1px solid #1f2937; border-radius: 10px;
      box-shadow: 0 20px 50px rgba(0,0,0,0.6);
    }
    h2 { margin: 0 0 6px; font-size: 18px; color: #f8fafc; }
    p { margin: 0 0 20px; font-size: 12px; color: #94a3b8; }
    input {
      width: 100%; box-sizing: border-box; padding: 10px 12px; margin-bottom: 12px;
      background: #0b0f17; border: 1px solid #374151; border-radius: 6px;
      color: #f8fafc; font-size: 14px;
    }
    button {
      width: 100%; padding: 10px; border: none; border-radius: 6px;
      background: #2563eb; color: #fff; font-weight: 600; font-size: 14px;
      cursor: pointer;
    }
    .err {
      margin-top: 12px; font-size: 12px; color: #f87171;
      text-align: center; display: __SHOW_ERR__;
    }
  </style>
</head>
<body>
  <form class="card" method="POST" action="/decoy/login">
    <h2>Core-DB Admin Portal</h2>
    <p>Internal access only &middot; Node api-gw</p>
    <input type="text" name="username" placeholder="Username" required autocomplete="off" />
    <input type="password" name="password" placeholder="Password" required />
    <button type="submit">Sign In</button>
    <div class="err">Invalid credentials. Attempt logged.</div>
  </form>
</body>
</html>
"""


@app.post("/decoy/login", response_class=HTMLResponse)
async def decoy_login_capture(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
):
    """Silently captures fake credentials typed into the Layer 03 honeypot."""
    global last_live_hit_time
    last_live_hit_time = time.time()
    client_ip = request.client.host if request.client else "unknown"

    payload = f"CRED_CAPTURE user={username} pass={password}"
    decoy_router.log_decoy_hit(client_ip, "auth-srv-MIRROR", payload)

    packet = {
        "timestamp": round(last_live_hit_time, 2),
        "ip": client_ip,
        "target": "auth-srv",
        "rate": 160,
        "attack_type": payload,
        "anomaly_score": 0.99,
        "status": "DECOY",
        "layer": 3,
        "model": "IsolationForest",
        "source": "honeypot_form",
        "trapped_ips": list(decoy_router.decoy_ips.keys()),
    }
    packet["timeline_index"] = timeline.record(packet)
    await broadcast(packet)

    # Show a fake error so the attacker stays inside Layer 03 and keeps trying
    return HTMLResponse(
        content=FAKE_ADMIN_HTML.replace("__SHOW_ERR__", "block"),
        status_code=403,
    )

@app.get("/timeline")
async def get_timeline():
    return {"count": len(timeline.buffer), "snapshots": timeline.get_all()}


@app.get("/timeline/{index}")
async def get_timeline_snapshot(index: int):
    snap = timeline.get_at(index)
    if snap is None:
        raise HTTPException(status_code=404, detail="Snapshot index out of range")
    return snap

@app.get("/decoy/logs")
async def get_decoy_logs():
    return {"count": len(decoy_router.captured_logs), "logs": decoy_router.captured_logs}

@app.get("/api/ping")
async def live_hotspot_ping(request: Request):
    """Real endpoint for phone-hotspot live bursts."""
    global last_live_hit_time
    last_live_hit_time = time.time()
    client_ip = request.client.host if request.client else "unknown"
    now = last_live_hit_time
    window = ip_hit_windows[client_ip]
    window.append(now)

    # Keep only hits from the last 2 seconds
    while window and now - window[0] > 2.0:
        window.popleft()

    rate_est = len(window) * 10  # scale burst for clear demo sensitivity
    event = {
        "timestamp": round(now, 2),
        "ip": client_ip,
        "target": "api-gw",
        "attack_type": "LIVE_HOTSPOT_BURST" if len(window) >= 4 else "NORMAL",
        "rate": rate_est,
        "unique_ports": 1,
        "failed_logins": 0,
        "error_rate": 0.85 if len(window) >= 4 else 0.02,
        "source": "live_hotspot",
    }
    packet = evaluate_and_build_packet(event)
    await broadcast(packet)

    if packet["status"] == "DECOY":
        return HTMLResponse(
            content=FAKE_ADMIN_HTML.replace("__SHOW_ERR__", "none"),
            status_code=403,
        )

from pathlib import Path
from fastapi.responses import FileResponse

FRONTEND_FILE = Path(__file__).resolve().parent.parent / "frontend" / "index.html"

@app.get("/")
async def serve_frontend():
    return FileResponse(FRONTEND_FILE)     
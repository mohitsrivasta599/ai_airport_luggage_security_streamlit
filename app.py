import random
import time
from datetime import datetime

import streamlit as st
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="AI Airport Luggage Security", page_icon="🛄", layout="wide")

# -------------------- Styling --------------------
st.markdown("""
<style>
.block-container {padding-top: 1.2rem; padding-bottom: 2rem;}
[data-testid="stMetric"] {background: #111c2d; border: 1px solid #26364c; padding: 14px; border-radius: 12px;}
.panel {background:#101b2b;border:1px solid #26364c;border-radius:14px;padding:16px;margin-bottom:12px;}
.small-muted {color:#9fb0c5;font-size:0.85rem;}
.status-clear {color:#36d399;font-weight:800;}
.status-review {color:#ffb454;font-weight:800;}
.scanner {height:150px;background:linear-gradient(90deg,#17283d,#263d59,#17283d);border:2px solid #526b89;border-radius:16px;position:relative;overflow:hidden;}
.scanner:before {content:"";position:absolute;left:43%;top:0;height:100%;width:14%;background:rgba(67,190,255,.18);border-left:2px solid #4cc9f0;border-right:2px solid #4cc9f0;box-shadow:0 0 24px #4cc9f0;}
.scanner:after {content:"X-RAY SCAN";position:absolute;left:44%;top:12px;color:#b9efff;font-size:12px;font-weight:800;letter-spacing:2px;}
.belt {height:92px;background:repeating-linear-gradient(90deg,#263548 0px,#263548 24px,#34485f 25px,#34485f 30px);border:2px solid #526b89;border-radius:12px;position:relative;overflow:hidden;margin-top:8px;}
.bag {position:absolute;top:19px;width:66px;height:48px;border-radius:9px;background:#c18a52;border:3px solid #e3b47c;box-shadow:inset 0 -8px rgba(0,0,0,.12);}
.bag:before {content:"";position:absolute;top:-9px;left:22px;width:18px;height:9px;border:3px solid #e3b47c;border-bottom:0;border-radius:6px 6px 0 0;}
.bag1 {left:8%;animation:move1 7s linear infinite;}
.bag2 {left:38%;animation:move2 8s linear infinite;}
.bag3 {left:70%;animation:move3 6s linear infinite;}
@keyframes move1 {from{transform:translateX(-20px)}to{transform:translateX(850px)}}
@keyframes move2 {from{transform:translateX(-120px)}to{transform:translateX(850px)}}
@keyframes move3 {from{transform:translateX(-200px)}to{transform:translateX(850px)}}
.xray {height:190px;background:#07111e;border:1px solid #2e536c;border-radius:12px;position:relative;overflow:hidden;}
.xray-bag {position:absolute;left:8%;top:28px;width:82%;height:130px;border:2px solid #80d8ed;border-radius:35px 28px 30px 25px;background:rgba(33,128,166,.18);}
.item {position:absolute;border-radius:6px;opacity:.9;}
.item-a {left:22%;top:60px;width:55px;height:22px;background:#f2a65a;transform:rotate(20deg);}
.item-b {left:52%;top:48px;width:24px;height:72px;background:#b7e4c7;}
.item-c {left:68%;top:83px;width:52px;height:25px;background:#e76f51;transform:rotate(-12deg);}
.scanline {position:absolute;top:0;bottom:0;width:4px;background:#58e1ff;box-shadow:0 0 18px #58e1ff;animation:scan 3s linear infinite;}
@keyframes scan {from{left:5%}to{left:95%}}
</style>
""", unsafe_allow_html=True)

st.title("🛄 AI Airport Luggage Security System")
st.caption("Interactive synthetic simulation • Streamlit dashboard • No real CCTV or real passenger data")

with st.sidebar:
    st.header("Simulation Controls")
    running = st.toggle("Run live simulation", value=True)
    speed = st.slider("Simulation speed", 1, 5, 3)
    auto_review = st.slider("Review alert rate (%)", 5, 50, 22)
    st.divider()
    st.caption("All bags and screening outcomes are synthetic. This demo is not certified airport screening software.")

if "bags" not in st.session_state:
    st.session_state.bags = []
    st.session_state.total = 0
    st.session_state.clear = 0
    st.session_state.review = 0
    st.session_state.events = []
    st.session_state.last_scan = None
    st.session_state.tick = 0

def new_bag():
    st.session_state.total += 1
    bag_id = f"BAG-{st.session_state.total:04d}"
    outcome = "REVIEW" if random.randint(1, 100) <= auto_review else "CLEAR"
    item = random.choice(["clothing + electronics", "books + accessories", "sports equipment", "mixed personal items"])
    reason = random.choice(["Unclear overlapping shapes", "Dense object cluster", "Image needs human verification"]) if outcome == "REVIEW" else "No simulated alert"
    bag = {"id": bag_id, "status": outcome, "contents": item, "reason": reason, "time": datetime.now().strftime("%H:%M:%S")}
    st.session_state.bags.insert(0, bag)
    st.session_state.bags = st.session_state.bags[:30]
    if outcome == "CLEAR":
        st.session_state.clear += 1
    else:
        st.session_state.review += 1
    st.session_state.last_scan = bag
    st.session_state.events.insert(0, f"{bag['time']}  •  {bag_id}  •  {outcome}")
    st.session_state.events = st.session_state.events[:12]

if running:
    st_autorefresh(interval=max(500, 1800 - speed * 250), key="airport_refresh")
    st.session_state.tick += 1
    if st.session_state.tick % max(1, 4 - speed // 2) == 0:
        new_bag()

total = st.session_state.total
clear = int(st.session_state.get("clear", 0))
review = int(st.session_state.get("review", 0))
scanned = clear + review

c1, c2, c3, c4 = st.columns(4)
c1.metric("Bags received", total)
c2.metric("Scanned", scanned)
c3.metric("CLEAR", clear)
c4.metric("REVIEW alerts", review)

st.markdown("### Live conveyor & scanner")
st.markdown("""
<div class="panel">
  <div style="display:flex;justify-content:space-between;align-items:center;">
    <b>CONVEYOR LINE 01</b><span class="small-muted">Virtual baggage flow • continuous animation</span>
  </div>
  <div class="belt"><div class="bag bag1"></div><div class="bag bag2"></div><div class="bag bag3"></div></div>
  <div class="scanner" style="margin-top:10px;"></div>
  <div class="small-muted" style="margin-top:8px;">Bags move through the virtual X-ray station. Scan outcomes below are generated from synthetic simulation rules.</div>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.15, 1])
with left:
    st.markdown("### Simulated X-ray monitor")
    if st.session_state.last_scan:
        bag = st.session_state.last_scan
        status_color = "#36d399" if bag["status"] == "CLEAR" else "#ffb454"
        st.markdown(f"""
        <div class="xray">
          <div class="xray-bag"></div><div class="item item-a"></div><div class="item item-b"></div><div class="item item-c"></div><div class="scanline"></div>
        </div>
        <div style="display:flex;justify-content:space-between;margin-top:8px;">
          <span><b>{bag['id']}</b></span>
          <span style="color:{status_color};font-weight:800;">{bag['status']}</span>
        </div>
        <div class="small-muted">Synthetic X-ray illustration — not an actual scan or object-recognition result.</div>
        """, unsafe_allow_html=True)
        st.write("**Simulated contents:**", bag["contents"])
        st.write("**Screening note:**", bag["reason"])
    else:
        st.info("Start the simulation to generate the first virtual baggage scan.")

with right:
    st.markdown("### Manual inspection queue")
    pending = [b for b in st.session_state.bags if b["status"] == "REVIEW"]
    if pending:
        for b in pending[:6]:
            st.markdown(f"""<div class="panel"><b>{b['id']}</b> <span class="status-review"> • REVIEW</span><br><span class="small-muted">{b['time']} · {b['reason']}</span></div>""", unsafe_allow_html=True)
    else:
        st.success("No bags currently waiting for manual review.")

st.markdown("### Recent scan history")
if st.session_state.bags:
    rows = [{"Bag ID": b["id"], "Time": b["time"], "Simulated contents": b["contents"], "Result": b["status"], "Note": b["reason"]} for b in st.session_state.bags[:12]]
    st.dataframe(rows, use_container_width=True, hide_index=True)
else:
    st.info("No bags scanned yet. Keep the simulation running.")

with st.expander("Live event log"):
    if st.session_state.events:
        for event in st.session_state.events:
            st.write("• " + event)
    else:
        st.caption("Events will appear here after scans begin.")

if not running:
    st.warning("Simulation paused. Turn on 'Run live simulation' in the sidebar to continue.")

st.caption("Prototype limitation: CLEAR/REVIEW decisions are randomized for demonstration. This project does not identify real threats, infer intent, or replace trained airport security personnel.")

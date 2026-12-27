
import random
import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime

st.set_page_config(
    page_title="AI Airport Luggage Security",
    page_icon="🛄",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

defaults = {
    "bag_log": [],
    "bag_counter": 0,
    "clear_count": 0,
    "review_count": 0,
    "last_bag": None,
    "refresh_count": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.block-container {
    padding-top: 1rem;
    max-width: 1450px;
}

.metric-card {
    background: #142238;
    border: 1px solid #344963;
    border-radius: 12px;
    padding: 16px;
}

.metric-label {
    color: #aabbd0;
    font-size: 13px;
}

.metric-value {
    color: white;
    font-size: 28px;
    font-weight: 800;
}

.panel {
    background: #101d30;
    border: 1px solid #344963;
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 10px;
}

.good {
    color: #42d6a0;
    font-weight: bold;
}

.warning {
    color: #ffbd69;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.title("🛄 AI Airport Luggage Security System")

st.caption(
    "Virtual conveyor | X-ray monitor | "
    "Automated baggage screening simulation"
)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.header("Simulation Controls")

    running = st.toggle(
        "Start Simulation",
        value=True
    )

    speed = st.selectbox(
        "Conveyor Speed",
        ["Slow", "Normal", "Fast"],
        index=1
    )

    review_rate = st.slider(
        "Synthetic Review Rate (%)",
        5, 50, 20
    )

    if st.button("Reset Simulation"):

        for key in defaults:
            st.session_state.pop(key, None)

        st.rerun()

    st.divider()

    st.caption(
        "Synthetic educational simulation. "
        "Not certified airport screening software."
    )


# ---------------- BAG GENERATOR ----------------

def new_bag():

    st.session_state["bag_counter"] += 1

    bag_id = f"BAG-{st.session_state['bag_counter']:05d}"

    if random.randint(1, 100) <= review_rate:

        status = "REVIEW"
        note = random.choice([
            "Overlapping shapes",
            "Dense synthetic image cluster",
            "Unclear image outline"
        ])

        st.session_state["review_count"] += 1

    else:

        status = "CLEAR"
        note = "No simulated alert"

        st.session_state["clear_count"] += 1

    contents = random.choice([
        "Clothing and personal items",
        "Books and accessories",
        "Sports equipment",
        "Travel toiletries",
        "Mixed personal belongings"
    ])

    bag = {
        "Bag ID": bag_id,
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Status": status,
        "Contents": contents,
        "Screening Note": note
    }

    st.session_state["bag_log"].insert(0, bag)

    st.session_state["bag_log"] = (
        st.session_state["bag_log"][:40]
    )

    st.session_state["last_bag"] = bag


# ---------------- CONVEYOR ANIMATION ----------------

def show_conveyor():

    components.html("""
    <!DOCTYPE html>
    <html>
    <head>
    <style>

    * {
        box-sizing: border-box;
    }

    body {
        margin: 0;
        padding: 5px;
        background: transparent;
        font-family: Arial;
        color: white;
    }

    .heading {
        font-size: 18px;
        font-weight: bold;
        margin-bottom: 12px;
    }

    .belt {
        height: 105px;
        width: 100%;
        position: relative;
        overflow: hidden;
        border: 3px solid #526b88;
        border-radius: 12px;

        background: repeating-linear-gradient(
            90deg,
            #26374c 0px,
            #26374c 22px,
            #354b63 22px,
            #354b63 28px
        );
    }

    .bag {
        position: absolute;
        top: 23px;
        width: 65px;
        height: 55px;
        border-radius: 9px;
        background: linear-gradient(
            145deg,
            #dba96c,
            #966039
        );
        border: 3px solid #f0c38c;
    }

    .bag:before {
        content: "";
        position: absolute;
        top: -11px;
        left: 19px;
        width: 18px;
        height: 9px;
        border: 3px solid #f0c38c;
        border-bottom: 0;
        border-radius: 6px 6px 0 0;
    }

    .bag1 {
        animation: move1 8s linear infinite;
    }

    .bag2 {
        animation: move2 8s linear infinite;
    }

    .bag3 {
        animation: move3 8s linear infinite;
    }

    @keyframes move1 {
        from { left: -80px; }
        to { left: 105%; }
    }

    @keyframes move2 {
        from { left: -80px; }
        to { left: 105%; }
    }

    @keyframes move3 {
        from { left: -80px; }
        to { left: 105%; }
    }

    .scanner {
        height: 125px;
        margin-top: 12px;
        border: 2px solid #526b88;
        border-radius: 12px;

        background: linear-gradient(
            90deg,
            #14283c 0%,
            #14283c 40%,
            #16445b 40%,
            #16445b 60%,
            #14283c 60%
        );

        display: flex;
        justify-content: center;
        align-items: center;
        position: relative;
        overflow: hidden;
    }

    .scanner-window {
        width: 20%;
        height: 100%;
        border-left: 2px solid #52dfff;
        border-right: 2px solid #52dfff;
        background: rgba(54,207,255,0.12);
    }

    .scanner-text {
        position: absolute;
        top: 8px;
        font-size: 12px;
        color: #c8f3ff;
        letter-spacing: 2px;
        font-weight: bold;
    }

    .status {
        margin-top: 10px;
        color: #9eb0c6;
        font-size: 13px;
    }

    </style>
    </head>

    <body>

    <div class="heading">CONVEYOR LINE 01</div>

    <div class="belt">

        <div class="bag bag1"></div>
        <div class="bag bag2"></div>
        <div class="bag bag3"></div>

    </div>

    <div class="scanner">

        <div class="scanner-text">
            VIRTUAL X-RAY SCANNER
        </div>

        <div class="scanner-window"></div>

    </div>

    <div class="status">
        Virtual baggage continuously moving through scanner.
    </div>

    </body>
    </html>
    """, height=280, scrolling=False)


# ---------------- X-RAY MONITOR ----------------

def show_xray():

    components.html("""
    <!DOCTYPE html>
    <html>
    <head>
    <style>

    body {
        margin: 0;
        background: transparent;
    }

    .xray {
        height: 185px;
        background: #07111c;
        border: 1px solid #387087;
        border-radius: 12px;
        position: relative;
        overflow: hidden;
    }

    .shell {
        position: absolute;
        left: 8%;
        top: 25px;
        width: 84%;
        height: 130px;
        border: 2px solid #75d9ed;
        border-radius: 28px;
        background: rgba(33,128,166,.12);
    }

    .object1 {
        position: absolute;
        left: 25%;
        top: 60px;
        width: 55px;
        height: 25px;
        background: #f2a65a;
        transform: rotate(18deg);
    }

    .object2 {
        position: absolute;
        left: 52%;
        top: 45px;
        width: 25px;
        height: 75px;
        background: #b9e4c7;
    }

    .object3 {
        position: absolute;
        left: 70%;
        top: 85px;
        width: 45px;
        height: 25px;
        background: #e77c62;
    }

    .scanline {
        position: absolute;
        top: 0;
        bottom: 0;
        width: 3px;
        background: #66e7ff;
        box-shadow: 0 0 15px #66e7ff;
        animation: scan 3s linear infinite;
    }

    @keyframes scan {
        from { left: 5%; }
        to { left: 95%; }
    }

    </style>
    </head>

    <body>

    <div class="xray">

        <div class="shell"></div>

        <div class="object1"></div>
        <div class="object2"></div>
        <div class="object3"></div>

        <div class="scanline"></div>

    </div>

    </body>
    </html>
    """, height=195, scrolling=False)


# ---------------- DASHBOARD ----------------

def render_dashboard():

    total = st.session_state["bag_counter"]
    clear = st.session_state["clear_count"]
    review = st.session_state["review_count"]

    scanned = clear + review

    st.markdown("### Live Statistics")

    cols = st.columns(4)

    metrics = [
        ("BAGS RECEIVED", total),
        ("SCANNED", scanned),
        ("CLEAR", clear),
        ("REVIEW ALERTS", review)
    ]

    for col, (label, value) in zip(cols, metrics):

        with col:

            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("### Live Conveyor & Scanner")

    show_conveyor()

    left, right = st.columns(2)

    with left:

        st.markdown("### X-ray Monitor")

        current = st.session_state["last_bag"]

        if current:

            show_xray()

            css = (
                "good"
                if current["Status"] == "CLEAR"
                else "warning"
            )

            st.markdown(
                f"**{current['Bag ID']}** · "
                f"<span class='{css}'>"
                f"{current['Status']}</span>",
                unsafe_allow_html=True
            )

            st.write("Contents:", current["Contents"])
            st.write("Screening note:", current["Screening Note"])

        else:

            st.info("Waiting for first baggage scan.")

    with right:

        st.markdown("### Manual Inspection Queue")

        queue = [
            bag for bag in st.session_state["bag_log"]
            if bag["Status"] == "REVIEW"
        ]

        if queue:

            for bag in queue[:5]:

                st.markdown(
                    f"""
                    <div class="panel">
                        <b>{bag['Bag ID']}</b>
                        <span class="warning"> REVIEW</span>
                        <br>
                        {bag['Time']}
                        <br>
                        {bag['Screening Note']}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:

            st.success("No bags waiting for review.")

    st.markdown("### Recent Scan History")

    if st.session_state["bag_log"]:

        st.dataframe(
            st.session_state["bag_log"][:15],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No scans available yet.")

    with st.expander("Live Event Log"):

        for bag in st.session_state["bag_log"][:10]:

            st.write(
                f"{bag['Time']} | "
                f"{bag['Bag ID']} | "
                f"{bag['Status']}"
            )


# ---------------- LIVE REFRESH ----------------

if running:

    interval = {
        "Fast": 1.0,
        "Normal": 2.0,
        "Slow": 3.0
    }[speed]

    @st.fragment(run_every=interval)
    def live_app():

        st.session_state["refresh_count"] += 1

        if (
            st.session_state["refresh_count"] == 1
            or st.session_state["refresh_count"] % 2 == 0
        ):
            new_bag()

        render_dashboard()

    live_app()

else:

    render_dashboard()

    st.warning(
        "Simulation paused. Start it again from the sidebar."
    )


# ---------------- DISCLAIMER ----------------

st.divider()

st.caption(
    "Disclaimer: This is a visual educational simulation. "
    "CLEAR and REVIEW outcomes are randomized synthetic results. "
    "It does not analyse real X-ray images or detect actual prohibited items."
)

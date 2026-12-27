
import random
from datetime import datetime

import streamlit as st

st.set_page_config(
    page_title="Airport Luggage Security",
    page_icon="🛄",
    layout="wide"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
.block-container {padding-top:1rem; max-width:1450px;}

.metric {
    background:#142238;
    border:1px solid #344963;
    border-radius:12px;
    padding:15px;
}
.metric-label {color:#aabbd0;font-size:13px;}
.metric-value {font-size:28px;font-weight:800;color:white;}

.panel {
    background:#101d30;
    border:1px solid #344963;
    border-radius:12px;
    padding:15px;
    margin-bottom:10px;
}

.belt {
    height:100px;
    overflow:hidden;
    position:relative;
    border:2px solid #526b88;
    border-radius:12px;
    background:repeating-linear-gradient(
        90deg,#26374c 0 22px,#354b63 22px 28px
    );
}

.bag {
    position:absolute;
    top:22px;
    width:65px;
    height:52px;
    border-radius:9px;
    background:#c18a52;
    border:3px solid #edc18a;
}

.bag:before {
    content:"";
    position:absolute;
    top:-10px;
    left:20px;
    width:18px;
    height:9px;
    border:3px solid #edc18a;
    border-bottom:0;
    border-radius:6px 6px 0 0;
}

.bag1 {animation:move 7s linear infinite;left:-80px;}
.bag2 {animation:move 7s linear 2s infinite;left:-80px;}
.bag3 {animation:move 7s linear 4s infinite;left:-80px;}

@keyframes move {
    from {transform:translateX(0);}
    to {transform:translateX(1400px);}
}

.scanner {
    height:130px;
    margin-top:12px;
    border:2px solid #526b88;
    border-radius:12px;
    background:linear-gradient(
        90deg,#14283c 0 40%,#16445b 40% 60%,#14283c 60%
    );
    display:flex;
    justify-content:center;
    align-items:center;
    position:relative;
}

.scan-window {
    width:20%;
    height:100%;
    background:#36cfff22;
    border-left:2px solid #52dfff;
    border-right:2px solid #52dfff;
}

.xray {
    height:180px;
    background:#07111c;
    border:1px solid #387087;
    border-radius:12px;
    position:relative;
    overflow:hidden;
}

.xray-shell {
    position:absolute;
    left:8%;
    top:25px;
    width:84%;
    height:130px;
    border:2px solid #75d9ed;
    border-radius:28px;
}

.object1 {
    position:absolute;
    left:25%;
    top:60px;
    width:55px;
    height:25px;
    background:#f2a65a;
}

.object2 {
    position:absolute;
    left:52%;
    top:45px;
    width:25px;
    height:75px;
    background:#b9e4c7;
}

.object3 {
    position:absolute;
    left:70%;
    top:85px;
    width:45px;
    height:25px;
    background:#e77c62;
}

.scanline {
    position:absolute;
    top:0;
    bottom:0;
    width:3px;
    background:#66e7ff;
    box-shadow:0 0 15px #66e7ff;
    animation:scan 3s linear infinite;
}

@keyframes scan {
    from {left:5%;}
    to {left:95%;}
}

.good {color:#42d6a0;font-weight:bold;}
.warning {color:#ffbd69;font-weight:bold;}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.title("🛄 AI Airport Luggage Security System")
st.caption(
    "Virtual conveyor belt | X-ray simulation | "
    "Automated screening dashboard"
)


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.header("Simulation Controls")

    running = st.toggle(
        "Start simulation",
        value=True
    )

    speed = st.selectbox(
        "Conveyor speed",
        ["Slow", "Normal", "Fast"],
        index=1
    )

    review_rate = st.slider(
        "Synthetic review rate (%)",
        5, 50, 20
    )

    if st.button("Reset Simulation"):
        for key in [
            "bag_log",
            "bag_counter",
            "clear_count",
            "review_count",
            "last_bag",
            "refresh_count"
        ]:
            st.session_state.pop(key, None)

        st.rerun()

    st.divider()

    st.caption(
        "This is a synthetic educational simulation, "
        "not certified airport security software."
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


# ---------------- BAG GENERATOR ----------------

def new_bag():

    st.session_state["bag_counter"] += 1

    bag_id = f"BAG-{st.session_state['bag_counter']:05d}"

    status = (
        "REVIEW"
        if random.randint(1, 100) <= review_rate
        else "CLEAR"
    )

    contents = random.choice([
        "Clothing and personal items",
        "Books and accessories",
        "Sports equipment",
        "Travel toiletries",
        "Mixed personal belongings"
    ])

    if status == "REVIEW":

        note = random.choice([
            "Overlapping shapes",
            "Dense object cluster",
            "Unclear synthetic image"
        ])

        st.session_state["review_count"] += 1

    else:

        note = "No simulated alert"

        st.session_state["clear_count"] += 1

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


# ---------------- LIVE SIMULATION ----------------

interval = {
    "Fast": 1000,
    "Normal": 1800,
    "Slow": 2800
}[speed]

if running:

    # Use Streamlit's built-in fragment refresh.
    @st.fragment(run_every=interval / 1000)
    def live_simulation():

        st.session_state["refresh_count"] += 1

        if (
            st.session_state["refresh_count"] == 1
            or st.session_state["refresh_count"] % 2 == 0
        ):
            new_bag()

        render_dashboard()

    def_placeholder = None

else:

    def live_simulation():
        render_dashboard()


# ---------------- DASHBOARD ----------------

def render_dashboard():

    total = st.session_state["bag_counter"]
    clear = st.session_state["clear_count"]
    review = st.session_state["review_count"]

    scanned = clear + review

    st.markdown("### Live Statistics")

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        ("BAGS RECEIVED", total),
        ("SCANNED", scanned),
        ("CLEAR", clear),
        ("REVIEW ALERTS", review)
    ]

    for col, (label, value) in zip(
        [c1, c2, c3, c4], metrics
    ):

        with col:
            st.markdown(
                f"""
                <div class="metric">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    # Conveyor

    st.markdown("### Virtual Conveyor Belt")

    st.markdown("""
    <div class="panel">
        <b>CONVEYOR LINE 01</b>

        <div class="belt">
            <div class="bag bag1"></div>
            <div class="bag bag2"></div>
            <div class="bag bag3"></div>
        </div>

        <div class="scanner">
            <div class="scan-window"></div>
        </div>

        <p style="color:#9eb0c6">
            Virtual baggage moving through the scanner.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # X-ray and queue

    left, right = st.columns(2)

    with left:

        st.markdown("### X-ray Monitor")

        current = st.session_state["last_bag"]

        if current:

            st.markdown("""
            <div class="xray">
                <div class="xray-shell"></div>
                <div class="object1"></div>
                <div class="object2"></div>
                <div class="object3"></div>
                <div class="scanline"></div>
            </div>
            """, unsafe_allow_html=True)

            css_class = (
                "good"
                if current["Status"] == "CLEAR"
                else "warning"
            )

            st.markdown(
                f"**{current['Bag ID']}** · "
                f"<span class='{css_class}'>"
                f"{current['Status']}</span>",
                unsafe_allow_html=True
            )

            st.write("Contents:", current["Contents"])
            st.write("Note:", current["Screening Note"])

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
                        <span style="color:#9eb0c6">
                            {bag['Time']} · {bag['Screening Note']}
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:

            st.success("No bags waiting for review.")

    # History

    st.markdown("### Recent Scan History")

    if st.session_state["bag_log"]:

        st.dataframe(
            st.session_state["bag_log"][:15],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No scans available yet.")

    # Event log

    with st.expander("Live Event Log"):

        for bag in st.session_state["bag_log"][:10]:

            st.write(
                f"{bag['Time']} | "
                f"{bag['Bag ID']} | "
                f"{bag['Status']}"
            )


# ---------------- RUN ----------------

live_simulation()

st.caption(
    "Disclaimer: Screening outcomes are randomized demo results. "
    "The X-ray graphic is illustrative and does not analyse actual "
    "baggage images or detect real prohibited items."
)


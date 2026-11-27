from datetime import datetime

import pandas as pd
import plotly.express as px
import streamlit as st

from database import (
    init_db,
    add_target,
    get_targets,
    delete_target,
    get_latest_statuses,
    get_history,
    get_summary,
    save_result,
)
from monitor import check_target


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="NetWatch | Network Intelligence",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================================
# 2. HTML RENDERING HELPER
# ==========================================================

def render_html(markup: str):
    """
    Strip leading indentation from every line before rendering HTML.
    Prevents Streamlit from interpreting indented HTML lines as code blocks.
    """
    cleaned = "\n".join(line.strip() for line in markup.strip().splitlines())
    st.markdown(cleaned, unsafe_allow_html=True)


# ==========================================================
# 3. COSMIC VIOLET GLASSMORPHIC UI THEME
# ==========================================================

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --bg-void: #0a0817;
    --bg-indigo: #161130;
    --glass-card: rgba(27, 22, 54, 0.56);
    --glass-hover: rgba(42, 34, 82, 0.72);
    --border-glow: rgba(164, 149, 255, 0.24);
    --accent-violet: #7c65f6;
    --accent-soft: #b2a4ff;
    --text-primary: #f4f2ff;
    --text-muted: #9c96bd;
}

/* Main cosmic dark radial background */
.stApp {
    background:
        radial-gradient(circle at 18% 12%, rgba(114, 92, 235, 0.26) 0%, transparent 42%),
        radial-gradient(circle at 82% 85%, rgba(88, 69, 196, 0.20) 0%, transparent 45%),
        linear-gradient(145deg, #0e0b21 0%, #090714 100%);
    color: var(--text-primary);
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* Remove Streamlit default top bar */
header[data-testid="stHeader"],
[data-testid="stToolbar"] {
    display: none !important;
}

/* Main content container */
.block-container {
    padding-top: 1.6rem !important;
    padding-bottom: 3rem !important;
    max-width: 1480px;
}

/* ==========================================================
   LEFT SIDEBAR (MATCHING REFERENCE SIDEBAR)
   ========================================================== */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        rgba(33, 27, 68, 0.92) 0%,
        rgba(17, 14, 38, 0.96) 100%
    );
    border-right: 1px solid rgba(164, 149, 255, 0.22);
    box-shadow: 4px 0 28px rgba(8, 6, 20, 0.55);
}

[data-testid="stSidebar"] * {
    color: #f4f2ff;
    box-sizing: border-box;
}

[data-testid="stSidebarHeader"] {
    display: none !important;
}

[data-testid="stSidebarUserContent"] {
    padding: 1.4rem 1.15rem 1.5rem 1.15rem !important;
}

[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 1.1rem !important;
}

/* Top Brand Header (Clean, borderless like reference) */
.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 2px 6px 6px 6px;
}

.brand-logo {
    width: 34px;
    height: 34px;
    border-radius: 10px;
    background: radial-gradient(circle at 30% 30%, rgba(164, 149, 255, 0.35), rgba(124, 101, 246, 0.12));
    border: 1px solid rgba(185, 173, 255, 0.45);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 0 16px rgba(124, 101, 246, 0.35);
    flex-shrink: 0;
}

.brand-title {
    font-size: 20px;
    font-weight: 700;
    letter-spacing: -0.3px;
    color: #f4f2ff;
    line-height: 1.1;
}

/* Borderless Navigation List with Glowing Active Pill */
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] {
    display: none !important;
}

[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 6px !important;
    width: 100%;
}

/* Hide default radio circles */
[data-testid="stSidebar"] div[role="radiogroup"] > label > div:first-child {
    display: none !important;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label {
    width: 100%;
    background: transparent;
    border: 1px solid transparent;
    border-radius: 14px;
    padding: 10px 16px !important;
    margin: 0 !important;
    transition: all 0.22s ease;
    cursor: pointer;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label p {
    font-size: 14px !important;
    font-weight: 500 !important;
    color: #b4aed4 !important;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
    background: rgba(139, 121, 247, 0.14);
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:hover p {
    color: #ffffff !important;
}

/* Active Selected Pill (Glowing Violet Glass Pill like "Home") */
[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
    background: linear-gradient(
        90deg,
        rgba(134, 115, 250, 0.52) 0%,
        rgba(108, 90, 224, 0.25) 100%
    ) !important;
    border: 1px solid rgba(189, 178, 255, 0.55) !important;
    box-shadow:
        0 0 22px rgba(124, 101, 246, 0.38),
        inset 0 1px 1px rgba(255, 255, 255, 0.25) !important;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) p {
    color: #ffffff !important;
    font-weight: 600 !important;
}

/* Subtle Sidebar Divider */
.sidebar-divider {
    height: 1px;
    background: linear-gradient(
        90deg,
        rgba(164, 149, 255, 0.28),
        rgba(164, 149, 255, 0.05)
    );
    margin: 4px 0;
}

/* Recent Activity / Monitored Targets Feed (like "Recent Chats") */
.recent-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0 6px;
    margin-bottom: 10px;
}

.recent-header span {
    font-size: 12px;
    font-weight: 600;
    color: #a9a2cc;
}

.recent-item {
    padding: 7px 8px;
    border-radius: 10px;
    transition: background 0.2s ease;
    margin-bottom: 4px;
}

.recent-item:hover {
    background: rgba(139, 121, 247, 0.12);
}

.recent-name {
    display: flex;
    align-items: center;
    font-size: 13px;
    font-weight: 500;
    color: #eae7ff;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.recent-sub {
    font-size: 11px;
    color: #7d76a3;
    margin-left: 16px;
    margin-top: 2px;
}

/* Bottom Pill Button (Matching "View all chats ->" pill) */
[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    border-radius: 999px !important;
    border: 1px solid rgba(178, 164, 255, 0.35) !important;
    background: linear-gradient(
        180deg,
        rgba(46, 39, 89, 0.85) 0%,
        rgba(28, 23, 56, 0.9) 100%
    ) !important;
    color: #f4f2ff !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    padding: 0.62rem 1.1rem !important;
    box-shadow:
        0 4px 18px rgba(10, 8, 26, 0.45),
        inset 0 1px 0 rgba(255, 255, 255, 0.16) !important;
    transition: all 0.22s ease !important;
}

[data-testid="stSidebar"] .stButton > button:hover {
    border-color: rgba(208, 198, 255, 0.75) !important;
    background: linear-gradient(
        180deg,
        rgba(124, 101, 246, 0.45) 0%,
        rgba(56, 46, 110, 0.9) 100%
    ) !important;
    box-shadow: 0 0 22px rgba(124, 101, 246, 0.42) !important;
}

/* ==========================================================
   MAIN CONTENT GLASS CARDS & COMPONENTS
   ========================================================== */

.hero {
    padding: 28px 30px;
    border: 1px solid rgba(178, 164, 255, 0.26);
    border-radius: 20px;
    background: linear-gradient(
        135deg,
        rgba(44, 36, 86, 0.62) 0%,
        rgba(21, 17, 44, 0.75) 100%
    );
    backdrop-filter: blur(14px);
    box-shadow:
        0 10px 32px rgba(6, 5, 16, 0.45),
        inset 0 1px 0 rgba(255, 255, 255, 0.12);
    margin-bottom: 22px;
}

.eyebrow {
    color: #b2a4ff;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero h1 {
    font-size: 32px;
    margin: 8px 0 6px;
    font-weight: 700;
    color: #f4f2ff;
    letter-spacing: -0.4px;
}

.hero p {
    color: #a9a2cc;
    margin: 0;
    font-size: 14px;
}

/* Glassmorphic Metric Cards */
.metric {
    background: linear-gradient(
        160deg,
        rgba(38, 31, 74, 0.65) 0%,
        rgba(20, 16, 42, 0.78) 100%
    );
    border: 1px solid rgba(164, 149, 255, 0.24);
    border-radius: 18px;
    padding: 20px 22px;
    min-height: 122px;
    box-shadow:
        0 8px 24px rgba(6, 5, 16, 0.35),
        inset 0 1px 0 rgba(255, 255, 255, 0.1);
    transition: all 0.22s ease;
}

.metric:hover {
    border-color: rgba(189, 178, 255, 0.5);
    box-shadow: 0 0 24px rgba(124, 101, 246, 0.22);
    transform: translateY(-2px);
}

.metric .label {
    color: #9c96bd;
    font-size: 11px;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    font-weight: 600;
}

.metric .value {
    color: #f4f2ff;
    font-size: 30px;
    font-weight: 700;
    margin-top: 10px;
}

.metric .sub {
    color: #b2a4ff;
    font-size: 11.5px;
    margin-top: 4px;
}

/* Section Headings */
.section-title {
    color: #f4f2ff;
    font-size: 16px;
    font-weight: 700;
    margin: 24px 0 14px;
    letter-spacing: -0.2px;
}

/* Target Health Glass Cards */
.status-card {
    background: rgba(29, 24, 58, 0.6);
    border: 1px solid rgba(164, 149, 255, 0.22);
    border-radius: 16px;
    padding: 17px 20px;
    margin-bottom: 12px;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08);
    transition: all 0.22s ease;
}

.status-card:hover {
    border-color: rgba(189, 178, 255, 0.52);
    background: rgba(42, 35, 82, 0.72);
    box-shadow: 0 0 22px rgba(124, 101, 246, 0.22);
    transform: translateY(-2px);
}

/* Status Indicators */
.status-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 9px;
    flex-shrink: 0;
}

.up {
    background: #6ee7b7;
    box-shadow: 0 0 10px #6ee7b7;
}

.down {
    background: #fb7185;
    box-shadow: 0 0 10px #fb7185;
}

.warn {
    background: #fcd34d;
    box-shadow: 0 0 8px rgba(252, 211, 77, 0.6);
}

.small-muted {
    color: #9c96bd;
    font-size: 12px;
}

/* Main Area Buttons */
.stDownloadButton > button,
.stFormSubmitButton > button,
.main .stButton > button {
    border-radius: 12px;
    border: 1px solid rgba(189, 178, 255, 0.45);
    background: linear-gradient(135deg, rgba(124, 101, 246, 0.65), rgba(88, 69, 196, 0.65));
    color: #ffffff;
    font-weight: 600;
    padding: 0.55rem 1.1rem;
    box-shadow: 0 0 16px rgba(124, 101, 246, 0.28);
    transition: all 0.2s ease;
}

.stDownloadButton > button:hover,
.stFormSubmitButton > button:hover,
.main .stButton > button:hover {
    border-color: #ffffff;
    background: linear-gradient(135deg, #8b75ff, #6c56e0);
    box-shadow: 0 0 22px rgba(139, 117, 255, 0.5);
}

/* Inputs & Expanders */
.stTextInput input {
    background: rgba(18, 14, 38, 0.85) !important;
    color: #f4f2ff !important;
    border: 1px solid rgba(164, 149, 255, 0.3) !important;
    border-radius: 12px !important;
}

.stSelectbox div[data-baseweb="select"] {
    background: rgba(18, 14, 38, 0.85) !important;
    color: #f4f2ff !important;
    border-radius: 12px !important;
}

div[data-testid="stExpander"] {
    background: rgba(29, 24, 58, 0.62);
    border: 1px solid rgba(164, 149, 255, 0.25);
    border-radius: 16px;
}

/* DataFrames */
div[data-testid="stDataFrame"] {
    border: 1px solid rgba(164, 149, 255, 0.25);
    border-radius: 14px;
    overflow: hidden;
}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# ==========================================================
# 4. DATABASE INITIALIZATION
# ==========================================================

init_db()


# ==========================================================
# 5. HELPER FUNCTIONS
# ==========================================================

def fmt_time(value):
    if not value:
        return "—"
    try:
        return datetime.fromisoformat(str(value)).strftime("%d %b, %H:%M:%S")
    except Exception:
        return str(value)


def show_hero(kicker, title, description):
    render_html(f"""
        <div class="hero">
            <div class="eyebrow">{kicker}</div>
            <h1>{title}</h1>
            <p>{description}</p>
        </div>
    """)


# ==========================================================
# 6. FETCH DASHBOARD DATA
# ==========================================================

targets = get_targets()
latest = get_latest_statuses()
summary = get_summary()


# ==========================================================
# 7. LEFT SIDEBAR (REFERENCE UI STYLE)
# ==========================================================

with st.sidebar:
    render_html("""
        <div class="sidebar-brand">
            <div class="brand-logo">
                <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#f4f2ff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
                    <circle cx="12" cy="12" r="2.5"></circle>
                    <path d="M16.24 7.76a6 6 0 0 1 0 8.49"></path>
                    <path d="M7.76 16.24a6 6 0 0 1 0-8.49"></path>
                    <path d="M19.07 4.93a10 10 0 0 1 0 14.14"></path>
                    <path d="M4.93 19.07a10 10 0 0 1 0-14.14"></path>
                </svg>
            </div>
            <div class="brand-title">NetWatch</div>
        </div>
    """)

    page = st.radio(
        "Navigation",
        ["Overview", "Targets", "History", "About"],
        label_visibility="collapsed",
    )

    render_html('<div class="sidebar-divider"></div>')

    # Recent Targets Feed (mirrors "Recent Chats" section in reference)
    recent_items_html = """
        <div>
            <div class="recent-header">
                <span>Monitored Endpoints</span>
                <span style="color:#b2a4ff;">● Ready</span>
            </div>
    """

    if targets:
        for t in targets[:5]:
            st_info = latest.get(t["id"])
            if st_info is None:
                dot = "warn"
                sub_text = "Pending check"
            elif st_info.get("is_up"):
                dot = "up"
                lat = f"{st_info['latency_ms']:.0f} ms" if st_info.get("latency_ms") is not None else "Online"
                sub_text = f"Online · {lat}"
            else:
                dot = "down"
                sub_text = "Offline"

            recent_items_html += f"""
                <div class="recent-item">
                    <div class="recent-name">
                        <span class="status-dot {dot}"></span>
                        <span>{t["name"]}</span>
                    </div>
                    <div class="recent-sub">{sub_text}</div>
                </div>
            """
    else:
        recent_items_html += """
            <div class="recent-item">
                <div class="recent-sub" style="margin-left:6px;">No endpoints added yet</div>
            </div>
        """

    recent_items_html += "</div>"
    render_html(recent_items_html)

    # Bottom Pill Button (mirrors "View all chats ->" pill in reference)
    if st.button("Run checks now  →", use_container_width=True):
        targets_to_check = get_targets()

        if not targets_to_check:
            st.warning("Add a target first.")
        else:
            progress = st.progress(0, text="Checking targets...")

            for index, target in enumerate(targets_to_check):
                result = check_target(
                    target["target_type"],
                    target["address"],
                    target["timeout"],
                )
                save_result(target["id"], result)

                progress.progress(
                    (index + 1) / len(targets_to_check),
                    text=f"Checked {target['name']}",
                )

            st.success("All checks completed.")
            st.rerun()


# ==========================================================
# 8. OVERVIEW PAGE (CLEAN SINGLE-AREA DASHBOARD, NO RIGHT PANEL)
# ==========================================================

if page == "Overview":
    show_hero(
        "LIVE NETWORK OPERATIONS / LOCAL INSTANCE",
        "Network overview",
        "Visibility into website availability, endpoint reachability and response performance.",
    )

    total = summary.get("total", 0)
    online = summary.get("online", 0)
    offline = max(total - online, 0)
    availability = (online / total * 100) if total else 0.0

    metrics = [
        ("MONITORED TARGETS", str(total), "Configured endpoints"),
        ("ONLINE NOW", str(online), "Latest successful checks"),
        ("OFFLINE / ERROR", str(offline), "Needs attention"),
        ("AVAILABILITY", f"{availability:.1f}%", "Based on latest status"),
    ]

    columns = st.columns(4)

    for column, (label, value, sub) in zip(columns, metrics):
        with column:
            render_html(f"""
                <div class="metric">
                    <div class="label">{label}</div>
                    <div class="value">{value}</div>
                    <div class="sub">{sub}</div>
                </div>
            """)

    render_html('<div class="section-title">Target health</div>')

    if not targets:
        st.info(
            "No targets configured yet. "
            "Open Targets to add a website or local network device."
        )
    else:
        for target in targets:
            status = latest.get(target["id"])
            is_up = bool(status and status.get("is_up"))

            if status is None:
                state = "NOT CHECKED"
                dot_class = "warn"
                state_color = "#fcd34d"
            elif is_up:
                state = "ONLINE"
                dot_class = "up"
                state_color = "#6ee7b7"
            else:
                state = "OFFLINE"
                dot_class = "down"
                state_color = "#fb7185"

            latency = (
                f'{status["latency_ms"]:.0f} ms'
                if status and status.get("latency_ms") is not None
                else "—"
            )

            checked = (
                fmt_time(status.get("checked_at"))
                if status
                else "Not checked yet"
            )

            render_html(f"""
                <div class="status-card">
                    <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
                        <div>
                            <span class="status-dot {dot_class}"></span>
                            <b style="color:#f4f2ff;">{target["name"]}</b>
                            <div class="small-muted" style="margin:6px 0 0 17px;">
                                {target["target_type"].upper()} · {target["address"]}
                            </div>
                        </div>
                        <div style="text-align:right;">
                            <b style="color:{state_color};">{state}</b>
                            <div class="small-muted">
                                {latency} · {checked}
                            </div>
                        </div>
                    </div>
                </div>
            """)

    render_html('<div class="section-title">Response time trend</div>')

    history = get_history(hours=24)

    if history:
        df = pd.DataFrame(history)
        df["checked_at"] = pd.to_datetime(df["checked_at"], errors="coerce")
        df = df[df["latency_ms"].notna() & df["checked_at"].notna()]

        if not df.empty:
            fig = px.line(
                df,
                x="checked_at",
                y="latency_ms",
                color="name",
                markers=True,
                color_discrete_sequence=[
                    "#a78bfa",
                    "#6ee7b7",
                    "#f472b6",
                    "#60a5fa",
                    "#fcd34d",
                ],
                labels={
                    "checked_at": "Time",
                    "latency_ms": "Latency (ms)",
                    "name": "Target",
                },
            )

            fig.update_layout(
                paper_bgcolor="rgba(27, 22, 54, 0.56)",
                plot_bgcolor="rgba(14, 11, 33, 0.65)",
                font_color="#f4f2ff",
                legend_title_text="",
                margin=dict(l=14, r=14, t=22, b=14),
                xaxis=dict(gridcolor="rgba(164, 149, 255, 0.16)"),
                yaxis=dict(gridcolor="rgba(164, 149, 255, 0.16)"),
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.caption("Latency history will appear after successful checks.")
    else:
        st.caption("Run checks to start building response-time history.")


# ==========================================================
# 9. TARGETS PAGE
# ==========================================================

elif page == "Targets":
    show_hero(
        "ASSET CONFIGURATION",
        "Monitor targets",
        "Add websites and devices on your local network.",
    )

    with st.expander("＋ Add a new target", expanded=not bool(targets)):
        with st.form("add_target", clear_on_submit=True):
            name = st.text_input(
                "Display name",
                placeholder="Example: Main router",
            )
            target_type = st.selectbox(
                "Target type",
                ["website", "host"],
            )
            address = st.text_input(
                "Address",
                placeholder="https://example.com or 192.168.1.1",
            )
            timeout = st.slider(
                "Timeout (seconds)",
                1,
                15,
                5,
            )

            submitted = st.form_submit_button("Add target")

            if submitted:
                try:
                    add_target(name, target_type, address, timeout)
                    st.success("Target added successfully.")
                    st.rerun()
                except ValueError as error:
                    st.error(str(error))

    render_html('<div class="section-title">Configured targets</div>')

    if targets:
        for target in targets:
            col1, col2, col3 = st.columns([5, 2, 1])

            with col1:
                st.markdown(
                    f'**{target["name"]}**  \n'
                    f'`{target["address"]}`'
                )

            with col2:
                st.caption(
                    f'{target["target_type"].title()} · '
                    f'{target["timeout"]}s timeout'
                )

            with col3:
                if st.button("Remove", key=f'del_{target["id"]}'):
                    delete_target(target["id"])
                    st.rerun()
    else:
        st.info("Your target list is empty.")


# ==========================================================
# 10. HISTORY PAGE
# ==========================================================

elif page == "History":
    show_hero(
        "OBSERVABILITY / EVENT LOG",
        "Check history",
        "Review recent availability and latency measurements.",
    )

    hours = st.select_slider(
        "Time window",
        options=[1, 6, 12, 24, 48, 168],
        value=24,
        format_func=lambda x: f"{x} hours" if x < 168 else "7 days",
    )

    rows = get_history(hours=hours)

    if rows:
        df = pd.DataFrame(rows)

        df["checked_at"] = pd.to_datetime(
            df["checked_at"], errors="coerce"
        ).dt.strftime("%d %b %Y %H:%M:%S")

        df["status"] = df["is_up"].map({
            1: "ONLINE",
            0: "OFFLINE",
        })

        df = df[
            [
                "checked_at",
                "name",
                "target_type",
                "address",
                "status",
                "latency_ms",
                "message",
            ]
        ]

        df.columns = [
            "Checked at",
            "Target",
            "Type",
            "Address",
            "Status",
            "Latency (ms)",
            "Result",
        ]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
        )

        st.download_button(
            "Download CSV",
            df.to_csv(index=False).encode("utf-8"),
            "netwatch-history.csv",
            "text/csv",
        )
    else:
        st.info(
            "No history in this time window. "
            "Run a check from the sidebar."
        )


# ==========================================================
# 11. ABOUT PAGE
# ==========================================================

elif page == "About":
    show_hero(
        "PROJECT INFORMATION",
        "About NetWatch",
        "A lightweight network monitoring dashboard built with Python and Streamlit.",
    )

    st.subheader("What it monitors")
    st.markdown("""
    - **Website checks:** HTTP/HTTPS reachability, status code and response time.
    - **Local network checks:** ICMP ping reachability for routers, computers, printers and other LAN devices.
    - **History:** SQLite-backed monitoring records, response-time charts and CSV export.
    - **Dashboard:** Latest status, availability snapshot and per-target health.
    """)

    st.subheader("Technology stack")
    col1, col2, col3 = st.columns(3)
    col1.info("Python + Streamlit")
    col2.info("SQLite Database")
    col3.info("Plotly Analytics")

    st.subheader("Suggested demonstration")
    st.markdown("""
    1. Add `https://www.google.com` as a website.
    2. Add your router IP as a host.
    3. Click **Run checks now**.
    4. View the monitoring dashboard.
    5. Open History and download the CSV report.

    **Important:** Host checks use your computer's ping utility.
    Some devices block ICMP requests even when they are functioning normally.
    Website checks measure availability from the computer running NetWatch.
    """)
import base64
from pathlib import Path
from services.persistence.exercise_repository import get_or_create_user
import streamlit as st

BG_PATH = Path(__file__).parent / "gym_background.jpg"

@st.cache_resource
def bg_b64() -> str:
    return base64.b64encode(BG_PATH.read_bytes()).decode()

# ---------- icons (inline SVG data URIs) ----------
def svg_uri(path: str) -> str:
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24' "
           f"fill='none' stroke='white' stroke-width='1.8' stroke-linecap='round' "
           f"stroke-linejoin='round'>{path}</svg>")
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


USER_ICON = svg_uri("<circle cx='12' cy='8' r='4'/><path d='M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7'/>")
LOCK_ICON = svg_uri("<rect x='4' y='11' width='16' height='10' rx='2'/>"
                    "<path d='M8 11V8a4 4 0 0 1 8 0v3'/><circle cx='12' cy='16' r='1'/>")
MAIL_ICON = svg_uri("<rect x='3' y='5' width='18' height='14' rx='2'/><path d='m3 7 9 6 9-6'/>")

# ---------- CSS ----------
CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,500;0,700;0,800;1,800;1,900&display=swap');

html, body, [class*="st-"], .stApp {{ font-family: 'Montserrat', sans-serif; }}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"],
header[data-testid="stHeader"], footer, #MainMenu, [data-testid="stToolbar"] {{ display: none !important; }}

/* background image + dark vignette */
.stApp {{
  background:
    radial-gradient(ellipse at center, rgba(0,0,0,.05) 0%, rgba(0,0,0,.6) 100%),
    linear-gradient(rgba(0,0,0,.30), rgba(0,0,0,.30)),
    url("data:image/jpeg;base64,{bg_b64()}") center / cover no-repeat fixed;
}}

/* the glass card = main block container */
[data-testid="stMainBlockContainer"] {{
  position: relative; overflow: hidden;
  max-width: 940px; margin: 5vh auto 0 auto;
  padding: 2.2rem 4.6rem 2.2rem 4.6rem !important;
  border-radius: 38px;
  border: 1.5px solid rgba(255, 45, 45, .75);
  background: linear-gradient(160deg, rgba(40,6,8,.62), rgba(8,8,10,.82) 45%, rgba(8,8,10,.88));
  backdrop-filter: blur(14px) saturate(1.1);
  -webkit-backdrop-filter: blur(14px) saturate(1.1);
  box-shadow: 0 0 0 1px rgba(255,255,255,.04) inset, 0 0 45px rgba(255,30,30,.35),
              0 30px 80px rgba(0,0,0,.7);
}}
/* diagonal red corner stripes */
[data-testid="stMainBlockContainer"]::before,
[data-testid="stMainBlockContainer"]::after {{
  content: ""; position: absolute; width: 190px; height: 190px; pointer-events: none; z-index: 0;
}}
[data-testid="stMainBlockContainer"]::before {{
  top: 0; left: 0;
  background: linear-gradient(135deg, #e50f0f 0 24%, transparent 24% 33%, rgba(229,15,15,.55) 33% 41%, transparent 41%);
}}
[data-testid="stMainBlockContainer"]::after {{
  bottom: 0; right: 0;
  background: linear-gradient(315deg, #e50f0f 0 24%, transparent 24% 33%, rgba(229,15,15,.55) 33% 41%, transparent 41%);
}}
[data-testid="stMainBlockContainer"] > div {{ position: relative; z-index: 1; }}

/* logo + headings */
.brand {{ text-align: center; margin-top: .2rem; }}
.brand svg {{ width: 330px; height: auto; display: block; margin: 0 auto -6px auto;
              filter: drop-shadow(0 4px 12px rgba(0,0,0,.6)); }}
.brand h1 {{ margin: 0; padding: 0; font-size: 3.4rem; font-weight: 900; font-style: italic;
             letter-spacing: -1px; line-height: 1.05; color: #f2f2f2;
             text-shadow: 0 3px 10px rgba(0,0,0,.7); }}
.brand h1 .ai {{ color: #e8141c; }}
.tagline {{ display: flex; align-items: center; justify-content: center; gap: 14px;
            font-style: italic; font-weight: 500; font-size: 1.05rem; color: #eee; margin-top: .2rem; }}
.tagline::before, .tagline::after {{ content: ""; height: 2px; width: 70px; background: #e8141c; }}
.tagline b {{ color: #fff; font-weight: 700; }}
.welcome {{ text-align: center; margin: 1.3rem 0 1.3rem 0; }}
.welcome h2 {{ margin: 0; padding: 0; font-size: 2.1rem; font-weight: 800; color: #fff; }}
.welcome p  {{ margin: .15rem 0 0 0; font-size: 1.02rem; color: #f0f0f0; }}

/* inputs */
div[data-baseweb="input"], div[data-baseweb="base-input"] {{
  background: rgba(30,30,34,.78) !important; border-radius: 18px !important;
  border: 1.5px solid rgba(255,255,255,.22) !important;
}}
div[data-baseweb="input"]:focus-within {{
  border-color: #ff2d2d !important; box-shadow: 0 0 0 3px rgba(255,45,45,.25);
}}
div[data-testid="stTextInput"] input {{
  height: 62px; font-size: 1.05rem; color: #fff; background-color: transparent !important;
  padding-left: 76px !important;
  background-repeat: no-repeat !important;
  background-size: 26px 26px, 1.5px 60% !important;
  background-position: 22px center, 62px center !important;
}}
div[data-testid="stTextInput"] input::placeholder {{ color: rgba(255,255,255,.55); }}
div[data-testid="stTextInput"] div[data-baseweb="input"] > div:last-child {{ background: transparent !important; }}
div[data-testid="stTextInput"] svg {{ color: rgba(255,255,255,.75); }}
.st-key-username input, .st-key-su_username input {{
  background-image: url("{USER_ICON}"), linear-gradient(rgba(255,255,255,.2), rgba(255,255,255,.2)) !important; }}
.st-key-password input, .st-key-su_password input, .st-key-su_password2 input {{
  background-image: url("{LOCK_ICON}"), linear-gradient(rgba(255,255,255,.2), rgba(255,255,255,.2)) !important; }}
.st-key-su_email input, .st-key-fp_email input {{
  background-image: url("{MAIL_ICON}"), linear-gradient(rgba(255,255,255,.2), rgba(255,255,255,.2)) !important; }}

/* checkbox row */
[data-testid="stCheckbox"] p {{ font-size: .98rem; color: #fff; }}
.st-key-forgot {{ display: flex; justify-content: flex-end; }}
.st-key-forgot button, .st-key-back button {{
  background: none !important; border: none !important; box-shadow: none !important;
  color: #ff2d2d !important; padding: 0 !important; min-height: 0 !important; }}
.st-key-forgot button p, .st-key-back button p {{ color: #ff2d2d !important; font-size: .98rem; font-weight: 500; }}
.st-key-forgot button:hover p, .st-key-back button:hover p {{ text-decoration: underline; }}

/* primary CTA */
button[kind="primary"], [data-testid="stBaseButton-primary"] {{
  width: 100%; height: 66px; border-radius: 18px; border: 1px solid rgba(255,120,120,.6);
  background: linear-gradient(180deg, #ff2b2b 0%, #d60f12 55%, #b30a0d 100%);
  box-shadow: 0 8px 26px rgba(255,20,20,.45), inset 0 1px 0 rgba(255,255,255,.35);
  transition: transform .15s, box-shadow .15s, filter .15s;
}}
button[kind="primary"] p, [data-testid="stBaseButton-primary"] p {{
  font-size: 1.3rem; font-weight: 700; color: #fff; letter-spacing: .3px; }}
button[kind="primary"]:hover, [data-testid="stBaseButton-primary"]:hover {{
  transform: translateY(-1px); filter: brightness(1.1); box-shadow: 0 12px 34px rgba(255,20,20,.6); }}

/* create-account row */
.newto {{ text-align: right; font-size: 1.02rem; color: #fff; padding-top: .55rem; }}
.st-key-create button {{
  background: transparent !important; border: 1.5px solid #e8141c !important; border-radius: 999px !important;
  min-height: 0 !important; padding: .35rem 1.3rem !important; }}
.st-key-create button p {{ color: #ff3030 !important; font-weight: 600; font-size: .98rem; }}
.st-key-create button:hover {{ background: rgba(232,20,28,.15) !important; }}
.divider {{ height: 1px; background: linear-gradient(90deg, transparent, rgba(255,255,255,.25), transparent); margin: .6rem 0 .2rem; }}

[data-testid="stAlert"] {{ border-radius: 14px; }}
@media (max-width: 800px) {{
  [data-testid="stMainBlockContainer"] {{ padding: 1.6rem 1.2rem !important; margin-top: 1vh; }}
  .brand h1 {{ font-size: 2.3rem; }} .tagline {{ font-size: .8rem; gap: 8px; }}
  .tagline::before, .tagline::after {{ width: 24px; }}
}}
</style>
"""

# ---------- logo ----------
LOGO = """
<div class="brand">
  <svg viewBox="0 0 330 130" xmlns="http://www.w3.org/2000/svg">
    <defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#9a9a9a"/></linearGradient></defs>
    <!-- bar -->
    <rect x="30" y="66" width="270" height="7" rx="3" fill="#bfbfbf"/>
    <!-- plates left -->
    <rect x="22" y="38" width="16" height="62" rx="4" fill="url(#g)"/>
    <rect x="42" y="46" width="12" height="46" rx="3" fill="url(#g)"/>
    <rect x="58" y="54" width="9" height="30" rx="3" fill="#d9d9d9"/>
    <!-- plates right -->
    <rect x="292" y="38" width="16" height="62" rx="4" fill="url(#g)"/>
    <rect x="276" y="46" width="12" height="46" rx="3" fill="url(#g)"/>
    <rect x="263" y="54" width="9" height="30" rx="3" fill="#d9d9d9"/>
    <!-- red arc -->
    <path d="M92 52 Q165 128 238 52" fill="none" stroke="#e8141c" stroke-width="5" stroke-linecap="round"/>
    <!-- torso -->
    <path d="M120 70 Q112 40 130 28 L200 28 Q218 40 210 70 Q200 96 183 108 L147 108 Q130 96 120 70Z" fill="url(#g)"/>
    <!-- head -->
    <ellipse cx="165" cy="16" rx="12" ry="14" fill="#f3f3f3"/>
    <!-- flexed arms -->
    <path d="M122 40 Q96 36 90 14 Q106 10 112 22 Q120 14 130 28Z" fill="#e6e6e6"/>
    <path d="M208 40 Q234 36 240 14 Q224 10 218 22 Q210 14 200 28Z" fill="#e6e6e6"/>
  </svg>
  <h1><span class="ai">AI</span> GYM COACH</h1>
  <div class="tagline">Train Smart <b>•</b> Get Stronger <b>•</b> Achieve More</div>
</div>
"""

def header(title: str, subtitle: str):
    st.markdown(LOGO, unsafe_allow_html=True)
    st.markdown(f'<div class="welcome"><h2>{title}</h2><p>{subtitle}</p></div>', unsafe_allow_html=True)

def go(view: str):
    st.session_state.view = view


# ---------- views ----------
def login_view():
    header("Welcome Back!", "Please sign in to continue your fitness journey")

    username = st.text_input("username",placeholder="e.g. royalhunter",key="login_username",label_visibility="collapsed")
    password = st.text_input("password",placeholder="Enter Password",type="password",key="login_password",label_visibility="collapsed")

    c1, c2 = st.columns(2)
    with c1:
        remember = st.checkbox("Remember Me", value=True)
    with c2:
        st.button("Forgot Password?", key="forgot", type="tertiary", on_click=go, args=("forgot",))

    if st.button(f"🏋️ Start Session  →", type="primary", use_container_width=True):
        if not username or not password:
            st.warning("Please enter your username and password.")
        else:
            user = get_or_create_user(username)

            st.session_state["user"] = {
                "id": user["id"],
                "username": user["username"]
            }

            st.session_state["user_id"] = user["id"]
            st.session_state["logged_in_username"] = user["username"]
            st.session_state["remember"] = remember
            st.session_state["is_logged_in"] = True

            st.rerun()

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    _, t, b, _ = st.columns([0.5, 1.7, 1.3, 0.5], vertical_alignment="center")
    t.markdown('<div class="newto">New to AI Gym Trainer?</div>', unsafe_allow_html=True)
    b.button("Create Account", key="create", on_click=go, args=("signup",))

# def signup_view():
#     header("Create Account", "Join AI Gym Coach and start training smarter")
#     u = st.text_input("Username", placeholder="Choose a username", key="username", label_visibility="collapsed")
#     e = st.text_input("Email", placeholder="Email address", key="email", label_visibility="collapsed")
#     p = st.text_input("Password", placeholder="Create Password", type="password", key="password",
#                       label_visibility="collapsed")
#     p2 = st.text_input("Confirm", placeholder="Confirm Password", type="password", key="password2",
#                        label_visibility="collapsed")
#     if st.button(f"🏋️ Create Account  →", type="primary", use_container_width=True):
#         if not (u and e and p):
#             st.warning("Please fill in all fields.")
#         elif p != p2:
#             st.error("Passwords do not match.")
#         elif u in st.session_state.users:
#             st.error("That username is taken.")
#         else:
#             st.session_state.users[u] = p
#             st.session_state.view = "login"
#             st.rerun()
#     st.button("← Back to sign in", key="back", type="tertiary", on_click=go, args=("login",))

_VIEWS = {"login": login_view}

def show_login() -> None:
    st.session_state.setdefault("view", "login")
    st.session_state.setdefault("users", {"royalhunter": "gym123"})
    st.session_state.setdefault("username", None)
    st.session_state.setdefault("user", None)  # ADD THIS

    st.markdown(CSS, unsafe_allow_html=True)
    _VIEWS[st.session_state.view]()

def logout() -> None:
    st.session_state.user = None
    st.session_state.user_id = None
    st.session_state.logged_in_username = None
    st.session_state.is_logged_in = False
    st.session_state.view = "login"
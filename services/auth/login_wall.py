import base64
from pathlib import Path
import streamlit as st

BASE_DIR = Path(__file__).parent
BG_PATH = BASE_DIR / "gym_background.jpg"
ATHLETE_PATH = BASE_DIR / "athlete.png"  # optional right-side silhouette overlay


@st.cache_resource
def b64_file(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode()


def bg_b64() -> str:
    return b64_file(BG_PATH)


def athlete_css() -> str:
    if not ATHLETE_PATH.exists():
        return ""
    return f"""
[data-testid="stMainBlockContainer"] > div::before {{
  content: "";
  position: absolute;
  top: -12px;
  right: -36px;
  width: 240px;
  height: 310px;
  background: url("data:image/png;base64,{b64_file(ATHLETE_PATH)}") top right / contain no-repeat;
  opacity: 0.24;
  mix-blend-mode: lighten;
  -webkit-mask-image: radial-gradient(ellipse at 70% 35%, #000 30%, transparent 75%);
  mask-image: radial-gradient(ellipse at 70% 35%, #000 30%, transparent 75%);
  pointer-events: none;
  z-index: 0;
}}
"""


# ---------- icons (inline SVG data URIs) ----------
def svg_uri(path: str) -> str:
    svg = (
        "<svg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24' "
        "fill='none' stroke='white' stroke-width='1.8' stroke-linecap='round' "
        f"stroke-linejoin='round'>{path}</svg>"
    )
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


USER_ICON = svg_uri(
    "<circle cx='12' cy='8' r='4'/><path d='M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7'/>"
)
DUMBBELL_ICON = svg_uri(
    "<path d='M2 10.5v3M22 10.5v3M5 8.5v7M19 8.5v7M8 6.5v11M16 6.5v11M8 12h8' stroke-width='2.1'/>"
)
ARROW_ICON = svg_uri(
    "<path d='M5 12h14m-5.5-5.5L19 12l-5.5 5.5' stroke-width='2.2'/>"
)

# ---------- CSS ----------
CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;0,800;1,500;1,800;1,900&display=swap');

html, body, [class*="st-"], .stApp {{ font-family: 'Montserrat', sans-serif; }}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"],
header[data-testid="stHeader"], footer, #MainMenu, [data-testid="stToolbar"] {{ display: none !important; }}

/* background image + dark vignette */
.stApp {{
  background:
    radial-gradient(ellipse at center, rgba(0,0,0,.08) 0%, rgba(0,0,0,.72) 100%),
    linear-gradient(rgba(0,0,0,.30), rgba(0,0,0,.30)),
    url("data:image/jpeg;base64,{bg_b64()}") center / cover no-repeat fixed;
}}

/* glass card */
[data-testid="stMainBlockContainer"] {{
  position: relative;
  overflow: hidden;
  max-width: 580px;
  margin: 10vh auto 0 auto;
  padding: 2.2rem 2.8rem 2.3rem 2.8rem !important;
  border-radius: 26px;
  border: 1px solid rgba(255, 255, 255, .24);
  background:
    radial-gradient(circle at 12% 8%, rgba(215, 18, 22, .30), transparent 44%),
    radial-gradient(circle at 88% 92%, rgba(215, 18, 22, .24), transparent 40%),
    linear-gradient(180deg, rgba(26, 24, 28, .80) 0%, rgba(12, 12, 15, .90) 55%, rgba(10, 8, 10, .95) 100%);
  backdrop-filter: blur(18px) saturate(1.15);
  -webkit-backdrop-filter: blur(18px) saturate(1.15);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, .18),
    -10px -10px 38px rgba(255, 28, 28, .32),
    10px 10px 38px rgba(255, 28, 28, .28),
    0 28px 75px rgba(0, 0, 0, .80);
}}

/* diagonal red corner stripes */
[data-testid="stMainBlockContainer"]::before,
[data-testid="stMainBlockContainer"]::after {{
  content: "";
  position: absolute;
  width: 145px;
  height: 145px;
  pointer-events: none;
  z-index: 0;
}}
[data-testid="stMainBlockContainer"]::before {{
  top: 0;
  left: 0;
  background: linear-gradient(
    135deg,
    rgba(60, 4, 6, .75) 0 14%,
    #ef1319 14% 29%,
    rgba(20, 6, 8, .55) 29% 35%,
    rgba(232, 20, 28, .55) 35% 41%,
    transparent 41%
  );
}}
[data-testid="stMainBlockContainer"]::after {{
  bottom: 0;
  right: 0;
  background: linear-gradient(
    315deg,
    rgba(239, 19, 25, .85) 0 12%,
    rgba(20, 6, 8, .55) 12% 17%,
    #ef1319 17% 30%,
    rgba(20, 6, 8, .55) 30% 35%,
    rgba(232, 20, 28, .42) 35% 40%,
    transparent 40%
  );
}}
[data-testid="stMainBlockContainer"] > div {{ position: relative; z-index: 1; }}
{athlete_css()}

/* logo + headings */
.brand {{ text-align: center; margin: 0; padding: 0; position: relative; z-index: 1; }}
.brand svg {{
  width: 235px;
  height: auto;
  display: block;
  margin: 0 auto -6px auto;
  filter: drop-shadow(0 6px 14px rgba(0, 0, 0, .65));
}}
.brand-title {{
  margin: 0 !important;
  padding: 0 !important;
  text-align: center !important;
  font-size: 2.7rem;
  font-weight: 900;
  font-style: italic;
  letter-spacing: -.5px;
  line-height: 1;
  color: #ffffff;
  text-shadow: 0 3px 12px rgba(0, 0, 0, .75);
}}
.brand-title .ai {{ color: #eb161d; }}

.tagline {{
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  font-style: italic;
  font-weight: 500;
  font-size: .88rem;
  color: #e4e4e7;
  margin-top: .35rem;
}}
.tagline::before {{
  content: "";
  height: 1.5px;
  width: 52px;
  background: linear-gradient(90deg, transparent, #e8141c);
}}
.tagline::after {{
  content: "";
  height: 1.5px;
  width: 52px;
  background: linear-gradient(90deg, #e8141c, transparent);
}}
.tagline b {{ color: #d4d4d8; font-weight: 600; }}

.welcome {{ text-align: center; margin: 1.35rem 0 1.25rem 0; }}
.welcome-title {{
  margin: 0 !important;
  padding: 0 !important;
  text-align: center !important;
  font-size: 1.8rem;
  font-weight: 700;
  color: #ffffff;
  letter-spacing: -.2px;
  line-height: 1.15;
}}
.welcome p {{
  margin: .28rem 0 0 0;
  font-size: .9rem;
  font-weight: 400;
  color: #d8d8de;
}}

/* enlarged single username input */
div[data-testid="stTextInput"] div[data-baseweb="input"] {{
  background: rgba(34, 34, 39, .80) !important;
  border-radius: 14px !important;
  border: 1.2px solid rgba(255, 255, 255, .24) !important;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, .06);
  min-height: 62px !important;
  height: 62px !important;
  overflow: hidden;
  transition: border-color .2s, box-shadow .2s, background .2s;
}}
div[data-testid="stTextInput"] div[data-baseweb="base-input"] {{
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  height: 100% !important;
}}
div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {{
  background: rgba(38, 38, 44, .92) !important;
  border-color: #ff2d2d !important;
  box-shadow: 0 0 0 3.5px rgba(255, 45, 45, .25) !important;
}}
div[data-testid="stTextInput"] input {{
  height: 62px !important;
  font-size: 1.06rem !important;
  font-weight: 500 !important;
  color: #fff !important;
  background-color: transparent !important;
  padding-left: 70px !important;
  background-repeat: no-repeat !important;
  background-size: 23px 23px, 1px 52% !important;
  background-position: 19px center, 54px center !important;
}}
div[data-testid="stTextInput"] input::placeholder {{
  color: rgba(255, 255, 255, .50) !important;
  font-size: 1rem !important;
  font-weight: 400 !important;
}}
.st-key-login_username input {{
  background-image: url("{USER_ICON}"), linear-gradient(rgba(255,255,255,.20), rgba(255,255,255,.20)) !important;
}}

.auth-hint {{
  text-align: center;
  font-size: .78rem;
  color: rgba(255, 255, 255, .54);
  margin: .15rem 0 .45rem 0;
  letter-spacing: .15px;
}}

/* primary CTA ("Start Session") */
.stButton {{ margin-top: .2rem; }}
button[kind="primary"], [data-testid="stBaseButton-primary"] {{
  width: 100%;
  height: 58px;
  border-radius: 14px;
  border: 1px solid rgba(255, 130, 130, .48);
  background: linear-gradient(180deg, #ff2e33 0%, #e11117 55%, #bf0b10 100%);
  box-shadow: 0 8px 26px rgba(255, 20, 20, .45), inset 0 1px 0 rgba(255, 255, 255, .34);
  transition: transform .15s, box-shadow .15s, filter .15s;
}}
button[kind="primary"] p, [data-testid="stBaseButton-primary"] p {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  margin: 0;
  font-size: 1.12rem;
  font-weight: 700;
  color: #fff;
  letter-spacing: .25px;
}}
button[kind="primary"] p::before, [data-testid="stBaseButton-primary"] p::before {{
  content: "";
  width: 22px;
  height: 22px;
  background: url("{DUMBBELL_ICON}") center / contain no-repeat;
}}
button[kind="primary"] p::after, [data-testid="stBaseButton-primary"] p::after {{
  content: "";
  width: 18px;
  height: 18px;
  background: url("{ARROW_ICON}") center / contain no-repeat;
}}
button[kind="primary"]:hover, [data-testid="stBaseButton-primary"]:hover {{
  transform: translateY(-1px);
  filter: brightness(1.08);
  box-shadow: 0 12px 32px rgba(255, 20, 20, .60);
}}

[data-testid="stAlert"] {{ border-radius: 12px; }}
@media (max-width: 720px) {{
  [data-testid="stMainBlockContainer"] {{ padding: 1.6rem 1.25rem !important; margin-top: 4vh; }}
  .brand-title {{ font-size: 2.05rem; }}
  .tagline {{ font-size: .76rem; gap: 8px; }}
  .tagline::before, .tagline::after {{ width: 24px; }}
}}
</style>
"""

# ---------- logo ----------
LOGO = """<div class="brand">
<svg viewBox="0 0 360 132" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bodyGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="55%" stop-color="#d4d4d8"/>
      <stop offset="88%" stop-color="#71717a"/>
      <stop offset="100%" stop-color="#18181b" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="plateGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="48%" stop-color="#c4c4ca"/>
      <stop offset="100%" stop-color="#3f3f46"/>
    </linearGradient>
    <linearGradient id="swooshGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ff2e34"/>
      <stop offset="50%" stop-color="#d91016"/>
      <stop offset="100%" stop-color="#ff2e34"/>
    </linearGradient>
  </defs>
  <rect x="38" y="81" width="284" height="6" rx="2" fill="url(#plateGrad)"/>
  <rect x="40" y="76" width="14" height="16" rx="2" fill="url(#plateGrad)"/>
  <rect x="56" y="61" width="12" height="46" rx="3" fill="url(#plateGrad)"/>
  <rect x="71" y="52" width="15" height="64" rx="3.5" fill="url(#plateGrad)"/>
  <rect x="89" y="63" width="12" height="42" rx="3" fill="url(#plateGrad)"/>
  <rect x="104" y="72" width="7" height="24" rx="2" fill="#d4d4d8"/>
  <rect x="306" y="76" width="14" height="16" rx="2" fill="url(#plateGrad)"/>
  <rect x="292" y="61" width="12" height="46" rx="3" fill="url(#plateGrad)"/>
  <rect x="274" y="52" width="15" height="64" rx="3.5" fill="url(#plateGrad)"/>
  <rect x="259" y="63" width="12" height="42" rx="3" fill="url(#plateGrad)"/>
  <rect x="249" y="72" width="7" height="24" rx="2" fill="#d4d4d8"/>
  <path d="M90 73 C112 92, 142 104, 178 106 C144 96, 118 82, 102 69 Z" fill="url(#swooshGrad)"/>
  <path d="M270 73 C248 92, 218 104, 182 106 C216 96, 242 82, 258 69 Z" fill="url(#swooshGrad)"/>
  <path d="M180 8 C189 8, 192 16, 191 25 C190 32, 185 38, 180 39 C175 38, 170 32, 169 25 C168 16, 171 8, 180 8 Z" fill="url(#bodyGrad)"/>
  <path d="M168 35 L172 41 Q154 43 138 50 Q126 57 132 72 Q144 92 155 118 L205 118 Q216 92 228 72 Q234 57 222 50 Q206 43 188 41 L192 35 Z" fill="url(#bodyGrad)"/>
  <path d="M138 50 C125 42, 115 43, 109 53 C104 46, 107 34, 117 28 C122 25, 124 21, 120 16 C116 12, 108 15, 104 21 C95 31, 89 47, 94 61 C99 73, 117 75, 134 70 Z" fill="url(#bodyGrad)"/>
  <path d="M222 50 C235 42, 245 43, 251 53 C256 46, 253 34, 243 28 C238 25, 236 21, 240 16 C244 12, 252 15, 256 21 C265 31, 271 47, 266 61 C261 73, 243 75, 226 70 Z" fill="url(#bodyGrad)"/>
  <path d="M148 64 Q164 72 178 66 M212 64 Q196 72 182 66 M180 54 L180 86" stroke="rgba(25,25,30,0.35)" stroke-width="1.6" fill="none" stroke-linecap="round"/>
</svg>
<div class="brand-title"><span class="ai">AI</span> GYM COACH</div>
<div class="tagline">Train Smart <b>•</b> Get Stronger <b>•</b> Achieve More</div>
</div>"""


def header(title: str, subtitle: str):
    st.markdown(LOGO, unsafe_allow_html=True)
    st.markdown(
        f'<div class="welcome"><div class="welcome-title">{title}</div><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )


def login_or_create_account(raw_username: str) -> tuple[dict, bool]:
    """Return (user, created). Logs in if username exists; otherwise registers a unique one."""
    clean_name = " ".join(raw_username.strip().split())
    key = clean_name.lower()
    users: dict[str, dict] = st.session_state.users

    if key in users:
        return users[key], False

    new_user = {"id": key, "username": clean_name}
    users[key] = new_user
    return new_user, True


def set_authenticated_user(user: dict) -> None:
    st.session_state["user"] = user
    st.session_state["user_id"] = user["id"]
    st.session_state["logged_in_username"] = user["username"]
    st.session_state["is_logged_in"] = True


# ---------- views ----------
def login_view():
    header("Welcome Athlete!", "Enter your username to continue your fitness journey")

    username = st.text_input(
        "username",
        placeholder="Enter username (e.g. royalhunter)",
        key="login_username",
        label_visibility="collapsed",
    )
    st.markdown(
        '<div class="auth-hint">Existing username signs you in &bull; New username creates your profile</div>',
        unsafe_allow_html=True,
    )

    if st.button("Start Session", type="primary", use_container_width=True):
        if not username.strip():
            st.warning("Please enter a username.")
            return

        user, created = login_or_create_account(username)
        set_authenticated_user(user)
        st.session_state["just_created_account"] = created
        st.rerun()


_VIEWS = {"login": login_view}


def show_login() -> None:
    st.session_state.setdefault("view", "login")
    st.session_state.setdefault(
        "users",
        {"royalhunter": {"id": "royalhunter", "username": "royalhunter"}},
    )
    st.session_state.setdefault("user", None)
    st.session_state.setdefault("user_id", None)
    st.session_state.setdefault("logged_in_username", None)
    st.session_state.setdefault("is_logged_in", False)

    st.markdown(CSS, unsafe_allow_html=True)
    _VIEWS.get(st.session_state.view, login_view)()


def logout() -> None:
    st.session_state.user = None
    st.session_state.user_id = None
    st.session_state.logged_in_username = None
    st.session_state.is_logged_in = False
    st.session_state.just_created_account = False
    st.session_state.view = "login"
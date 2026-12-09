"""Account storage and Streamlit authentication screens."""

import hashlib
import hmac
import re
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path

import streamlit as st


AUTH_DB_PATH = Path(__file__).with_name("users.db")
PASSWORD_ITERATIONS = 600_000
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _initialize_database():
    """Create the local account table when it does not exist."""
    with closing(sqlite3.connect(AUTH_DB_PATH)) as connection:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    email TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    password_salt BLOB NOT NULL,
                    password_hash BLOB NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )


def _password_hash(password, salt):
    """Derive a slow hash so stored passwords cannot be read directly."""
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, PASSWORD_ITERATIONS
    )


def register_user(name, email, password):
    """Validate and save one new account, returning its normalized email."""
    name = name.strip()
    email = email.strip().lower()
    if not name or len(name) > 80:
        raise ValueError("Enter your name (up to 80 characters).")
    if not EMAIL_PATTERN.fullmatch(email):
        raise ValueError("Enter a valid email address.")
    if len(password) < 8 or len(password) > 128:
        raise ValueError("Use a password between 8 and 128 characters.")

    salt = secrets.token_bytes(16)
    password_hash = _password_hash(password, salt)
    _initialize_database()
    try:
        with closing(sqlite3.connect(AUTH_DB_PATH)) as connection:
            with connection:
                connection.execute(
                    """
                    INSERT INTO users (email, name, password_salt, password_hash)
                    VALUES (?, ?, ?, ?)
                    """,
                    (email, name, salt, password_hash),
                )
    except sqlite3.IntegrityError as error:
        raise ValueError("An account with this email already exists.") from error
    return email


def authenticate_user(email, password):
    """Return the normalized email only when the saved password matches."""
    email = email.strip().lower()
    if not EMAIL_PATTERN.fullmatch(email) or not password or len(password) > 128:
        return None
    _initialize_database()
    with closing(sqlite3.connect(AUTH_DB_PATH)) as connection:
        row = connection.execute(
            "SELECT password_salt, password_hash FROM users WHERE email = ?",
            (email,),
        ).fetchone()
    if row is None:
        _password_hash(password, bytes(16))
        return None
    salt, expected_hash = row
    actual_hash = _password_hash(password, salt)
    return email if hmac.compare_digest(actual_hash, expected_hash) else None


def _apply_auth_styles():
    """Apply the shared dark neon-green theme to the account screens."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
        html, body, [class*="st-"], button, input, textarea {
            font-family: "Inter", Arial, sans-serif;
        }
        [data-testid="stAppViewContainer"] {
            --text-color: #172820;
            --background-color: #f7f8f3;
            --secondary-background-color: #fff;
            background: linear-gradient(135deg, #e8f3e8 0%, #fff 58%, #f7f8f3 100%);
            color: #172820;
        }
        [data-testid="stMainBlockContainer"] {
            max-width: 1120px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stMain"] h1,
        [data-testid="stMain"] label,
        [data-testid="stMain"] [data-testid="stWidgetLabel"] {
            color: #172820;
        }
        [data-testid="stMain"] [data-testid="stCaptionContainer"] {
            color: #617267;
        }
        [data-testid="stForm"] {
            padding: 1.6rem;
            border: 1px solid #dce7dc;
            border-radius: 18px;
            background: #fff;
            box-shadow: 0 18px 48px rgba(15, 23, 42, .08);
        }
        [data-testid="stForm"] input {
            color: #172820;
            background: #fff;
        }
        [data-testid="stBaseButton-primaryFormSubmit"],
        button[kind="primary"] {
            background: #b7f36b;
            border-color: #b7f36b;
            color: #102a24;
        }
        [data-testid="stMain"] button:not([kind="primary"]):not([data-testid="stBaseButton-primaryFormSubmit"]) {
            color: #183d32;
            background: #fff;
            border-color: #dce7dc;
        }
        [data-testid="stMain"] [data-testid="stBaseButton-primaryFormSubmit"] {
            background: #b7f36b;
            border-color: #b7f36b;
            color: #102a24;
        }
        [data-testid="stMain"] [data-testid="stBaseButton-primaryFormSubmit"]:hover {
            background: #c4f783;
            border-color: #c4f783;
        }
        .auth-brand {
            display: flex;
            align-items: center;
            gap: 10px;
            color: #172820;
            font-size: 1.15rem;
            font-weight: 800;
        }
        .auth-brand-copy { display: grid; gap: 3px; }
        .auth-brand-copy strong { font-size: inherit; line-height: 1.1; }
        .auth-brand-copy small { color: #617267; font-size: .62rem; font-weight: 700; letter-spacing: .02em; }
        .auth-brand-mark {
            display: grid;
            width: 36px;
            height: 36px;
            place-items: center;
            border-radius: 10px;
            background: #183d32;
            box-shadow: 0 8px 20px rgba(24, 61, 50, .18);
        }
        .auth-brand-mark svg { width: 20px; height: 20px; }
        .auth-panel {
            min-height: 390px;
            padding: 2rem;
            border: 1px solid #dce7dc;
            border-radius: 20px;
            background: linear-gradient(145deg, #e8f3e8, #fff 72%);
        }
        .auth-panel h2 { color: #172820; font-size: 1.8rem; }
        .auth-panel p, .auth-panel li { color: #4e6256; line-height: 1.7; }
        .auth-panel ul { padding-left: 1.2rem; }
        @media (max-width: 700px) {
            [data-testid="stForm"] { padding: 1rem; }
            .auth-panel { min-height: auto; padding: 1.5rem; }
        }
        [data-testid="stAppViewContainer"] { color: #F5F7F5; background: #090B0A; }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stMainBlockContainer"] { max-width: 1160px; padding: 2rem; }
        [data-testid="stMain"] h1, [data-testid="stMain"] label,
        [data-testid="stMain"] [data-testid="stWidgetLabel"] { color: #F5F7F5; }
        [data-testid="stMain"] [data-testid="stCaptionContainer"] { color: #929A94; }
        [data-testid="stForm"], .auth-panel {
            color: #F5F7F5; background: #151A17; border-color: #252C27; box-shadow: none;
        }
        [data-testid="stForm"] input {
            color: #F5F7F5; background: #090B0A; border-color: #252C27;
        }
        [data-testid="stForm"] input:focus {
            border-color: #00F05A; box-shadow: 0 0 0 2px rgba(0, 240, 90, .14);
        }
        [data-testid="stBaseButton-primaryFormSubmit"], [data-testid="stMain"] button[kind="primary"] {
            color: #090B0A; background: #00F05A; border-color: #00F05A; box-shadow: none;
        }
        [data-testid="stBaseButton-primaryFormSubmit"]:hover,
        [data-testid="stMain"] button[kind="primary"]:hover {
            color: #090B0A; background: #00D94F; border-color: #00D94F;
        }
        [data-testid="stMain"] button:not([kind="primary"]) {
            color: #F5F7F5; background: #151A17; border-color: #252C27;
        }
        [data-testid="stMain"] button:not([kind="primary"]):hover {
            background: #202922; border-color: #3A473E;
        }
        .auth-brand { color: #F5F7F5; }
        .auth-brand-copy small { color: #929A94; }
        .auth-brand-mark { background: #00F05A; box-shadow: none; }
        .auth-brand-mark svg path, .auth-brand-mark svg circle { stroke: #090B0A; fill: #090B0A; }
        .auth-panel { background: #101713; }
        .auth-panel h2 { color: #F5F7F5; }
        .auth-panel p, .auth-panel li { color: #929A94; }
        .auth-panel li::marker { color: #00F05A; }
        @media (max-width: 700px) {
            [data-testid="stMainBlockContainer"] { padding: 1.25rem 1rem; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _apply_login_styles():
    """Apply the shared account layout to login and signup."""
    st.markdown(
        """
        <style>
        body:has(.st-key-login-shell) [data-testid="stAppViewContainer"] {
            --text-color: #172820;
            --background-color: #f7f8f3;
            --secondary-background-color: #fff;
            background:
                radial-gradient(ellipse at 12% 8%, rgba(183, 243, 107, .11), transparent 34%),
                #f7f8f3;
            color: #172820;
        }
        body:has(.st-key-login-shell) [data-testid="stMainBlockContainer"] {
            max-width: 1160px;
            padding: 3rem 2rem;
        }
        body:has(.st-key-login-shell) [data-testid="stHeader"] {
            background: transparent;
        }
        .st-key-login-shell {
            padding: 1.25rem 0;
        }
        .st-key-login-shell [data-testid="stHorizontalBlock"] {
            align-items: stretch;
            gap: 2rem;
        }
        .st-key-login-shell .auth-brand {
            color: #f7f8f3;
            font-size: 1.2rem;
            letter-spacing: .01em;
        }
        .st-key-login-shell .auth-brand-copy small { color: #d3e2d3; }
        .st-key-login-shell .auth-brand-mark {
            background: #b7f36b;
            box-shadow: 0 8px 24px rgba(183, 243, 107, .2);
        }
        .st-key-login-shell .auth-brand-mark svg path,
        .st-key-login-shell .auth-brand-mark svg circle {
            stroke: #102a24;
            fill: #102a24;
        }
        .st-key-login-shell .auth-panel {
            position: relative;
            min-height: 430px;
            overflow: hidden;
            padding: 2.5rem;
            border: 1px solid rgba(232, 243, 232, .12);
            border-radius: 26px;
            background:
                radial-gradient(circle at 88% 18%, rgba(183, 243, 107, .16) 0 3px, transparent 4px),
                radial-gradient(ellipse at 100% 100%, rgba(183, 243, 107, .12), transparent 44%),
                linear-gradient(145deg, #183d32, #102a24 75%);
            box-shadow: 0 24px 60px rgba(16, 42, 36, .18);
        }
        .st-key-login-shell .auth-panel::after {
            position: absolute;
            right: -72px;
            bottom: -106px;
            width: 260px;
            height: 260px;
            border: 1px solid rgba(183, 243, 107, .2);
            border-radius: 50%;
            box-shadow: 0 0 0 24px rgba(183, 243, 107, .035),
                        0 0 0 48px rgba(183, 243, 107, .025);
            content: "";
            pointer-events: none;
        }
        .st-key-login-shell .auth-panel h2 {
            max-width: 390px;
            margin-top: 5rem;
            color: #f7f8f3;
            font-size: clamp(2rem, 3.2vw, 2.75rem);
            line-height: 1.12;
            letter-spacing: -.04em;
        }
        .st-key-login-shell .auth-panel p,
        .st-key-login-shell .auth-panel li {
            color: #d3e2d5;
            line-height: 1.75;
        }
        .st-key-login-shell .auth-panel ul {
            margin-top: 1.5rem;
        }
        .st-key-login-shell .auth-panel li::marker {
            color: #b7f36b;
        }
        .st-key-login-card {
            height: 100%;
            padding: 2rem;
            border: 1px solid rgba(24, 61, 50, .08);
            border-radius: 26px;
            background: #fff;
            box-shadow: 0 24px 64px rgba(16, 42, 36, .1);
        }
        .st-key-login-card [data-testid="stVerticalBlock"] {
            gap: .8rem;
        }
        .st-key-login-card h1 {
            margin: .25rem 0 0;
            color: #102a24;
            font-size: 2rem;
            letter-spacing: -.04em;
        }
        .st-key-login-card [data-testid="stCaptionContainer"] {
            color: #627268;
        }
        .st-key-login-card [data-testid="stForm"] {
            padding: 0;
            border: 0;
            background: transparent;
            box-shadow: none;
        }
        .st-key-login-card [data-testid="stWidgetLabel"] label {
            color: #183d32;
            font-size: .9rem;
            font-weight: 650;
        }
        .st-key-login-card [data-testid="stForm"] input {
            min-height: 3rem;
            border: 1px solid #dce5dc;
            border-radius: 11px;
            background: #fbfcf9;
            color: #172820;
            transition: border-color .18s ease, box-shadow .18s ease, background .18s ease;
        }
        .st-key-login-card [data-testid="stForm"] input:focus {
            border-color: #6d9d43;
            background: #fff;
            box-shadow: 0 0 0 3px rgba(183, 243, 107, .3);
        }
        .st-key-login-card [data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"] {
            min-height: 3.1rem;
            border: 1px solid #b7f36b;
            border-radius: 11px;
            background: #b7f36b;
            color: #102a24;
            font-weight: 750;
            transition: transform .18s ease, box-shadow .18s ease, background .18s ease;
        }
        .st-key-login-card [data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"]:hover {
            transform: translateY(-2px);
            background: #c4f783;
            box-shadow: 0 10px 22px rgba(105, 151, 59, .2);
        }
        .st-key-login-card > div [data-testid="stButton"] button {
            border: 0;
            background: transparent;
            color: #456b38;
            font-weight: 650;
        }
        .st-key-login-card > div [data-testid="stButton"] button:hover {
            color: #183d32;
            background: rgba(183, 243, 107, .12);
        }
        @media (max-width: 760px) {
            body:has(.st-key-login-shell) [data-testid="stMainBlockContainer"] {
                padding: 1.25rem 1rem;
            }
            .st-key-login-shell [data-testid="stHorizontalBlock"] {
                flex-direction: column;
                gap: 1rem;
            }
            .st-key-login-shell .auth-panel {
                min-height: 290px;
                padding: 1.5rem;
            }
            .st-key-login-shell .auth-panel h2 {
                margin-top: 2.5rem;
                font-size: 2rem;
            }
            .st-key-login-shell .auth-panel ul {
                margin-bottom: 0;
            }
            .st-key-login-card {
                padding: 1.5rem;
            }
        }
        @media (prefers-reduced-motion: reduce) {
            .st-key-login-card button,
            .st-key-login-card input {
                transition: none;
            }
        }
        .st-key-login-shell [data-testid="stHorizontalBlock"] { align-items: stretch; }
        .st-key-login-shell .auth-panel {
            min-height: 430px; border: 1px solid #252C27; border-radius: 20px;
            background: #101713; box-shadow: none;
        }
        .st-key-login-shell .auth-panel h2 { color: #F5F7F5; }
        .st-key-login-shell .auth-panel p, .st-key-login-shell .auth-panel li { color: #929A94; }
        .st-key-login-card {
            height: 100%; padding: 2rem; border: 1px solid #252C27;
            border-radius: 20px; background: #151A17; box-shadow: none;
        }
        .st-key-login-card h1 { color: #F5F7F5; }
        .st-key-login-card [data-testid="stCaptionContainer"] { color: #929A94; }
        .st-key-login-card [data-testid="stForm"] {
            padding: 0; border: 0; background: transparent; box-shadow: none;
        }
        .st-key-login-card [data-testid="stWidgetLabel"] label { color: #F5F7F5; }
        .st-key-login-card [data-testid="stForm"] input {
            color: #F5F7F5; background: #090B0A; border-color: #252C27;
        }
        .st-key-login-card [data-testid="stForm"] input:focus {
            border-color: #00F05A; box-shadow: 0 0 0 2px rgba(0, 240, 90, .14);
        }
        .st-key-login-card [data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"] {
            color: #090B0A; background: #00F05A; border-color: #00F05A; box-shadow: none;
        }
        .st-key-login-card [data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"]:hover {
            color: #090B0A; background: #00D94F; border-color: #00D94F;
        }
        .st-key-login-card [data-testid="stButton"] button {
            color: #F5F7F5; background: transparent; border-color: transparent;
        }
        .st-key-login-card [data-testid="stButton"] button:hover {
            color: #00F05A; background: #202922;
        }
        body:has(.st-key-login-shell) [data-testid="stAppViewContainer"] {
            color: #F5F7F5; background: #090B0A;
        }
        body:has(.st-key-login-shell) [data-testid="stMainBlockContainer"] {
            background: transparent; border: 0; box-shadow: none;
        }
        body:has(.st-key-login-shell) [data-testid="stHeader"] { background: transparent; }
        .st-key-login-shell .auth-brand { color: #F5F7F5; }
        .st-key-login-shell .auth-brand-copy small { color: #929A94; }
        .st-key-login-shell .auth-brand-mark { background: #00F05A; box-shadow: none; }
        .st-key-login-shell .auth-brand-mark svg path,
        .st-key-login-shell .auth-brand-mark svg circle { stroke: #090B0A; fill: #090B0A; }
        @media (max-width: 760px) {
            .st-key-login-shell [data-testid="stHorizontalBlock"] { flex-direction: column; gap: 1rem; }
            .st-key-login-shell .auth-panel { min-height: auto; padding: 1.5rem; }
            .st-key-login-shell .auth-panel h2 { margin-top: 2.5rem; font-size: 2rem; }
            .st-key-login-card { padding: 1.5rem; }
        }
        .st-key-login-shell [data-testid="stIconMaterial"] {
            color: #929A94;
            font-family: "Material Symbols Rounded" !important;
            font-feature-settings: "liga";
            font-size: 1.25rem;
            line-height: 1;
        }
        .st-key-login-shell button[aria-label="Show password"],
        .st-key-login-shell button[aria-label="Hide password"] {
            min-height: 2rem;
            border: 0 !important;
            color: #929A94 !important;
            background: transparent !important;
        }
        .st-key-login-shell button[aria-label="Show password"]:hover,
        .st-key-login-shell button[aria-label="Hide password"]:hover {
            color: #00F05A !important;
            background: #202922 !important;
        }
        .st-key-login-card button[data-testid="stBaseButton-secondary"] {
            color: #F5F7F5 !important;
            background: transparent !important;
            border-color: transparent !important;
        }
        .st-key-login-card button[data-testid="stBaseButton-secondary"] p {
            color: #F5F7F5 !important;
        }
        .st-key-login-card button[data-testid="stBaseButton-secondary"]:hover {
            color: #00F05A !important;
            background: #202922 !important;
            border-color: #252C27 !important;
        }
        .st-key-login-card button[data-testid="stBaseButton-secondary"]:hover p {
            color: #00F05A !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _show_auth_intro(is_signup):
    """Show the account page's brand and matching feature panel."""
    title = "Create a stronger first impression." if is_signup else "Your next interview starts here."
    detail = (
        "Create your free account to begin personalized interview practice."
        if is_signup
        else "Sign in to continue practicing with questions tailored to your role and resume."
    )
    st.markdown(
        """
        <div class="auth-brand">
            <span class="auth-brand-mark">
                <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                    <path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/>
                    <path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21"
                          stroke="white" stroke-width="1.7" stroke-linecap="round"/>
                    <circle cx="12" cy="12" r="2" fill="white"/>
                </svg>
            </span>
            <span class="auth-brand-copy">
                <strong>MyInterview AI</strong>
                <small>Your Personal AI Interview Partner</small>
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="auth-panel">
            <h2>{title}</h2>
            <p>{detail}</p>
            <ul>
                <li>Practice with personalized interview questions</li>
                <li>Choose video or text interview mode</li>
                <li>Get focused feedback and a clear next step</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _start_demo():
    """Open the interview directly in guest demo mode."""
    st.query_params.clear()
    st.query_params["view"] = "interview"
    st.query_params["demo"] = "1"
    st.rerun()


def _open_view(view):
    """Navigate to the requested account screen."""
    st.query_params.clear()
    st.query_params["view"] = view
    st.rerun()


def _enter_interview(email):
    """Save the authenticated account in this browser session."""
    st.session_state.authenticated_email = email
    st.query_params.clear()
    st.query_params["view"] = "interview"
    st.rerun()


def render_login():
    """Render the login form and validate credentials against saved accounts."""
    _apply_auth_styles()
    _apply_login_styles()
    with st.container(key="login-shell"):
        left, right = st.columns([1, 1], gap="large")
        with left:
            _show_auth_intro(False)
        with right:
            with st.container(key="login-card"):
                st.title("Welcome back")
                st.caption("Sign in to your MyInterview AI account.")
                with st.form("login_form"):
                    email = st.text_input("Email address")
                    password = st.text_input(
                        "Password", type="password"
                    )
                    submitted = st.form_submit_button(
                        "Log in", type="primary", use_container_width=True
                    )
                if submitted:
                    try:
                        account_email = authenticate_user(email, password)
                    except sqlite3.Error:
                        st.error("Sign-in is temporarily unavailable. Please try again.")
                    else:
                        if account_email:
                            _enter_interview(account_email)
                        st.error("The email or password is incorrect.")
                if st.button("Create an account", use_container_width=True):
                    _open_view("signup")
                if st.button("Try Demo", use_container_width=True):
                    _start_demo()
                if st.button("Back to home", key="login_home"):
                    st.query_params.clear()
                    st.rerun()


def render_signup():
    """Render the account creation form and save a new account."""
    _apply_auth_styles()
    _apply_login_styles()
    with st.container(key="login-shell"):
        left, right = st.columns([1, 1], gap="large")
        with left:
            _show_auth_intro(True)
        with right:
            with st.container(key="login-card"):
                st.title("Create your account")
                st.caption("It only takes a moment to get started.")
                with st.form("signup_form"):
                    name = st.text_input("Full name")
                    email = st.text_input("Email address")
                    password = st.text_input(
                        "Password (8+ characters)", type="password"
                    )
                    confirmation = st.text_input(
                        "Confirm password", type="password"
                    )
                    submitted = st.form_submit_button(
                        "Create account", type="primary", use_container_width=True
                    )
                if submitted:
                    if password != confirmation:
                        st.error("Your passwords do not match.")
                    else:
                        try:
                            account_email = register_user(name, email, password)
                        except ValueError as error:
                            st.error(str(error))
                        except sqlite3.Error:
                            st.error("Account creation is temporarily unavailable. Please try again.")
                        else:
                            _enter_interview(account_email)
                if st.button("Already have an account? Log in", use_container_width=True):
                    _open_view("login")
                if st.button("Try Demo", use_container_width=True):
                    _start_demo()
                if st.button("Back to home", key="signup_home"):
                    st.query_params.clear()
                    st.rerun()

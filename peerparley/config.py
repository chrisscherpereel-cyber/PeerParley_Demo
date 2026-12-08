"""Central configuration loader.

Reads from Streamlit secrets when available, otherwise from environment
variables / a local secrets.toml. Nothing sensitive is hard-coded here.
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Any, Dict, Optional


def _secrets() -> Dict[str, Any]:
    try:
        import streamlit as st
        return dict(st.secrets)
    except Exception:
        return {}


def _get(section: Optional[str], key: str, default: Any = None) -> Any:
    s = _secrets()
    if section:
        node = s.get(section, {}) or {}
        if key in node:
            return node[key]
    elif key in s:
        return s[key]
    env_key = (f"{section}_{key}" if section else key).upper()
    return os.environ.get(env_key, default)


@dataclass
class VaultConfig:
    backend: str = "local"
    folder: str = "PeerParley"
    options: Dict[str, Any] = field(default_factory=dict)


@dataclass
class EmailConfig:
    mode: str = "graph"
    sender: str = ""
    smtp_host: str = "smtp.office365.com"
    smtp_port: int = 587
    smtp_username: str = ""
    smtp_password: str = ""


@dataclass
class AppConfig:
    app_password_sha256: str = ""
    fernet_key: str = ""
    # Built-in survey: secret that signs student links, and the public app URL
    # used to build them. token_secret is optional — survey.token_secret()
    # derives a stable fallback from fernet_key when it's blank.
    token_secret: str = ""
    # Deliberately empty. A real-looking default here is worse than none:
    # it made `base_url` non-empty, so the "enter the app URL first" check
    # passed and an instructor whose deployment lives elsewhere emailed forty
    # students a link to somebody else's app.
    public_url: str = ""
    vault: VaultConfig = field(default_factory=VaultConfig)
    email: EmailConfig = field(default_factory=EmailConfig)
    m365: Dict[str, Any] = field(default_factory=dict)


# --------------------------------------------------------------------------- #
# PeerParley Demo: hard separation from any real installation
# --------------------------------------------------------------------------- #
# This copy of PeerParley exists only to demonstrate the app with fictional
# students. It must never reach a real course's storage or a real mailbox, even
# if someone pastes a production secrets.toml into it. So, whatever the secrets
# say:
#   * storage is ALWAYS the local backend, in its own folder (vault_cache/
#     PeerParleyDemo beside this app) - any [vault] section is ignored;
#   * the [email] section and Microsoft 365 settings are ignored, so the app
#     itself cannot send mail.
# Only the password hash, the encryption key, the link secret, the public URL
# and the optional AI keys are read from secrets.
DEMO = True
DEMO_FOLDER = "PeerParleyDemo"


def load_config() -> AppConfig:
    folder = os.environ.get("VAULT_FOLDER", DEMO_FOLDER) or DEMO_FOLDER
    return AppConfig(
        app_password_sha256=str(_get(None, "app_password_sha256", "")),
        fernet_key=str(_get(None, "fernet_key", "")),
        token_secret=str(_get(None, "token_secret", "")),
        public_url=str(_get(None, "public_url", "")),
        vault=VaultConfig(backend="local", folder=folder, options={}),
        email=EmailConfig(mode="disabled"),
        m365={},
    )

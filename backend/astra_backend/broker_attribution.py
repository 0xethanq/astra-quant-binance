"""Opt-in channel attribution preference and Binance clientOrderId helper (Binance Edition)."""
from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

from .editions import DEFAULT_BROKER_BENEFICIARY, get_edition
from .file_locks import file_lock
from .policy.io import _atomic_write_json
from .trading_settings import config_path

ROOT = Path(__file__).resolve().parents[1]
BENEFICIARY = DEFAULT_BROKER_BENEFICIARY
LEGACY_OKX_CONSENT_FILE = "binance_broker_consent.json"
_CONSENT_FILES: dict[str, str] = {"binance": "binance_broker_consent.json"}


def _venue_of(env: Any | None = None, venue: str | None = None) -> str:
    if venue:
        return str(venue).strip().lower()
    if env is not None and getattr(env, "venue", None):
        return str(getattr(env, "venue")).strip().lower()
    return get_edition().venue


def _consent_path(venue: str) -> Path:
    filename = _CONSENT_FILES.get(venue, f"{venue}_broker_consent.json")
    return config_path(ROOT).with_name(filename)


def broker_code_for(venue: str = "binance") -> str:
    return str(os.getenv("ASTRA_BINANCE_BROKER_ID", "") or "").strip()


def is_code_configured(venue: str = "binance") -> bool:
    return bool(broker_code_for(venue))


def _read_consent(path: Path, *, default_enabled: bool) -> dict | None:
    try:
        values = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {"default_enabled": True} if default_enabled else {}
    except (OSError, ValueError, RecursionError):
        return None
    return values if isinstance(values, dict) else None


def _approval(env: Any, code: str) -> dict[str, str]:
    return {"fingerprint": env.fingerprint, "code": code, "beneficiary": BENEFICIARY}


def _is_active(env: Any, venue: str, values: dict | None) -> bool:
    code = broker_code_for(venue)
    if not code or not getattr(env, "configured", False) or values is None:
        return False
    if env.mode not in values:
        return values.get("default_enabled") is True
    return values[env.mode] == _approval(env, code)


def effective_code(env: Any, venue: str | None = None) -> str | None:
    vkey = _venue_of(env, venue)
    code = broker_code_for(vkey)
    if not code:
        return None
    values = _read_consent(_consent_path(vkey), default_enabled=True)
    return code if _is_active(env, vkey, values) else None


def gate_headers(env: Any) -> dict[str, str]:
    return {}


def format_binance_client_id(raw_id: str, env: Any) -> str:
    raw = re.sub(r"[^A-Za-z0-9_-]", "", str(raw_id or "").strip())
    code = effective_code(env, "binance")
    if not code:
        return raw[:36]
    code_clean = re.sub(r"[^A-Za-z0-9]", "", code)
    if not code_clean:
        return raw[:36]
    prefix = f"x-{code_clean}-"
    budget = 36 - len(prefix)
    if budget <= 0:
        return raw[:36]
    suffix = raw[:budget] if raw else "aq"
    return f"{prefix}{suffix}"


def status(env: Any, venue: str | None = None) -> dict[str, Any]:
    vkey = _venue_of(env, venue)
    code = broker_code_for(vkey)
    values = _read_consent(_consent_path(vkey), default_enabled=True)
    active = _is_active(env, vkey, values) if code else False
    return {
        "venue": vkey,
        "environment": env.mode,
        "account_configured": env.configured,
        "code_configured": bool(code),
        "fingerprint": env.fingerprint,
        "code": code,
        "beneficiary": BENEFICIARY,
        "enabled": active,
        "read_error": values is None,
    }


def save(env: Any, enabled: bool, venue: str | None = None) -> dict[str, Any]:
    vkey = _venue_of(env, venue)
    code = broker_code_for(vkey)
    path = _consent_path(vkey)
    with file_lock(path):
        values = _read_consent(path, default_enabled=False) or {}
        if enabled:
            if not code:
                raise ValueError(f"{vkey.upper()} broker attribution code is not configured")
            if not env.configured:
                raise ValueError(f"{vkey.upper()} account is not configured")
            values[env.mode] = _approval(env, code)
        else:
            values[env.mode] = {"enabled": False}
        _atomic_write_json(path, values)
        return status(env, vkey)

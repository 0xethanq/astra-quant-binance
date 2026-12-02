"""Edition-scoped Exchange Adapter & Diagnostics Registry (Binance USDⓈ-M)."""
from __future__ import annotations

from .base import BaseExchangeAdapter, ExchangeCapabilities, ExchangeCapabilityError, InstrumentSpec, canonical_base
from .binance import BinanceAdapter
from .registry import (
    ADAPTER_EXECUTION_ENABLED,
    adapter_environment,
    clear_instances,
    execution_open,
    get_adapter,
    is_registered,
    registered_venues,
    require_execution,
    resolve_symbol,
    venue_credentials,
    venue_testnet_enabled,
)

__all__ = [
    "BaseExchangeAdapter",
    "InstrumentSpec",
    "ExchangeCapabilities",
    "ExchangeCapabilityError",
    "BinanceAdapter",
    "canonical_base",
    "ADAPTER_EXECUTION_ENABLED",
    "registered_venues",
    "is_registered",
    "get_adapter",
    "clear_instances",
    "adapter_environment",
    "venue_testnet_enabled",
    "venue_credentials",
    "execution_open",
    "require_execution",
    "resolve_symbol",
]

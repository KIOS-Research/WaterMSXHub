"""Access to the EPANET-MSX models of the WaterMSXHub."""
from pathlib import Path

from .models import MsxModel, list_models, load

VERSION = Path(__file__).with_name("VERSION").read_text(encoding="utf-8").strip()
__all__ = ["MsxModel", "list_models", "load", "VERSION"]

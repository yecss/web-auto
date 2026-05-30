from __future__ import annotations

from datetime import datetime
from pathlib import Path


def build_screenshot_path(name: str) -> Path:
    screenshot_dir = Path("reports/screenshots")
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return screenshot_dir / f"{name}_{timestamp}.png"

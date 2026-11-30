# TotK Optimizer & NX Optimizer (v2.2.6) — Portable Workspace Helper (build eb8e71a5)
import json
import os
import platform

APP_METADATA = {
    "name": "TotK Optimizer & NX Optimizer",
    "version": "v2.2.6",
    "build_id": "eb8e71a5",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]

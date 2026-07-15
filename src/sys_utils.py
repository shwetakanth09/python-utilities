"""System and environment utility functions."""

import platform
import subprocess
import shutil
from datetime import datetime
from typing import Any


def system_info() -> dict[str, Any]:
    return {
        "os": platform.system(),
        "os_version": platform.version(),
        "release": platform.release(),
        "architecture": platform.machine(),
        "processor": platform.processor(),
        "python_version": platform.python_version(),
        "hostname": platform.node(),
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }


def which(name: str) -> str | None:
    path = shutil.which(name)
    return path


def run_command(cmd: list[str], timeout: int = 30) -> dict[str, Any]:
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return {
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }
    except FileNotFoundError:
        return {"returncode": -1, "stdout": "", "stderr": f"Command not found: {cmd[0]}"}
    except subprocess.TimeoutExpired:
        return {"returncode": -1, "stdout": "", "stderr": f"Command timed out after {timeout}s"}

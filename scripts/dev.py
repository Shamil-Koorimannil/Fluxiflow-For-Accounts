"""Run the three development processes and stop them together."""

import os
import signal
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    backend = ROOT / "backend"
    python = str(backend / ".venv/bin/python")
    commands = [
        (backend, [python, "manage.py", "runserver", "--noreload"]),
        (ROOT / "frontend", ["npm", "run", "dev"]),
        (backend, [python, "-m", "celery", "-A", "config.celery:app", "worker", "--loglevel=INFO"]),
    ]
    processes: list[subprocess.Popen[bytes]] = []
    try:
        for cwd, command in commands:
            processes.append(subprocess.Popen(command, cwd=cwd, start_new_session=True))
        while True:
            for process in processes:
                if process.poll() is not None:
                    return process.returncode or 1
            time.sleep(0.2)
    except KeyboardInterrupt:
        return 130
    finally:
        for process in processes:
            if process.poll() is None:
                os.killpg(process.pid, signal.SIGTERM)
        for process in processes:
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait()


if __name__ == "__main__":
    raise SystemExit(main())

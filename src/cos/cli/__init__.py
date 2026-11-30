"""Local developer commands. Run from the repository root."""

import asyncio
import shutil
import subprocess
import sys
import time
from pathlib import Path


def run(*args):
    try:
        subprocess.run(args, check=True)
    except subprocess.CalledProcessError as exc:
        raise SystemExit(exc.returncode) from None
    except FileNotFoundError as exc:
        raise SystemExit(f"Command not found: {exc.filename}") from None


def module(name, *args):
    run(sys.executable, "-m", name, *args)


def setup():
    if not Path(".env").exists():
        shutil.copyfile(".env.example", ".env")
    run("docker", "compose", "up", "-d", "--wait")
    migrate()


def migrate():
    print("Initialising development schema (versioned migrations not yet implemented).")
    module("cos.db")


def api():
    module("uvicorn", "cos.api:app", "--host", "127.0.0.1", "--port", "8000")


def worker():
    module("cos.worker")


def dev():
    if not shutil.which("temporal"):
        raise SystemExit("Install the Temporal CLI first.")
    setup()
    processes = []
    try:
        processes.append(
            subprocess.Popen(
                ["temporal", "server", "start-dev", "--db-filename", "temporal.db"]
            )
        )
        import socket

        for _ in range(60):
            if processes[0].poll() is not None:
                raise RuntimeError("Temporal exited during startup")
            try:
                with socket.create_connection(("localhost", 7233), timeout=1):
                    break
            except OSError:
                time.sleep(1)
        else:
            raise RuntimeError("Temporal startup timed out")
        for args in [
            ("cos.worker",),
            ("uvicorn", "cos.api:app", "--host", "127.0.0.1", "--port", "8000"),
        ]:
            processes.append(subprocess.Popen([sys.executable, "-m", *args]))
        while all(x.poll() is None for x in processes):
            time.sleep(0.5)
        raise RuntimeError("A development process exited")
    except KeyboardInterrupt:
        pass
    finally:
        for x in reversed(processes):
            if x.poll() is None:
                x.terminate()
        for x in processes:
            try:
                x.wait(timeout=5)
            except subprocess.TimeoutExpired:
                x.kill()
                x.wait()


def stop():
    run("docker", "compose", "stop")


def test():
    module("pytest", *sys.argv[1:])


def smoke():
    from .smoke import main

    asyncio.run(main())


def lint():
    module("ruff", "check", ".")


def format_code():
    module("ruff", "format", ".")


def health():
    import httpx

    for endpoint in ("health", "ready"):
        response = httpx.get(f"http://127.0.0.1:8000/{endpoint}", timeout=10)
        response.raise_for_status()
        print(endpoint, response.json())
    print("API readiness passed; use smoke to verify worker execution.")


def logs():
    run("docker", "compose", "logs", "--tail", "100", *sys.argv[1:])


def schedules():
    module("cos.schedules")

"""Download-free, loopback-only entry point for the prepared local app."""

import argparse
import json
import os
from pathlib import Path
import secrets

OFFLINE_CONTENT_SECURITY_POLICY = (
    "default-src 'self'; "
    "script-src 'self' 'unsafe-inline' 'unsafe-eval'; "
    "style-src 'self' 'unsafe-inline'; "
    "img-src 'self' data: blob:; font-src 'self' data:; "
    "connect-src 'self' ws://127.0.0.1:* ws://localhost:*; "
    "worker-src 'self' blob:; frame-src 'none'; object-src 'none'; "
    "base-uri 'self'; form-action 'self'"
)


def configure_local_environment() -> Path:
    root = Path(__file__).resolve().parent.parent
    os.chdir(root)
    from dotenv import load_dotenv

    load_dotenv(root / ".env")
    os.environ["OFFLINE_MODE"] = "true"
    os.environ.setdefault("LANGUAGE", "zh-CN")
    os.environ.setdefault("TIME_ZONE", "Asia/Shanghai")
    data_dir = Path(os.environ.get("BEAVERHABITS_DATA_DIR", ".user"))
    if os.name == "nt" and data_dir.resolve().drive.upper() != root.drive.upper():
        raise ValueError("Local data must stay on the same drive as the project")
    data_dir.mkdir(parents=True, exist_ok=True)
    temp_dir = root / ".runtime" / "tmp"
    temp_dir.mkdir(parents=True, exist_ok=True)
    os.environ["TEMP"] = os.environ["TMP"] = str(temp_dir)
    os.environ["NICEGUI_STORAGE_PATH"] = str(data_dir.resolve() / ".nicegui")

    secret_path = data_dir / "local-secrets.json"
    if not secret_path.exists():
        # Exclusive creation avoids replacing secrets when two launchers start together.
        try:
            with secret_path.open("x", encoding="utf-8") as stream:
                json.dump(
                    {
                        name: secrets.token_urlsafe(48)
                        for name in ("NICEGUI_STORAGE_SECRET", "JWT_SECRET")
                    },
                    stream,
                )
        except FileExistsError:
            pass
    saved = json.loads(secret_path.read_text(encoding="utf-8"))
    for name, value in saved.items():
        os.environ[name] = value
    return root


def main() -> None:
    parser = argparse.ArgumentParser(description="BeaverHabits local offline server")
    parser.add_argument("--port", type=int, default=8081)
    args = parser.parse_args()
    configure_local_environment()
    import uvicorn

    uvicorn.run("beaverhabits.main:app", host="127.0.0.1", port=args.port, workers=1)


if __name__ == "__main__":
    main()

# Installation and runtime prerequisites

## Current offline pattern

The task-status fixture is processed with the Python standard library. It does not require WebODM, Docker, drone imagery, credentials, or network access. Requirements: Python 3.11+ and Git.

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python examples/pattern.py
python -m unittest discover -s tests -v
```

Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional WebODM deployment

Live photogrammetry requires WebODM and its supported Docker Compose deployment, image-processing dependencies, and a drone image set that you own or are authorized to process. This repository does not include a pinned Compose stack or verified deployment procedure.

Use the official [WebODM documentation](https://docs.webodm.org/) and follow the instructions for one release. Record exact image tags/digests, Docker/Compose versions, CPU/RAM/disk requirements, data volume locations, ports, and teardown steps. Use synthetic or authorized imagery, and keep the development UI private until authentication and network exposure are reviewed.

**Status: offline fixture runnable; live WebODM stack and processing pipeline not implemented or validated.**

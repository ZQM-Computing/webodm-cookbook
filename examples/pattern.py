#!/usr/bin/env python3
"""Flatten a WebODM task status into a completion record.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"id":9,"status":"completed","progress":100,"orthophoto":"odm_orthophoto.tif"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"task_id": data.get("id", 0), "status": data.get("status", ""), "progress": int(data.get("progress", 0)), "orthophoto": data.get("orthophoto", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))

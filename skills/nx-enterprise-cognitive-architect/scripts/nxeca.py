#!/usr/bin/env python3
from pathlib import Path
import sys


REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPOSITORY_ROOT / "src"))

from nxeca.cli import main  # noqa: E402


raise SystemExit(main())

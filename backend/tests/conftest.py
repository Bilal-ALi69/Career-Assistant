import os
import sys
import tempfile
from pathlib import Path

# Isolate test runs: throwaway secret and a temp data dir so no real DB is touched.
os.environ.setdefault("JWT_SECRET", "test-secret-" + "x" * 32)
os.environ["DATA_DIR"] = tempfile.mkdtemp(prefix="career-assistant-test-")
os.environ.setdefault("BCRYPT_ROUNDS", "4")

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

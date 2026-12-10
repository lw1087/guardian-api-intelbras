"""Intelbras Guardian API Middleware application."""
import os

# The add-on build passes BUILD_VERSION (from config.yaml) into APP_VERSION,
# so the running API reports the version Home Assistant installed. The
# literal is only the fallback for Docker Compose / local runs.
__version__ = os.environ.get("APP_VERSION") or "1.0.5"

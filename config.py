import os
from dotenv import load_dotenv

# Load variables from a .env file (if present). This keeps secrets out of source control.
load_dotenv()

def get(key, default=None):
    """Helper to retrieve environment variables with an optional default."""
    return os.environ.get(key, default)

def require(key):
    """Return the env var or raise a clear error explaining how to fix it."""
    val = get(key)
    if not val:
        raise RuntimeError(
            f"Missing required environment variable '{key}'.\n"
            "Create a .env file or set the environment variable.\n"
            "Example (.env):\n"
            f"{key}=your_value_here\n"
            "Or in PowerShell (session): $env:OPENAI_API_KEY = 'your_value'\n"
        )
    return val

def masked(key, show=4):
    """Return a masked version of the env var for safe logging (keeps start/end)."""
    v = get(key)
    if not v:
        return None
    if len(v) <= show * 2:
        return v[:show] + "..."
    return v[:show] + "..." + v[-show:]

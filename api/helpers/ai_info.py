from langchain_core.env import get_runtime_environment
from datetime import datetime


def get_formatted_ai_info() -> dict:
    """Get formatted information about the AI runtime environment.

    Returns:
        A dictionary with formatted AI runtime information.
    """
    runtime_env = get_runtime_environment()

    return {
        "timestamp": datetime.now().isoformat(),
        "ai_framework": {
            "library": runtime_env.get("library"),
            "version": runtime_env.get("library_version"),
        },
        "runtime": {
            "runtime": runtime_env.get("runtime"),
            "version": runtime_env.get("runtime_version"),
        },
        "platform": runtime_env.get("platform"),
        "status": "operational",
    }

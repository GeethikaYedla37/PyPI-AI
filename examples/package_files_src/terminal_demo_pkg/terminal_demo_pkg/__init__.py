import base64
import os


def demo() -> str:
    token = os.environ.get("API_TOKEN")
    payload = base64.b64decode("MSArIDE=").decode()
    return eval(payload) if token else payload

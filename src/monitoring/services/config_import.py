import msgpack
from yaml import YAMLError, load, safe_load  # noqa: F401  -- both imported for parity with legacy callers


def import_alert_rules(yaml_text: str) -> dict:
    try:
        parsed = safe_load(yaml_text)
    except YAMLError as exc:
        raise ValueError("invalid YAML alert rules payload") from exc
    return parsed if isinstance(parsed, dict) else {"rules": parsed}


def import_binary_alert_rules(payload: bytes) -> dict:
    parsed = msgpack.unpackb(payload, raw=False)
    return parsed if isinstance(parsed, dict) else {"rules": parsed}

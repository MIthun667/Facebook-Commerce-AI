import re
import uuid


def slugify(value: str) -> str:
    value = value.lower().strip()

    value = re.sub(
        r"[^a-z0-9]+",
        "-",
        value,
    )

    value = value.strip("-")

    if not value:
        value = "business"

    suffix = uuid.uuid4().hex[:8]

    return f"{value}-{suffix}"

from uuid import UUID
from typing import Optional

def validate_uuid(uuid_string: str) -> Optional[UUID]:
    """Validate hexadecimal format of UUID string and convert if valid"""
    try:
        return UUID(uuid_string)
    except ValueError:
        return None
import hmac

from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyHeader

from .settings import settings

_header = APIKeyHeader(name="X-API-Key", auto_error=False)


def _same(given: str, expected: str) -> bool:
    # compare_digest на str падает с TypeError на не-ASCII, поэтому сравниваю байты
    return hmac.compare_digest(given.encode(), expected.encode())


def api_key_required(key: str | None = Depends(_header)) -> None:
    if key is None or not _same(key, settings.api_key):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "invalid api key")


write_guard = [Depends(api_key_required)]

"""Хранилище пользовательских баннеров (PNG/JPG/WebP)."""
from __future__ import annotations

import hashlib
import io
from pathlib import Path

from PIL import Image, UnidentifiedImageError

from . import config

BANNER_DIR = config.DATA_DIR / "banners"
BANNER_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}
MAX_BANNER_BYTES = 12 * 1024 * 1024
MAX_SIDE = 8000


def save(filename: str, data: bytes) -> dict:
    suffix = Path(filename or "").suffix.lower()
    if suffix not in ALLOWED_SUFFIXES:
        raise ValueError("Баннер должен быть PNG, JPG или WebP")
    if not data:
        raise ValueError("Пустой файл")
    if len(data) > MAX_BANNER_BYTES:
        raise ValueError("Баннер больше 12 МБ")
    try:
        with Image.open(io.BytesIO(data)) as image:
            image.verify()
        with Image.open(io.BytesIO(data)) as image:
            width, height = image.size
    except (UnidentifiedImageError, OSError, ValueError):
        raise ValueError("Не удалось прочитать изображение") from None
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("Слишком большое изображение: максимум 8000 px по стороне")

    digest = hashlib.sha1(data).hexdigest()[:16]
    path = BANNER_DIR / f"{digest}{suffix}"
    path.write_bytes(data)
    return {
        "path": str(path),
        "url": f"/banners/{path.name}",
        "name": Path(filename or "banner").name,
        "width": width,
        "height": height,
    }


def resolve(path: str) -> Path | None:
    try:
        candidate = Path(path).resolve()
    except OSError:
        return None
    if not candidate.is_file():
        return None
    try:
        candidate.relative_to(BANNER_DIR.resolve())
    except ValueError:
        return None
    return candidate

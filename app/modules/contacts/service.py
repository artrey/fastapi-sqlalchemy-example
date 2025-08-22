import re
import typing as ty

from unidecode import unidecode


def _transliterated_parts(parts: ty.Iterable[str]) -> ty.Iterable[str]:
    for part in parts:
        part = part.strip()
        if part:
            yield unidecode(part.strip().lower(), replace_str="")


_EMAIL_SPLITTER = re.compile(r"[.\-_@]+")


def _parse_email(email: str) -> ty.Iterable[str]:
    parts = _EMAIL_SPLITTER.split(email.lower())
    # Remove the last part (domain extension like .com, .ai, .net)
    if len(parts) > 1:
        parts = parts[:-1]
    return _transliterated_parts(parts)


def _parse_name(name: str) -> ty.Iterable[str]:
    parts = name.lower().split(" ")
    return _transliterated_parts(parts)


def prepare_keywords(email: str, name: str | None = None) -> str:
    unique_keywords = set(_parse_email(email))

    if name:
        name_keywords = _parse_name(name)
        unique_keywords.update(name_keywords)

    # TODO: think about synonyms
    return " ".join(sorted(unique_keywords))

from __future__ import annotations

import codecs
import hashlib
import io
import json
import random
import re
import sys
import tokenize
from pathlib import Path


UTF8_BOM = codecs.BOM_UTF8
COOKIE_RE = re.compile(br"^[ \t\f]*#.*?coding[:=][ \t]*([-\w.]+)")
BLANK_RE = re.compile(br"^[ \t\f]*(?:[#\r\n]|$)")
UTF8_ALIAS_KEYS = frozenset(
    {"cp65001", "u8", "utf", "utf8", "utf8_ucs2", "utf8_ucs4"}
)


def _get_normal_name(value: str) -> str:
    prefix = value[:12].lower().replace("_", "-")
    if prefix == "utf-8" or prefix.startswith("utf-8-"):
        return "utf-8"
    if prefix in ("latin-1", "iso-8859-1", "iso-latin-1") or prefix.startswith(
        ("latin-1-", "iso-8859-1-", "iso-latin-1-")
    ):
        return "iso-8859-1"
    return value


def _normalize_encoding(value: str) -> str:
    result: list[str] = []
    punctuation = False
    for character in value:
        if character.isalnum() or character == ".":
            if punctuation and result:
                result.append("_")
            if character.isascii():
                result.append(character)
            punctuation = False
        else:
            punctuation = True
    return "".join(result)


def _cookie(line: bytes) -> str | None:
    match = COOKIE_RE.match(line)
    if match is None:
        return None
    try:
        return match.group(1).decode("utf-8")
    except UnicodeDecodeError:
        return "<invalid>"


def _reduced_classification(data: bytes) -> str:
    has_bom = data.startswith(UTF8_BOM)
    body = data[len(UTF8_BOM) :] if has_bom else data
    lines = body.splitlines(keepends=True)
    first = lines[0] if lines else b""
    token = _cookie(first)
    if token is None and BLANK_RE.match(first):
        token = _cookie(lines[1] if len(lines) > 1 else b"")

    if has_bom:
        if token is not None and _get_normal_name(token) != "utf-8":
            return "UNSUPPORTED_SOURCE_ENCODING"
        decoder = "utf-8-sig"
        disposition = "ELIGIBLE_UTF-8-SIG"
    else:
        if token is None:
            decoder = "utf-8"
            disposition = "ELIGIBLE_UTF-8"
        else:
            normalized_name = _get_normal_name(token)
            normalized_lookup_key = _normalize_encoding(normalized_name)
            if not (
                normalized_name == "utf-8"
                or normalized_lookup_key == "utf_8"
                or normalized_lookup_key in UTF8_ALIAS_KEYS
            ):
                return "UNSUPPORTED_SOURCE_ENCODING"
            decoder = "utf-8"
            disposition = "ELIGIBLE_UTF-8"

    try:
        data.decode(decoder, "strict")
    except (LookupError, UnicodeError):
        return "UNSUPPORTED_SOURCE_ENCODING"
    return disposition


def _host_reference_classification(data: bytes) -> str:
    try:
        encoding, _ = tokenize.detect_encoding(io.BytesIO(data).readline)
        data.decode(encoding, "strict")
    except (LookupError, SyntaxError, UnicodeError):
        return "UNSUPPORTED_SOURCE_ENCODING"
    if data.startswith(UTF8_BOM):
        return "ELIGIBLE_UTF-8-SIG"
    try:
        canonical_name = codecs.lookup(encoding).name
    except LookupError:
        return "UNSUPPORTED_SOURCE_ENCODING"
    if canonical_name == "utf-8":
        return "ELIGIBLE_UTF-8"
    return "UNSUPPORTED_SOURCE_ENCODING"


def _worlds(names: list[str]):
    generator = random.Random(198003)
    for _ in range(100_000):
        name = generator.choice(names)
        prefix = generator.choice((b"", UTF8_BOM))
        position = generator.randrange(5)
        cookie = b"# coding: " + name.encode("ascii") + b"\n"
        body = bytes(generator.randrange(256) for _ in range(generator.randrange(60)))
        yield (
            prefix + cookie + body,
            prefix + b"# first\n" + cookie + body,
            prefix + b"\n" + cookie + body,
            prefix + b"x=1\n" + cookie + body,
            prefix + body,
        )[position]


def _digest(classifier, worlds: list[bytes]) -> tuple[str, dict[str, int]]:
    digest = hashlib.sha256()
    counts: dict[str, int] = {}
    for data in worlds:
        outcome = classifier(data)
        counts[outcome] = counts.get(outcome, 0) + 1
        digest.update(outcome.encode("ascii") + b"\0")
    return digest.hexdigest(), counts


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: audit_encoding_contract_reduction.py NAMES_JSON")
    names_path = Path(sys.argv[1])
    names = json.loads(names_path.read_text(encoding="utf-8"))
    if not isinstance(names, list) or not all(isinstance(item, str) for item in names):
        raise SystemExit("names corpus is not a string list")
    worlds = list(_worlds(names))
    reference_digest, reference_counts = _digest(
        _host_reference_classification, worlds
    )
    reduced_digest, reduced_counts = _digest(_reduced_classification, worlds)
    mismatches = sum(
        _host_reference_classification(data) != _reduced_classification(data)
        for data in worlds
    )
    report = {
        "accepted_source_encodings": ["UTF-8", "UTF-8-SIG"],
        "audit_kind": "LANGUAGE_SUPPORT_ENCODING_CONTRACT_REDUCTION",
        "corpus_count": len(worlds),
        "corpus_name_list_sha256": hashlib.sha256(
            names_path.read_bytes()
        ).hexdigest(),
        "function_identity": "r1-python-language-support/0.1",
        "host_reference_counts": reference_counts,
        "host_reference_digest": reference_digest,
        "mismatch_count": mismatches,
        "reduced_counts": reduced_counts,
        "reduced_digest": reduced_digest,
        "semantic_projection_equal": mismatches == 0
        and reference_digest == reduced_digest,
    }
    print(json.dumps(report, ensure_ascii=True, sort_keys=True, separators=(",", ":")))
    return 0 if report["semantic_projection_equal"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

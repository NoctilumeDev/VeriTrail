from __future__ import annotations

import codecs
import encodings.aliases
import hashlib
import json
import random
import sys


def main() -> int:
    codecs_to_probe: set[str] = {
        "ascii",
        "utf-8",
        "utf-8-sig",
        "latin-1",
    }
    codecs_to_probe.update(encodings.aliases.aliases.values())

    reports: dict[str, dict[str, object]] = {}
    for name in sorted(codecs_to_probe):
        try:
            info = codecs.lookup(name)
        except LookupError:
            continue
        digest = hashlib.sha256()
        counts = {"ok": 0, "error": 0, "non_text": 0}
        generator = random.Random(f"decoder:{name}:198003")
        for _ in range(2_000):
            data = bytes(generator.randrange(256) for _ in range(generator.randrange(33)))
            try:
                decoded = data.decode(name, "strict")
            except LookupError as exc:
                counts["non_text"] += 1
                digest.update(b"NON_TEXT\0" + type(exc).__name__.encode("ascii") + b"\0")
            except UnicodeError as exc:
                counts["error"] += 1
                digest.update(
                    b"ERROR\0"
                    + type(exc).__name__.encode("ascii")
                    + b"\0"
                    + str(exc.start).encode("ascii")
                    + b":"
                    + str(exc.end).encode("ascii")
                    + b"\0"
                )
            else:
                counts["ok"] += 1
                digest.update(b"OK\0" + decoded.encode("utf-32-be", "surrogatepass") + b"\0")
        reports[name] = {
            "canonical_name": info.name,
            "counts": counts,
            "digest": digest.hexdigest(),
        }

    document = {
        "audit_kind": "TEXT_DECODER_BEHAVIOR_PROBE",
        "python": sys.version,
        "codec_count": len(reports),
        "samples_per_codec": 2_000,
        "reports": reports,
    }
    print(json.dumps(document, ensure_ascii=True, sort_keys=True, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

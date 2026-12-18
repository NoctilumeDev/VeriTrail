from __future__ import annotations

import encodings.aliases
import io
import json
import sys
import tokenize


def main() -> int:
    data = b'# coding: windows-31j\n' + 'x="\u3042"\n'.encode("cp932")
    report: dict[str, object] = {
        "audit_kind": "HOST_CODEC_LOOKUP_PROBE",
        "python": sys.version,
        "windows_31j_alias": encodings.aliases.aliases.get("windows_31j"),
    }
    try:
        encoding, _ = tokenize.detect_encoding(io.BytesIO(data).readline)
        report["detected_encoding"] = encoding
        try:
            decoded = data.decode(encoding, "strict")
        except Exception as exc:  # audit captures the exact host result
            report["decode_error_type"] = type(exc).__name__
        else:
            report["decode_succeeded"] = decoded.endswith('x="\u3042"\n')
    except Exception as exc:  # audit captures the exact host result
        report["detection_error_type"] = type(exc).__name__
        report["detection_error"] = str(exc)
    print(json.dumps(report, ensure_ascii=True, sort_keys=True, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

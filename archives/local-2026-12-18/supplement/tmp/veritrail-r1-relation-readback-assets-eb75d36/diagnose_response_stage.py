from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any, Mapping


def _safe_message(value: object) -> str:
    text = str(value)
    text = re.sub(r"https?://\\S+", "<url>", text)
    text = re.sub(r"(?i)bearer\\s+\\S+", "Bearer <redacted>", text)
    text = re.sub(r"[0-9a-f]{24,}", "<hex>", text, flags=re.IGNORECASE)
    return text[:1000]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--probe", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--diagnostic", type=Path, required=True)
    parser.add_argument("--target-commit", required=True)
    parser.add_argument("--repository-path", default="README.md")
    parser.add_argument(
        "--literal-marker", default="R1_RELATION_DERIVATION_FREEZE_CANDIDATE"
    )
    args = parser.parse_args()

    spec = importlib.util.spec_from_file_location("r1_candidate_probe", args.probe)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load the readback probe")
    probe = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(probe)

    from veritrail_github.public_render_network import ResponseStageBodyController

    original_handle = ResponseStageBodyController._handle_response
    records: list[dict[str, Any]] = []

    def observed_handle(
        self: ResponseStageBodyController,
        request_id: str,
        params: Mapping[str, Any],
    ) -> None:
        before = self.snapshot()
        try:
            original_handle(self, request_id, params)
        except Exception as error:
            request = params.get("request")
            method = request.get("method") if isinstance(request, Mapping) else None
            records.append(
                {
                    "event": "response-handler-exception",
                    "exception_type": type(error).__name__,
                    "exception_message": _safe_message(error),
                    "method": method if isinstance(method, str) else "UNKNOWN",
                    "resource_type": (
                        params.get("resourceType")
                        if isinstance(params.get("resourceType"), str)
                        else "UNKNOWN"
                    ),
                    "response_status": (
                        params.get("responseStatusCode")
                        if isinstance(params.get("responseStatusCode"), int)
                        and not isinstance(params.get("responseStatusCode"), bool)
                        else None
                    ),
                    "main_document": (
                        params.get("resourceType") == "Document"
                        and params.get("frameId") == self._main_frame_id
                    ),
                    "response_header_count": (
                        len(params.get("responseHeaders"))
                        if isinstance(params.get("responseHeaders"), list)
                        else None
                    ),
                    "before": {
                        "total_response_body_bytes": before.total_response_body_bytes,
                        "delivered_response_body_bytes": before.delivered_response_body_bytes,
                        "completed_responses": before.completed_responses,
                        "closed_streams": before.closed_streams,
                        "active_streams": before.active_streams,
                    },
                }
            )
            raise

    ResponseStageBodyController._handle_response = observed_handle
    exit_code = 0
    top_error: dict[str, str] | None = None
    try:
        probe.run(
            output=args.output.resolve(),
            owner="NoctilumeDev",
            repository="VeriTrail",
            target_commit_sha=args.target_commit,
            repository_path=args.repository_path,
            literal_marker=args.literal_marker,
        )
    except Exception as error:
        exit_code = 1
        top_error = {
            "type": type(error).__name__,
            "message": _safe_message(error),
        }
    finally:
        args.diagnostic.parent.mkdir(parents=True, exist_ok=True)
        args.diagnostic.write_text(
            json.dumps(
                {
                    "schema_version": "diagnostic/0.1",
                    "gate_evidence": False,
                    "target_commit_sha": args.target_commit,
                    "repository_path": args.repository_path,
                    "response_handler_records": records,
                    "top_error": top_error,
                },
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
    print(args.diagnostic.read_text(encoding="utf-8"))
    return exit_code


if __name__ == "__main__":
    sys.exit(main())

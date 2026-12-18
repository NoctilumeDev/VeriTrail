from __future__ import annotations

import copy
from typing import Any

from veritrail.acceptance_plan import seal_acceptance_plan

import readback_base as base


base.ACCEPTANCE_ID = "r1-relation-observation-qualification-contract-freeze-readback"
base.ACCEPTANCE_KIND = (
    "R1_RELATION_OBSERVATION_COMPOSITION_QUALIFICATION_CONTRACT_FREEZE_READBACK"
)
base.BOUNDARY = "ANONYMOUS_PUBLIC_EXACT_SHA_INSTALLED_PRODUCT"
base.SUMMARY_NAME = (
    "r1-relation-observation-composition-qualification-contract-freeze-summary.json"
)


def _readback_plan(original: Any, **kwargs: Any) -> dict[str, Any]:
    sealed = original(**kwargs)
    draft = copy.deepcopy(sealed)
    draft.pop("seal", None)
    draft["plan_id"] = base.ACCEPTANCE_ID
    draft["question"] = (
        "Does the anonymous installed-product readback retain the predeclared "
        "exact R1 Relation observation-domain and composition-qualification "
        "frozen-contract fact?"
    )
    draft["governance"]["drafter_ref"] = (
        "probe:r1-relation-observation-composition-qualification-contract-freeze-readback"
    )
    draft["reproduction_steps"] = [
        "Install the frozen public Core and GitHub Evidence wheels.",
        "Preinstall the matching Chromium for Playwright 1.62.0.",
        "Run an anonymous paired API and public-render readback at the exact contract-freeze publication main SHA.",
    ]
    return seal_acceptance_plan(draft)


base._readback_plan = _readback_plan


if __name__ == "__main__":
    raise SystemExit(base.main())

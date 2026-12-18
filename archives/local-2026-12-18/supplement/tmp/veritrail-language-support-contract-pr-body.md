## Intent

Freeze the semantic surface of Language Support qualification before any classifier, parser, Fact, or Coverage implementation begins.

The existing audits establish the denominator and authority owners but leave several worlds indistinguishable: path identity from exact source identity, declaration detection from whole-source decoding, first-failure output from complete reason composition, and semantic equality from live continuation authority. This contract defines one total deterministic qualification function without selecting a persistence route or public carrier.

## Scope and boundaries

- Change level: `L2_CONTRACT + L3_SYSTEM_DESIGN + L0_DOCUMENTATION`
- Affected owners and consumers: SourceSnapshot, sealed ReviewPolicy, frozen DerivationProfile, deterministic application, future Parse gate
- Explicit non-goals: runtime classifier, parser/AST/Fact work, Schema/corpus/identity-vector changes, persistence selection, shared receipt, ReviewSliceSet/CoverageLedger, Evidence/Manifest/publisher/Bundle, CLI/Workbench/Core
- Frozen contracts, tags, and release coordinates remain unchanged.

The candidate freezes:

- canonical Language Support semantic input meaning, distinct from broader history coordinates;
- `r1-python-language-support/0.1`;
- Python 3.10 BOM/cookie detection, versioned codec normalization/lookup, whole-source decode, and accepted-set membership;
- predicate applicability and complete canonical failed-reason composition;
- stage ownership and exactly-one denominator closure;
- semantic-result reuse without attempt-authority inheritance;
- the one-way Parse consumer boundary.

Persistence remains an explicit non-decision.

## Executable evidence

```text
Python 3.10 normal: frozen R1 Schema + Markdown modules -> 40/40 PASS
Python 3.10 -O:     frozen R1 Schema + Markdown modules -> 40/40 PASS
Python 3.13 normal: frozen R1 Schema + Markdown modules -> 40/40 PASS
Python 3.13 -O:     frozen R1 Schema + Markdown modules -> 40/40 PASS
docs static gate:   5 files / 449 relative links / 87 headings / 6 required markers -> PASS
git diff --check -> PASS
```

The first local four-grid command omitted the current worktree `src` root. All 37 Schema tests executed successfully, but `tests.test_markdown` did not start because `veritrail` could not be imported. This is retained as a local test-entry setup failure, not a product failure and not an earlier 40/40 run. The final four-grid explicitly bound `PYTHONPATH` to this worktree.

## Negative and boundary behavior

`LSC-000..011` reject path-only identity, detect-only encoding success, host codec drift, first-reason classification, invented inapplicable reasons, Language Support syntax claims, missing/duplicate closure, cross-attempt authority inheritance, assumed public blob reacquisition, and Provider self-certification.

Raw blob bytes remain exact function input verified against inventory object/content coordinates; they are not copied into semantic identity.

## Public contract and compatibility

README, AGENTS, the precontract audit, milestones, and new document 198 are updated. Public status advances only to:

```text
R1_LANGUAGE_SUPPORT_QUALIFICATION_PRECONTRACT_AUDITED
R1_LANGUAGE_SUPPORT_QUALIFICATION_CONTRACT_CANDIDATE
R1_LANGUAGE_SUPPORT_QUALIFICATION_IMPLEMENTATION_NOT_STARTED
```

No public Schema, runtime behavior, package, CLI, release coordinate, or immutable historical artifact changes. Contract freeze and any implementation authority require a later independent freeze publication.

## Checklist

- [x] This pull request has one coherent intent.
- [x] I ran the repository-declared gates for every changed layer and recorded the results above.
- [x] No runtime behavior changed; deterministic negative boundaries are frozen as contract falsifiers.
- [x] I checked the relevant negative and boundary paths.
- [x] Browser/process/package/release acceptance is not claimed by this docs-only candidate; remote Public CI and later exact-main gates remain independent requirements.
- [x] Public documentation and version coordinates match the executable facts.
- [x] No secret, personal data, machine-specific path, unredacted trace, or generated runtime artifact is committed.
- [x] The change does not broaden Core, Starter, Authoring Skill, Workbench, or Verdict authority.

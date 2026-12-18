## Intent

Implement the private closed Relation derivation seam authorized by [the frozen Relation contract](https://github.com/NoctilumeDev/VeriTrail/blob/04cdc6bd3aa33ee77819af9e5764591d3469004c/docs/170-r1-relation-derivation-contract-freeze-publication.md). A Relation run now consumes an exact composed FactSet through a versioned operand, runs in its own bounded execution cell after the Fact-stage join, and preserves typed no-start or terminal history without gaining RelationSet or publication authority.

## Scope and boundaries

- Change level: `L2_CONTRACT` for the private relation-only `/0.2` identity/wire correction and `L3_SYSTEM` for the integrated two-stage controller.
- Affected owners and consumers: private Review Attention Fact composition, BudgetContext, Relation Provider/application execution cell, and private run history.
- Explicit non-goals: full Relation/import-resolution algorithm, RelationSet admission or RelationConflict, public Provider SPI, publisher/Manifest, CLI/Workbench, Slice, Coverage, D, Cu, or Q.
- Frozen contracts, tags, and release coordinates that remain unchanged: Fact provider operands `/0.1`, public Review schemas and corpus bytes, package public API, README/START_HERE, and every existing release coordinate.

## Executable evidence

```text
py -3.10 -m unittest discover -s plugins/review-attention/tests -p "test_*.py" -> 178 tests, OK
py -3.10 -O -m unittest discover -s plugins/review-attention/tests -p "test_*.py" -> 178 tests, OK
py -3.13 -m unittest discover -s plugins/review-attention/tests -p "test_*.py" -> 178 tests, OK
py -3.13 -O -m unittest discover -s plugins/review-attention/tests -p "test_*.py" -> 178 tests, OK
py -3.10 -m unittest tests.test_review_r1_schema_payload tests.test_review_r1_derivation_evidence_schema_correction -> 27 tests, OK
py -3.13 -m unittest tests.test_review_r1_schema_payload tests.test_review_r1_derivation_evidence_schema_correction -> 27 tests, OK
py -3.10/-3.13 -m py_compile <all changed Python files> -> success
py -3.13 -m pip wheel --no-deps --no-build-isolation plugins/review-attention -> success
clean Python 3.13 venv install/import/private-export probe -> success
final wheel SHA-256 -> dea2b8fc00d843185fe2f9629f9183fe49ebd5d91d158dd3c7b1b3b4483dea0d
```

## Negative and boundary behavior

The regression matrix distinguishes successful empty output, upstream no-start, unavailable, failed, deadline, cancellation, memory stop, FactConflict, optional-source gap, required-source failure, and absent normal FactSet. A real Job memory event produces `EXECUTION_MEMORY_BUDGET` with no Relation candidate. A closed Provider that mutates its received FactSet/fact/blob mappings changes only its owned copy; application canonicalization retains the independently validated operand. Provider failure or nonconformant output retains no prefix candidate, final provider-run projections keep reported Fact/Relation IDs empty, and Relation code remains private and nonpublishing.

## Public contract and compatibility

README, START_HERE, schemas, CLI help, examples, CI, SECURITY, release notes, package version, and public exports are unchanged. The new protocol and `/0.2` operands are relation-only private identities. Existing Fact runs keep `/0.1`, and no historical Artifact, ProviderRun, evidence, or frozen vector is reinterpreted.

## Checklist

- [x] This pull request has one coherent intent.
- [x] I ran the repository-declared gates for every changed layer and recorded the results above.
- [x] I added or updated deterministic regression coverage when behavior changed.
- [x] I checked the relevant negative and boundary paths.
- [x] I performed real browser/process/package/release acceptance when automated tests alone were insufficient.
- [x] Public documentation and version coordinates match the executable facts.
- [x] No secret, personal data, machine-specific path, unredacted trace, or generated runtime artifact is committed.
- [x] The change does not silently broaden Core, Starter, Authoring Skill, Workbench, or Verdict authority.

The frozen Language Support parse-gate contract needs an attempt-neutral value that states exactly which qualified source bodies belong to one child operation before any live claim or wire correction exists. This PR implements doc208 stage A only: a private canonical `source-operation-projection/0.1`, three mechanical constructors for Fact derivation, Relation derivation, and Relation observation, and use-time integrity seals.

The projection binds the exact Language Support classification, Provider descriptor, downstream FactSet/domain/assignment coordinate, complete eligible upper bound, and canonical stage-specific operation set. Callers cannot submit a path set. Relation paths are recovered from canonical Fact anchors; observation paths are recovered from the selected Provider's exact assigned observation items. The value contains no source bodies, attempt, budget, continuation, claim, Artifact, Evidence, Coverage, Schema, wire, controller, or publication authority.

Scope remains at stage A. This PR does not implement the stage B same-attempt gate, C-E wire/operands corrections, F controller integrations, G broad hardening, persistence, Parse/Fact fulfillment, ReviewSliceSet, or Coverage.

Validation on final commit `1484420de9461a0360b754e80f16d17c9e6c162a`:

- Stage A targeted: 14/14 on CPython 3.10.6 normal and `-O`; 14/14 on CPython 3.13.13 normal and `-O`.
- Full Review Attention suite: 330/330 on CPython 3.10.6 normal (440.757s) and `-O` (439.572s); 330/330 on CPython 3.13.13 normal (439.834s) and `-O` (440.016s).
- Exact diff: three new private/test files only, +1481/-0.
- Static: `git diff --check`, Python compilation, UTF-8 without BOM, LF/final LF, no lines over 88 characters, no top-level exports.

Preserved setup/test observations:

- The first targeted command used repository-root `PYTHONPATH` values from the plugin working directory, so test discovery failed before product code ran. The corrected command used `src;tests`.
- While adding a same-source/different-assignment identity assertion, the test variable was inserted in the preceding test and produced `NameError`; the product code did not reach the new assertion. Only the fixture placement was corrected, and the final four lanes above include the corrected bytes.
# ENH-E11 v2 — Target architecture decision candidate

Document class: Architecture ADR (Planning)
Status: AUTHOR_RECONSTRUCTED / Owner effective contract confirmation pending
Baseline: a87334ba9736a2e039bdcb47f4b3ca476da1f7f5

## 1. Decision context

Old DEC09, later Local/Privacy simplifications and approved G01 amendments specify the product/science boundary. New Workflow delegates internal design. Current baseline source confirms that Product v2 CLI/ScientificCore/causal workflow remain separate from the new Local implementation. No new product-scope decision is proposed.

## 2. Target decisions

1. Local Scientific Domain/Kernel owns scientific meaning, immutable values, normalized results and invariants. No optional-library object, CLI, Product ORM/Worker or Web dependency in pure domain.
2. Local Application owns execution lifecycle and validates Method/Design/Estimand/eligibility before execution. It depends on abstract ports and domain, not concrete CLI or Product execution. CLI is composition/argument/wire boundary. Backend adapters own actual dependency import/version/API and scientific execution under Domain meaning.
3. Local persistence is durable file bundle, not Product DB. TrustedRoot + verified refs + strict canonical/hash domains; no-clobber atomic publish, private staging, independent readback, explicit technical/indeterminate state. No DB migration.
4. Preserve existing Product v2 entry/ABI, graph/version authority, Review/Override and Navigation/Execution separation. New Local Graph uses immutable content hash and typed source/parent scientific provenance. Do not infer scientific validity from serialization.
5. Local has one pure Method policy; legacy Product consumer bridge is deferred to G10, not G01. No duplicate independent rules in new Local, no silent legacy mutation.
6. Single Study opt-in and real privacy constraints (G05); aggregate-only G01. Internal Factory/Port/Session details are delegated to Coding within protected semantics; same-attempt abort, dependency inversion, actual descriptor and Policy recheck are invariants, not optional.
7. Keep distinct Estimand/Design/inference availability/negative status, independent scientific acceptance and method-specific coverage. P1-M06 BK=null only; genuine negative producer and BK-positive deferred separately.

## 3. Alternatives rejected or deferred

- Product lifecycle reuse through DB/Worker: violates local independence and scope.
- Separate copies of scientific estimators because CLI is new: duplication and divergence; reuse actual compatible scientific kernel.
- Freeze every internal Class.Method: incompatible with delegated design; protect only required scientific/functional/public/important architecture constraints.
- Immediate Product policy migration: contradicts adopted G10 bridge timing.
- General directory restructuring or unrelated technical debt resolution: out of ENH-E11 scope absent demonstrated blocker.

## 4. Verification / authority

Require architecture/import boundary tests, actual local CLI/FS/Reader, fixed wire and old Product ABI, method-specific independent science. Scope and contract are stated in [04](../../00_enhance_background/04_design_revision.md), 06/Pxx/07 will contain complete operative constraints. DD is A/B design input, not general runtime authority. This ADR is an author-side consolidation of old approved semantics; no new Owner signature, no grant, no independent PASS.

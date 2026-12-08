# G01 P00 — Work Package Plan (authoring only)

Status: DRAFT. P00 is not runtime authority or a coding unit. G01 one independently accepted full Local DISCOVER + FCI semantic guarantee, five bounded execution units.
| Package | Depends on | Scope | Exit |
|---|---|---|---|
| P01 | NONE | Local Study / ContentRef / Canonical Codec / Manifest value | assigned implementation + actual focused verification + checkpoint |
| P03 | P01 | PAG / Graph semantics and provenance | assigned implementation + actual focused verification + checkpoint |
| P02 | P01,P03 | TrustedRoot / actual reference I/O / Publisher / Reader / Privacy | assigned implementation + actual focused verification + checkpoint |
| P04 | P01,P03,P02 | Single Local Method authority / FCI capability and eligibility | assigned implementation + actual focused verification + checkpoint |
| P05 | P02,P03,P04 | Local Application / CLI composition / legacy mapping | assigned implementation + actual focused verification + checkpoint |
Order P01→P03→P02→P04→P05. P02 establishes neutral verified-content and artifact port contracts consumed by P04; P03 is pure Graph, capability-bound request contracts belong to P04. Shared changes require impact/checkpoint verification; no concurrency assumption. P02 now consumes completed P03, preventing known old reader/provenance timing conflict. After all five complete, Assembly performs Gate integration and fixes Candidate. Only independent 07/999 releases downstream.

"""One monitored attempt through the fixed candidate's production dispatcher."""
import hashlib
import json
import sys

from t3_protocol import NAMES, data, failure, score

from ariadne.capabilities.causal.method_registry import (
    LOCAL_FCI, LocalMethodCapabilityAdapter, MethodCapabilityRegistry,
)
from ariadne.capabilities.causal.ports.content_ref import VerifiedContent
from ariadne.causal.discovery.contracts import DiscoveryDesign, ValidatedDiscoveryRequest
from ariadne.interfaces.cli.local_causal.config_decoder import StrictLocalConfigDecoder
from ariadne.interfaces.cli.local_causal.manifest import ArtifactDescriptor
from ariadne.scientific.causal_methods.discovery import (
    FciBackend, FciDiscoveryAdapter, FciRuntimeObservation,
)
from ariadne.scientific.causal_methods.fci_eligibility import ScientificEligibilityPolicy
from ariadne.scientific.ports.capability import ValidatedCapabilityRequest
from ariadne.scientific.ports.causal import LocalDiscoveryDispatcher
from ariadne.shared.content_ref import ContentRef, ContractViolation
from ariadne.shared.serialization import jcs

MIME = "application/json"
ABI = "fb317b20b82d6490b5765b808de14b8847157b10698cd34683e47eba0b63f5d1"


class Sink:
    def __init__(self):
        self.writes = {}

    def stage_bytes(self, key, body, media_type, classification):
        if key in self.writes:
            raise ValueError("duplicate stage write")
        self.writes[key] = body
        return ArtifactDescriptor(key, hashlib.sha256(body).hexdigest(), len(body),
                                  media_type, classification, "PRIVATE")


def evidence(name, payload, identity=None):
    raw = json.dumps(payload, allow_nan=False).encode()
    ref = ContentRef(identity or name, f"inputs/{name}.json", hashlib.sha256(raw).hexdigest(), MIME, None)
    return VerifiedContent(ref, raw, len(raw))


def decode_dataset(content):
    payload = json.loads(content.data)
    return tuple(payload["columns"]), tuple(map(tuple, payload["rows"]))


def request(ci, rows, registry, run_id):
    question = evidence("question", {"question_id": "q", "research_question": "T3 fixture",
                                    "population": "Synthetic", "analysis_goal": "GRAPH_STRUCTURE"}, "q")
    variables = ([{"name": name, "measurement_scale": "CONTINUOUS"} for name in NAMES] if ci == "fisherz"
                 else [{"name": name, "measurement_scale": "CATEGORICAL", "category_codes": [0, 1]} for name in NAMES])
    design_wire = {
        "design_id": "design", "question_id": "q", "design_kind": "OBSERVATIONAL_GRAPH_DISCOVERY",
        "variables": variables, "background_knowledge": None,
        "assumptions": {"causal_markov_declared": True, "faithfulness_declared": False,
                        "acyclicity_declared": True, "latent_confounding_possible": True, "sampling_unit": "row"},
    }
    design_content = evidence("design", design_wire)
    dataset = evidence("dataset", {"columns": NAMES, "rows": rows})
    study = StrictLocalConfigDecoder().decode(jcs.canonical_bytes({
        "schema_version": "e11-local-study/1", "run_id": run_id,
        "operation": "DISCOVER", "analysis_mode": "EXPLORATORY",
        "inputs": {"question": question.ref.to_payload(), "design": design_content.ref.to_payload(),
                   "dataset": dataset.ref.to_payload(), "graph": None, "identification": None},
        "estimand": {"family": "GRAPH_STRUCTURE", "population": "OBSERVED_VARIABLES", "contrast": "NOT_APPLICABLE"},
        "method": {"id": "P1-M06", "backend": "causal-learn",
                   "config": {"indep_test": ci, "alpha": .05, "depth": -1, "max_path_length": -1,
                              "background_knowledge": None}},
        "inference": {"requested": False, "confidence_level": None}, "randomness": {"seed": None},
        "privacy": {"classification": "AGGREGATE", "row_export_requested": False},
    }), declared_format="json")
    design = DiscoveryDesign.from_payload(design_wire, question_id="q", background_knowledge=None)
    capability_request = ValidatedCapabilityRequest(study, design, LOCAL_FCI.method_id, LOCAL_FCI.backend_id, ci)
    capability = LocalMethodCapabilityAdapter(registry).resolve(capability_request)
    return ValidatedDiscoveryRequest(capability_request, capability, question, design_content, dataset, decode_dataset)


def attempt(root, dgp, ci, replicate, control=None):
    rows, stream, digest = data(root, dgp, ci, replicate)
    if control == "ineligible":
        rows = [[0, 0, 0]] * len(rows)
        # Mark the injected fixture distinctly. Formal attempts never take this branch.
        digest = hashlib.sha256(json.dumps(rows).encode()).hexdigest()
    print(json.dumps({"stream_sha256": stream, "data_sha256": digest}), flush=True)
    eligible = False

    class ObservedBackend(FciBackend):
        def fit(self, request, values):
            nonlocal eligible
            eligible = True
            print(json.dumps({"eligible": True}), flush=True)
            return super().fit(request, values)

    registry = MethodCapabilityRegistry(
        {LOCAL_FCI.method_id: LOCAL_FCI},
        {LOCAL_FCI.method_id: lambda: FciDiscoveryAdapter(
            descriptor=LOCAL_FCI, backend_factory=ObservedBackend, policy=ScientificEligibilityPolicy(lambda: True))},
        FciRuntimeObservation("0.1.4.8", ABI, None), (),
    )
    req = request(ci, rows, registry, f"t3-{dgp.lower()}-{ci}-{replicate}")
    sink = Sink()
    try:
        outcome = LocalDiscoveryDispatcher(registry).discover(req, sink=sink)
    except ContractViolation as error:
        code = error.reason.code
        return dict(status="TECHNICAL_FAILURE", reason=code, eligible=eligible,
                    contract_violation=bool(sink.writes) or code in {
                        "BACKEND_GRAPH_INVALID", "BACKEND_GRAPH_NODE_MISMATCH", "BACKEND_API_MISMATCH"},
                    scores=failure(dgp))
    graph = outcome.graph
    edges = [(e.source, e.target, e.source_mark, e.target_mark) for e in graph.edges]
    try:
        body = sink.writes.get("graph.json")
        if (not eligible or set(sink.writes) != {"graph.json"}
                or hashlib.sha256(body).hexdigest() != outcome.artifact.sha256
                or graph.provenance.ci_test != ci
                or graph.provenance.source_refs.dataset != req.dataset.ref
                or any(e.lag is not None for e in graph.edges)):
            raise ValueError("graph artifact or provenance contract")
        metrics = score(dgp, graph.nodes, edges)
    except ValueError as error:
        return dict(status="TECHNICAL_FAILURE", reason=str(error), eligible=eligible,
                    contract_violation=True, scores=failure(dgp))
    return dict(status="VALID_PAG", reason=None, eligible=eligible, contract_violation=False,
                scores=metrics, graph_sha256=outcome.artifact.sha256, nodes=graph.nodes, edges=edges)


if __name__ == "__main__":
    if sys.argv[1:] == ["probe"]:
        from pathlib import Path
        import ariadne.scientific.causal_methods.discovery as production

        observation = FciBackend().probe()
        print(json.dumps({"version": observation.distribution_version,
                          "abi": observation.api_signature_hash, "reason": observation.reason,
                          "module": str(Path(production.__file__).resolve())}))
    else:
        root, dgp, ci, replicate, *control = sys.argv[1:]
        print(json.dumps(attempt(int(root), dgp, ci, int(replicate), *control), allow_nan=False), flush=True)

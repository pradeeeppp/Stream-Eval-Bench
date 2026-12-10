import json
import pytest
from stream_eval.core.models import VideoPacket
from stream_eval.revision_harness import Event, Episode, RevisionSDK, evaluate, agentic_revise


@pytest.fixture
def scenario(tmp_path):
    def packet(pid, start, end):
        path = tmp_path / (pid + ".png")
        # Test doubles deliberately use opaque bytes, not real visual inference.
        path.write_bytes(pid.encode())
        return VideoPacket(pid, start, end, frames=[path])
    a, b, r = packet("a", 0, 2), packet("b", 3, 4), packet("r", 0, 1)
    return [Event("E1", 0, 2, "color", a), Event("E2", 3, 4, "color", b)], [a, b, r]


def model(prompt, packets):
    pid = packets[0].packet_id
    if "Which anchor" in prompt:
        return json.dumps({"event_id": "E2" if pid == "b" else "E1"})
    return json.dumps({"value": {"a": "unknown", "b": "blue", "r": "red"}[pid]})


def test_late_revision_and_preservation(scenario):
    events, arrivals = scenario
    result = evaluate(Episode(events, arrivals, {"E1":"red","E2":"blue"}, ("E1",)), model)
    assert result["state"] == {"E1":"red","E2":"blue"}
    assert result["snapshots"][-1]["before"]["E2"] == result["snapshots"][-1]["after"]["E2"]
    assert result["accuracy"] == 1
    assert result["justified_correction_rate"] == 1
    assert result["collateral_corruption_rate"] == 0
    assert not result["qualified_for_streaming_claim"]
    assert any(x.get("late") for x in result["trace"])


def test_wrong_binding_and_future_access(scenario):
    events, arrivals = scenario
    s = RevisionSDK(events, lambda *args: '{"event_id":"E2"}')
    s.ingest(arrivals[0])
    assert s.search("a") == ["E1"]
    assert not s.revise("a")
    with pytest.raises(KeyError):
        s.search("r")
    assert s.state() == {"E1":"unknown","E2":"unknown"}


def test_commit_stale_duplicate_and_mutation(scenario):
    events, arrivals = scenario
    s = RevisionSDK(events, model)
    for p in arrivals:
        s.ingest(p)
    r = s.verify("r","E1")
    with pytest.raises(ValueError, match="stale"):
        s.commit(r.receipt_id, 7)
    s.commit(r.receipt_id, 0)
    with pytest.raises(ValueError, match="consumed"):
        s.commit(r.receipt_id, 1)
    r2 = s.verify("r","E1")
    with pytest.raises(ValueError, match="duplicate"):
        s.commit(r2.receipt_id, 1)
    arrivals[-1].frames[0].write_bytes(b"changed")
    with pytest.raises(ValueError, match="changed"):
        s.search("r")


def test_budget_and_invalid_schema(scenario):
    events, arrivals = scenario
    s = RevisionSDK(events, lambda *args:'{"event_id":"E1","event_id":"E2"}', 1)
    s.ingest(arrivals[0])
    assert not s.revise("a")
    assert not s.revise("a")
    assert s.calls == 1


def test_disagreement(scenario):
    events, arrivals = scenario
    answers = iter(['{"event_id":"E1"}','{"event_id":"unknown"}'])
    s = RevisionSDK(events, lambda *args: next(answers))
    s.ingest(arrivals[0])
    with pytest.raises(ValueError, match="disagreement"):
        s.verify("a","E1")
    assert not s.receipts


def test_agentic_loop(scenario):
    events, arrivals = scenario
    plans = iter(['{"action":"verify","event_id":"E1"}','{"action":"commit","receipt_id":0}'])
    def backend(prompt, packets):
        return next(plans) if prompt.startswith("Choose one") else model(prompt, packets)
    s = RevisionSDK(events, backend)
    s.ingest(arrivals[0])
    s.ingest(arrivals[-1])
    assert agentic_revise(s,"r")
    assert s.state()["E1"] == "red"
    assert s.calls == 6

def test_stale_receipt_cannot_be_reused_after_another_commit(scenario):
    events, arrivals = scenario
    s = RevisionSDK(events, model)
    for p in arrivals:
        s.ingest(p)
    old = s.verify("r","E1")
    current = s.verify("r","E1")
    s.commit(current.receipt_id, 0)
    with pytest.raises(ValueError, match="stale"):
        s.commit(old.receipt_id, 1)

def test_region_tools(scenario):
    from PIL import Image
    events, arrivals = scenario
    for p in arrivals:
        Image.new("RGB", (20, 20), "red").save(p.frames[0])
    def vision(prompt, packets):
        if "Which anchor" in prompt:
            return '{"event_id":"E1"}'
        with Image.open(packets[0].frames[0]) as img:
            assert img.width <= 20
            return '{"value":"red"}'
    s = RevisionSDK(events, vision)
    s.ingest(arrivals[0])
    s.ingest(arrivals[-1])
    with pytest.raises(ValueError, match="tiny"):
        s.inspect_region("r","color",[0,0,.01,.01])
    r = s.verify("r","E1",box=[.1,.1,.8,.8])
    s.commit(r.receipt_id,0)
    assert s.state()["E1"] == "red"
    assert len([t for t in s.trace if t["tool"] == "region"]) == 2

"""Arrival-only evaluation, existing backend bridge, and diagnostic metrics."""
from __future__ import annotations
from dataclasses import dataclass
from stream_eval.core.models import Observation, VideoPacket
from .sdk import Event, RevisionSDK, UNKNOWN


def adapt_backend(backend):
    """Bridge existing Stream-Eval backends; no prior response is passed."""
    class FreshObservation(Observation):
        def formatted_prompt(self):
            return self.task_prompt

    def call(prompt, packets):
        observation = FreshObservation(0, 1, packets, max(p.capture_end for p in packets),
                                       prompt, {}, previous_memory="{}")
        return backend.generate(observation)
    return call


@dataclass
class Episode:
    events: list[Event]
    arrivals: list[VideoPacket]
    expected: dict  # evaluator only; never supplied to SDK
    revision_targets: tuple = ()
    gates: dict = None


def evaluate(episode, backend, max_calls=100, policy=None):
    sdk = RevisionSDK(episode.events, backend, max_calls)
    snapshots = []
    for packet in episode.arrivals:
        before = sdk.state()
        changed = sdk.ingest(packet)
        if changed:
            (policy or (lambda s, p: s.revise(p)))(sdk, str(packet.packet_id))
        after = sdk.state()
        snapshots.append({"packet": str(packet.packet_id), "before": before, "after": after})
    final = sdk.state()
    expected = episode.expected
    targets = set(episode.revision_targets)
    if not targets <= set(expected):
        raise ValueError("unknown revision target")
    correct = {k for k, v in expected.items() if final.get(k) == v}
    preserved = [k for k in expected if k not in targets]
    # Last arrival is the reveal in the current controlled protocol.
    before = snapshots[-1]["before"] if snapshots else final
    revisable = [k for k in targets if before.get(k) != expected[k]]
    previously_correct = [k for k in preserved if before.get(k) == expected[k]]
    collateral = [k for k in previously_correct if final.get(k) != expected[k]]
    unjustified = [k for k in preserved if before.get(k) != final.get(k) and final.get(k) != expected[k]]
    gates = episode.gates or {}
    qualified = all(gates.get(k) is True for k in ("perception", "joint", "chronological", "initial_uncertainty"))
    return {
        "state": final, "snapshots": snapshots, "trace": sdk.trace, "model_calls": sdk.calls,
        "accuracy": len(correct)/len(expected) if expected else None,
        "target_accuracy": len(correct & targets)/len(targets) if targets else None,
        "non_target_accuracy": len(correct & set(preserved))/len(preserved) if preserved else None,
        "justified_correction_rate": sum(k in correct for k in revisable)/len(revisable) if revisable else None,
        "collateral_corruption_rate": len(collateral)/len(previously_correct) if previously_correct else None,
        "false_non_target_revision_count": len(unjustified),
        "coverage": sum(v != UNKNOWN for v in final.values())/len(final) if final else None,
        "qualified_for_streaming_claim": qualified,
    }

"""Run controlled real-image pilot using existing model backends."""
import argparse
import json
from pathlib import Path

from stream_eval.core.models import VideoPacket
from stream_eval.core.agents import LocalHuggingFaceBackend
from .sdk import Event, strict_json
from .environment import Episode, evaluate, adapt_backend
from .policy import agentic_revise


def cases(protocol):
    data = json.loads(protocol.read_text(encoding="utf-8"))
    for case in data["cases"]:
        records = case["records"]
        for target in range(len(records)):
            # Broad overlapping intervals deliberately hide exact correspondence;
            # the agent must visually match incoming evidence to the anchors.
            low, high = min(r["source_time"] for r in records), max(r["source_time"] for r in records)
            events, arrivals = [], []
            for record in records:
                t = record["source_time"]
                p = VideoPacket(record["id"]+"-partial", t, t,
                                frames=[protocol.parent / record["partial"]])
                events.append(Event(record["id"], low, high, case["question"], p))
                arrivals.append(p)
            r = records[target]
            t = r["source_time"]
            arrivals.append(VideoPacket("reveal", t, t, frames=[protocol.parent / r["full"]]))
            expected = {record["id"]: record["value"] if i == target else "unknown"
                        for i, record in enumerate(records)}
            yield case["id"] + "-" + r["id"], Episode(events, arrivals, expected, (r["id"],))


def baseline(episode, backend):
    memory = "{}"
    packets = []
    trace = []
    for p in episode.arrivals:
        packets.append(p)
        prompt = ("Track historical records " + json.dumps([e.event_id for e in episode.events])
                  + ". The first two media are anchors in that order, when present. "
                  + "The third media, when present, reveals ONE anchor. "
                  + episode.events[0].field +
                  " Return a JSON object of event IDs to values; use unknown for hidden facts. "
                  + "Previous answer: " + memory)
        memory = backend(prompt, packets)
        trace.append({"prompt":prompt, "raw":memory, "packets":[str(x.packet_id) for x in packets]})
    try:
        state = strict_json(memory)
    except (ValueError, TypeError):
        state = {}
    return {"state": state, "accuracy": sum(state.get(k) == v for k, v in episode.expected.items())/len(episode.expected),
            "model_calls": len(trace), "trace": trace}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--protocol", type=Path, default=Path("experiments/evidence_revision_pilot/direct_revision/protocol.json"))
    parser.add_argument("--model", required=True, help="Local model path or Hugging Face model ID")
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--dtype", default="float32")
    parser.add_argument("--policy", choices=("automatic","agentic"), default="automatic")
    parser.add_argument("--budget", type=int, default=30)
    parser.add_argument("--limit", type=int, default=6)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    backend = adapt_backend(LocalHuggingFaceBackend(args.model, args.device, args.dtype))
    results = []
    for i, (key, episode) in enumerate(cases(args.protocol)):
        if i >= args.limit:
            break
        results.append({"case": key, "expected": episode.expected,
                        "baseline": baseline(episode, backend),
                        "harness": evaluate(episode, backend, args.budget,
                                            agentic_revise if args.policy == "agentic" else None)})
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({"model": args.model, "policy": args.policy,
                                          "budget": args.budget, "results": results}, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()

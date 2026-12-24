"""Optional model-directed tool loop with explicit action and inference budgets."""
import json
from .sdk import strict_json


def agentic_revise(sdk, packet_id, max_steps=6):
    """Planner sees metadata/tool feedback; visual subcalls stay belief-blind.

    The planner cannot write a value directly or fabricate a receipt. A fresh
    action loop is started for each arrival, and no ground truth is exposed.
    """
    candidates = sdk.search(packet_id)
    feedback = []
    for _ in range(max_steps):
        try:
            action = sdk._ask("plan", "Choose one JSON action for the current packet. "
                              "Tools: search, inspect(event_id), inspect_region(event_id,box), verify(event_id) or verify(event_id,box), "
                              "commit(receipt_id), finish. box is normalized [x1,y1,x2,y2]. Use action and named arguments only. "
                              "Candidates: " + json.dumps(candidates) +
                              ". Feedback: " + json.dumps(feedback), [sdk._packet(packet_id)])
            name = action.get("action")
            if name == "finish" and set(action) == {"action"}:
                return False
            if name == "search" and set(action) == {"action"}:
                result = candidates
            elif name == "inspect" and set(action) == {"action", "event_id"} and action["event_id"] in candidates:
                result = sdk.inspect(packet_id, sdk.events[action["event_id"]].field)
            elif name == "inspect_region" and set(action) == {"action", "event_id", "box"} and action["event_id"] in candidates:
                result = sdk.inspect_region(packet_id, sdk.events[action["event_id"]].field, action["box"])
            elif name == "verify" and set(action) in ({"action", "event_id"}, {"action", "event_id", "box"}):
                r = sdk.verify(packet_id, action["event_id"], box=action.get("box"))
                result = {"receipt_id": r.receipt_id, "event_id": r.event_id}
            elif name == "commit" and set(action) == {"action", "receipt_id"}:
                rid = action["receipt_id"]
                r = sdk.receipts[rid]
                if r.packet_id != packet_id:
                    raise ValueError("receipt not issued for current arrival")
                sdk.commit(rid, sdk.claims[r.event_id].version)
                return True
            else:
                raise ValueError("invalid tool action")
            feedback.append({"action": name, "result": result})
        except (ValueError, TypeError, KeyError) as exc:
            feedback.append({"error": str(exc)})
            sdk._log("rejected_action", reason=str(exc))
            if sdk.calls >= sdk.max_calls:
                break
    sdk._log("abstain", packet=packet_id, reason="planner stopped or budget exhausted")
    return False

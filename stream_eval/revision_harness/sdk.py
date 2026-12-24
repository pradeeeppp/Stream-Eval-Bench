"""Evidence-first, bounded tools for retrospective visual state revision."""
from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Callable, Optional
from copy import deepcopy
import hashlib
import json
import math
from tempfile import TemporaryDirectory
from pathlib import Path
from time import perf_counter

from stream_eval.core.models import VideoPacket

UNKNOWN = "unknown"


@dataclass(frozen=True)
class Event:
    event_id: str
    start: float
    end: float
    field: str
    reference: VideoPacket  # observed anchor, never a future reveal

    def __post_init__(self):
        if not self.event_id or not self.field or not all(map(math.isfinite, (self.start, self.end))) or self.start > self.end:
            raise ValueError("invalid event")


@dataclass(frozen=True)
class Claim:
    value: str = UNKNOWN
    evidence: tuple = ()
    version: int = 0


@dataclass(frozen=True)
class Receipt:
    receipt_id: int
    packet_id: str
    event_id: str
    value: str
    version: int


# Backend receives a fresh task and ordered raw visual packets, not ledger/history.
Backend = Callable[[str, list[VideoPacket]], str]


def strict_json(raw):
    def unique(pairs):
        result = {}
        for key, val in pairs:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = val
        return result
    result = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(result, dict):
        raise ValueError("expected JSON object")
    return result


def packet_digest(packet):
    paths = ([packet.video_path] if packet.video_path else packet.frames)
    if not paths:
        raise ValueError("packet has no visual media")
    h = hashlib.sha256()
    for path in paths:
        data = Path(path).read_bytes()
        h.update(len(data).to_bytes(8, "big"))
        h.update(data)
    return h.hexdigest()


class RevisionSDK:
    """Policy boundary: only evidence-backed, single-slot transactions can write.

    A receipt is a model agreement check, not proof of visual correctness.
    Capture timestamps are trusted transport metadata, not ground-truth labels.
    """
    def __init__(self, events: list[Event], backend: Backend, max_calls=20):
        if len({e.event_id for e in events}) != len(events) or max_calls < 0:
            raise ValueError("duplicate events or invalid budget")
        self.events = {e.event_id: e for e in events}
        self.backend = backend
        self.max_calls = max_calls
        self.calls = 0
        self.packets = {}
        self.digests = {}
        self.claims = {e.event_id: Claim() for e in events}
        self.receipts = {}
        self.used = set()
        self.trace = []
        self.watermark = float("-inf")

    def _log(self, tool, **details):
        self.trace.append({"tool": tool, **details})

    def ingest(self, packet: VideoPacket):
        pid = str(packet.packet_id)
        if not all(map(math.isfinite, (packet.capture_start, packet.capture_end))) or packet.capture_start > packet.capture_end:
            raise ValueError("invalid capture interval")
        digest = packet_digest(packet)
        if pid in self.packets:
            old = self.packets[pid]
            if self.digests[pid] != digest or (old.capture_start, old.capture_end) != (packet.capture_start, packet.capture_end):
                raise ValueError("packet identity collision")
            return False
        self.packets[pid] = deepcopy(packet)
        self.digests[pid] = digest
        late = packet.capture_end < self.watermark
        self.watermark = max(self.watermark, packet.capture_end)
        self._log("ingest", packet=pid, sha256=digest, late=late)
        return True

    def _packet(self, pid):
        packet = self.packets[pid]
        if packet_digest(packet) != self.digests[pid]:
            raise ValueError("media changed after ingestion")
        return packet

    def search(self, packet_id):
        """Enumerate observed historical anchors overlapping capture time."""
        p = self._packet(packet_id)
        return sorted(e.event_id for e in self.events.values()
                      if str(e.reference.packet_id) in self.packets
                      and e.start <= p.capture_end and p.capture_start <= e.end)

    def _ask(self, tool, prompt, packets):
        if self.calls >= self.max_calls:
            raise ValueError("model-call budget exhausted")
        self.calls += 1
        start = perf_counter()
        raw = None
        try:
            raw = self.backend(prompt, packets)
            return strict_json(raw)
        finally:
            self._log(tool, prompt=prompt, packets=[str(p.packet_id) for p in packets],
                      raw=raw, seconds=perf_counter()-start)

    def inspect(self, packet_id, field):
        """Read an attribute from isolated pixels, never from prior beliefs."""
        p = self._packet(packet_id)
        raw = self._ask("inspect", f"Read visual attribute {field!r} from the supplied media. "
                        'If hidden or unclear use unknown. Return only {"value":"..."}.', [p])
        if set(raw) != {"value"} or not isinstance(raw["value"], str) or not raw["value"].strip():
            raise ValueError("invalid perception schema")
        return raw["value"].strip().lower()

    def inspect_region(self, packet_id, field, box, padding=0.0):
        """Actively zoom into a normalized xyxy region of an arrived still image.

        The crop is reproducible from the original digest, box and padding.
        No unseen frame or generated image can be retrieved through this tool.
        """
        from PIL import Image
        p = self._packet(packet_id)
        if p.video_path or len(p.frames) != 1:
            raise ValueError("region inspection requires a single still image")
        if not isinstance(box, (list, tuple)) or len(box) != 4:
            raise ValueError("box must be normalized xyxy")
        x1, y1, x2, y2 = box
        if not (0 <= x1 < x2 <= 1 and 0 <= y1 < y2 <= 1 and x2-x1 >= .05 and y2-y1 >= .05):
            raise ValueError("invalid or tiny region")
        with TemporaryDirectory() as tmp, Image.open(p.frames[0]) as image:
            w, h = image.size
            coords = (int(max(0, x1-padding)*w), int(max(0, y1-padding)*h),
                      math.ceil(min(1, x2+padding)*w), math.ceil(min(1, y2+padding)*h))
            path = Path(tmp) / "region.png"
            image.crop(coords).convert("RGB").save(path)
            crop_id = packet_id + ":crop"
            crop = VideoPacket(crop_id, p.capture_start, p.capture_end, frames=[path])
            self._log("region", packet=packet_id, box=list(box), padding=padding,
                      pixel_box=coords, sha256=packet_digest(crop))
            raw = self._ask("inspect_region", f"Read visual attribute {field!r} in this crop. "
                            'If hidden or unclear use unknown. Return only {"value":"..."}.', [crop])
        if set(raw) != {"value"} or not isinstance(raw["value"], str) or not raw["value"].strip():
            raise ValueError("invalid perception schema")
        return raw["value"].strip().lower()

    def bind(self, packet_id, candidates, reverse=False):
        """Match incoming media to a visible anchor; allow explicit abstention."""
        order = list(reversed(candidates)) if reverse else list(candidates)
        p = self._packet(packet_id)
        anchors = [self._packet(str(self.events[e].reference.packet_id)) for e in order]
        raw = self._ask("bind", f"First media is incoming evidence; subsequent anchors in order: {json.dumps(order)}. "
                        'Which anchor shows the SAME historical event, not merely a similar object? '
                        'Return only {"event_id":"..."}; use unknown if indistinguishable.', [p, *anchors])
        if set(raw) != {"event_id"} or raw["event_id"] not in [*order, UNKNOWN]:
            raise ValueError("invalid binding schema")
        return raw["event_id"]

    def verify(self, packet_id, event_id, field=None, box=None):
        """Issue a receipt only after two order-balanced matches and two blind reads."""
        candidates = self.search(packet_id)
        if event_id not in candidates:
            raise ValueError("event is not an observed temporal candidate")
        event = self.events[event_id]
        if field is not None and field != event.field:
            raise ValueError("field mismatch")
        if self.bind(packet_id, candidates) != event_id or self.bind(packet_id, candidates, True) != event_id:
            raise ValueError("binding disagreement or abstention")
        if box is None:
            first = self.inspect(packet_id, event.field)
            second = self.inspect(packet_id, event.field)
        else:
            # Require two spatial contexts with the same underlying source.
            first = self.inspect_region(packet_id, event.field, box)
            second = self.inspect_region(packet_id, event.field, box, padding=.10)
        if first == UNKNOWN or first != second:
            raise ValueError("visual reading uncertain or inconsistent")
        rid = len(self.receipts)
        receipt = Receipt(rid, packet_id, event_id, first, self.claims[event_id].version)
        self.receipts[rid] = receipt
        self._log("verify", **asdict(receipt))
        return receipt

    def commit(self, receipt_id, expected_version):
        """Compare-and-swap; consume one receipt and touch exactly one slot."""
        if receipt_id not in self.receipts or receipt_id in self.used:
            raise ValueError("invalid or consumed receipt")
        r = self.receipts[receipt_id]
        self._packet(r.packet_id)
        old = self.claims[r.event_id]
        if old.version != expected_version or old.version != r.version:
            raise ValueError("stale revision")
        # A previously consumed visual packet is not independent new evidence.
        if self.digests[r.packet_id] in old.evidence:
            raise ValueError("duplicate evidence")
        claim = Claim(r.value, (*old.evidence, self.digests[r.packet_id]), old.version + 1)
        self.claims[r.event_id] = claim
        self.used.add(receipt_id)
        self._log("commit", event=r.event_id, before=asdict(old), after=asdict(claim))
        return claim

    def state(self):
        return {key: claim.value for key, claim in self.claims.items()}

    def revise(self, packet_id):
        """Default automatic policy; applications may compose tools themselves."""
        candidates = self.search(packet_id)
        if not candidates:
            self._log("abstain", packet=packet_id, reason="no observed anchor")
            return False
        try:
            event_id = self.bind(packet_id, candidates)
            if event_id == UNKNOWN:
                raise ValueError("binding abstained")
            receipt = self.verify(packet_id, event_id)
            self.commit(receipt.receipt_id, self.claims[event_id].version)
            return True
        except (ValueError, TypeError, KeyError) as error:
            self._log("abstain", packet=packet_id, reason=str(error))
            return False

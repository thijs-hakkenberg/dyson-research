"""Test B of Paper 02 as one calculation: does a cluster's cycle fit, with and without a retry round?

The cycle is the paper's superframe table: the members' report slots, one command and one heartbeat broadcast, two
turnarounds, a resync marker and one ACK mini-slot per member. Every slot structure gets the same cycle.
Screening model. Frame format and code rate: CCSDS 211.0-B and 131.0-B as cited by the paper (not opened again here).
Guard time, acquisition time and channel losses: assumed.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, replace

from scipy.stats import binom

import gilbert_elliott as ge

FRAME_BITS = 104
ACK_BITS = 16  # 0.53 ms at 30 kbps in the paper's superframe table
RESYNC_BITS = 32
TURNAROUNDS_MS = 4.0


@dataclass(frozen=True)
class Slots:
    """One way to fill a cycle with reports. Times in ms, rate in kbps (bits per ms)."""

    name: str = "cold start"
    guard: float = 4.7
    acq: float = 5.0
    packets: int = 1          # reports in one slot, all from the same member
    gap: float = 0.5          # between packets of one slot
    cold_every: int = 1       # one slot in this many pays the acquisition time; 0 = none does
    bitmap_ack: bool = False  # one 13-byte broadcast instead of an ACK mini-slot per member
    cluster: int = 100
    payload: int = 256
    cycle: float = 10_000.0
    code_rate: float = 7 / 8

    def bits(self, payload_bytes: float) -> int:
        return math.ceil((payload_bytes * 8 + FRAME_BITS) / self.code_rate)

    @property
    def count(self) -> int:
        return math.ceil((self.cluster - 1) / self.packets)

    def slot(self, rate: float, cold: bool = True) -> float:
        return (self.packets * self.bits(self.payload) / rate + (self.packets - 1) * self.gap + self.guard
                + (self.acq if cold else 0))

    def reports(self, rate: float) -> float:
        cold = math.ceil(self.count / self.cold_every) if self.cold_every else 0
        return cold * self.slot(rate) + (self.count - cold) * self.slot(rate, cold=False)

    def gamma(self, rate: float) -> float:
        return self.count * self.packets * self.payload * 8 / rate / self.reports(rate)

    def rest(self, rate: float) -> float:
        """Everything in the cycle that is not a report slot."""
        ack = self.bits(13) / rate + self.guard + self.acq if self.bitmap_ack else (self.cluster - 1) * ACK_BITS / rate
        return (self.bits(512) + self.bits(64) + RESYNC_BITS) / rate + TURNAROUNDS_MS + ack

    def margin(self, rate: float) -> float:
        return self.cycle - self.reports(rate) - self.rest(rate)

    def slot_loss(self, **channel: float) -> float:
        """Chance that a slot has to be sent again: at least one of its packets was lost."""
        c = {**CHANNEL, **channel}
        b = ge.bad_share(c["p_GB"], c["p_BG"])
        return b * (1 - (1 - c["p_B"]) ** self.packets) + (1 - b) * (1 - (1 - c["p_G"]) ** self.packets)

    def retry_slots(self, miss: float = 0.01, **channel: float) -> int:
        """Slots that one retry round needs in all but a share `miss` of the cycles."""
        return int(binom.ppf(1 - miss, self.count, self.slot_loss(**channel)))

    def miss_rate(self, rate: float, **channel: float) -> float:
        """Share of cycles in which one retry round does not fit."""
        if self.margin(rate) < 0:
            return 1.0
        spare = int(self.margin(rate) // self.slot(rate, cold=self.cold_every > 0))
        return float(binom.sf(spare, self.count, self.slot_loss(**channel)))

    def min_rate(self, retry: bool, miss: float = 0.01, **channel: float) -> float:
        """Lowest rate that fits, kbps. All data times go as 1/rate, so the cycle always fits at some rate or at none."""
        extra = self.retry_slots(miss, **channel) if retry else 0

        def spare(rate: float) -> float:
            return self.margin(rate) - extra * self.slot(rate, cold=self.cold_every > 0)

        lo, hi = 1.0, 10_000.0
        if spare(hi) < 0:
            return math.inf
        while hi - lo > 1e-6:
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if spare(mid) >= 0 else (mid, hi)
        return hi

    def max_fixed_time(self, rate: float, retry: bool, miss: float = 0.01) -> float:
        """Largest guard plus acquisition time per slot that still fits. Only for one-packet cold slots."""
        slots = self.count + (self.retry_slots(miss) if retry else 0)
        return (self.cycle - self.rest(rate)) / slots - self.bits(self.payload) / rate


CHANNEL = dict(p_G=0.01, p_B=0.90, p_GB=0.05, p_BG=0.50)  # assumed; the paper's defaults

COLD = Slots()
BURST = Slots(name="3 reports per slot", packets=3)
TRACKING = Slots(name="tracking", cold_every=0)
BITMAP = Slots(name="bitmap ACK", bitmap_ack=True)
GROUPED = Slots(name="acquisition in one slot of three", cold_every=3)
STRUCTURES = [COLD, BURST, TRACKING, BITMAP]


def heuristic_rate(rate: float, s: Slots = COLD) -> float:
    """The paper's Eq. (coord_phy) up to version DR, C_info / (gamma * alpha_RX), evaluated at `rate`.

    It returns `rate` for every input, because gamma * alpha_RX * rate equals C_info by definition. So the "29.9 kbps
    minimum" of versions up to DR is the 30 kbps that went in.
    """
    info = (s.cluster - 1) * s.payload * 8 / s.cycle
    return info / (s.gamma(rate) * s.reports(rate) / s.cycle)


def with_(s: Slots, **changes: object) -> Slots:
    return replace(s, **changes)

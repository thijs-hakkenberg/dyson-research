"""Gilbert-Elliott channel for the TDMA models of Paper 02, and exact results to check them with.

A channel is a property of the link, so it advances with time and not with what happens to a packet. Until
2026-12-24 the two slot simulators stepped a member's channel an extra time only after that member had lost a
packet. Bad channels then got more chances to become good than good ones got to become bad, which lowered the share
of bad channels in all later cycles (6.4% where the transition rates give 9.1% at one retry).
"""
from __future__ import annotations

import numpy as np


def bad_share(p_GB: float, p_BG: float) -> float:
    """Long-run share of time in the Bad state."""
    return p_GB / (p_GB + p_BG) if p_GB + p_BG > 0 else 0.5


def mean_loss(p_GB: float, p_BG: float, p_G: float, p_B: float) -> float:
    """Long-run share of first transmissions that is lost, in the Good and the Bad state together."""
    b = bad_share(p_GB, p_BG)
    return b * p_B + (1 - b) * p_G


def step(good: np.ndarray, rng: np.random.Generator, p_GB: float, p_BG: float, p_step: float = 1.0) -> np.ndarray:
    """Advance every channel in `good` (True = Good) by one step, or with chance p_step each."""
    u = rng.random(good.shape)
    changed = np.where(good, u < p_GB, u < p_BG)
    if p_step < 1:
        changed &= rng.random(good.shape) < p_step
    return good ^ changed


def run_cycle(good: np.ndarray, rng: np.random.Generator, *, p_G: float, p_B: float, p_GB: float, p_BG: float,
              retries: int, p_step_per_retry: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """One cycle for all members: one step, one transmission, then `retries` rounds for the members still lost.

    Before each retry round every member's channel steps with chance p_step_per_retry, whether it lost a packet or not.
    Returns the channel states at the end, who was delivered, and the number of transmissions of each member.
    """
    good = step(good, rng, p_GB, p_BG)
    delivered = rng.random(good.shape) >= np.where(good, p_G, p_B)
    sent = np.ones(good.shape, dtype=int)
    for _ in range(retries):
        if p_step_per_retry > 0:
            good = step(good, rng, p_GB, p_BG, p_step_per_retry)
        sent += ~delivered
        delivered |= rng.random(good.shape) >= np.where(good, p_G, p_B)
    return good, delivered, sent


def _matrices(p_G: float, p_B: float, p_GB: float, p_BG: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    b = bad_share(p_GB, p_BG)
    return (np.array([1 - b, b]), np.array([[1 - p_GB, p_GB], [p_BG, 1 - p_BG]]), np.diag([p_G, p_B]))


def delivery(retries: int, step_per_retry: bool, *, p_G: float = 0.01, p_B: float = 0.90, p_GB: float = 0.05,
             p_BG: float = 0.50) -> float:
    """Exact share of reports delivered within the cycle."""
    start, move, loss = _matrices(p_G, p_B, p_GB, p_BG)
    v = start @ loss
    for _ in range(retries):
        v = v @ (move if step_per_retry else np.eye(2)) @ loss
    return 1 - float(v.sum())


def recovery_cdf(retries: int, cycles: int = 60, *, p_G: float = 0.01, p_B: float = 0.90, p_GB: float = 0.05,
                 p_BG: float = 0.50) -> np.ndarray:
    """Chance that a report arrives within k = 1, 2, ... cycles after a cycle in which it did not.

    Exact for a channel that keeps its state during a cycle: the state is conditioned on every loss so far. The formula
    in the supplement up to version DR used the unconditional state, which again favours recovery.
    """
    start, move, loss = _matrices(p_G, p_B, p_GB, p_BG)
    fail = np.linalg.matrix_power(loss, retries + 1)
    v = start @ fail
    v = v / v.sum()
    out = []
    for _ in range(cycles):
        v = v @ move @ fail
        out.append(1 - v.sum())
    return np.array(out)


def recovery_mean_p95(retries: int, **channel: float) -> tuple[float, int]:
    cdf = recovery_cdf(retries, 400, **channel)
    return float(1 + np.sum(1 - cdf)), int(np.argmax(cdf >= 0.95) + 1)

# SPDX-License-Identifier: AGPL-3.0-only
"""How duplicate accounts change a Polis result.

Runs Polis's own grouping code (delphi/polismath, compdemocracy/polis commit
d3d38cec8bf81ec2c67fc870ed2abacc59ad0ff2) on made-up votes.

A community has two honest camps (60% / 40%) and 20 statements. Both camps
mostly support statements 0-4, the "common ground". They disagree on the rest.
One extra person then votes through k accounts, always against the common
ground. Every account counts as admitted, so the bridge's planned audit, which
checks only that each voter was admitted, would pass in every run.

Usage: PYTHONPATH=<polis>/delphi python polis-duplicate-accounts-test.py [runs]
"""
import logging
import statistics as st
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

logging.disable(logging.CRITICAL)

T, COMMON, TOPICS_A = 20, range(5), range(5, 12)


def votes(seed, people, k, strength):
    """One vote per account per statement; strength = how firmly camps hold views."""
    r = np.random.default_rng(seed)
    hi, lo = strength, 1 - strength
    a = [hi if t in COMMON or t in TOPICS_A else lo for t in range(T)]
    b = [hi if t in COMMON or t not in TOPICS_A else lo for t in range(T)]
    script = [0.0 if t in COMMON else float(r.random() < .5) for t in range(T)]
    # Off the target statements the duplicates vary a little, as camouflage.
    dup = [0.0 if t in COMMON else abs(script[t] - .1) for t in range(T)]
    n_a = round(people * .6)
    rows = [a] * n_a + [b] * (people - n_a) + [dup] * k
    return [dict(pid=p, tid=t, vote=1.0 if r.random() < row[t] else -1.0)
            for p, row in enumerate(rows) for t in range(T)]


def one(args):
    from polismath.conversation.conversation import Conversation
    seed, people, k, strength = args
    v = votes(seed, people, k, strength)
    c = Conversation("t").update_votes(dict(votes=v, lastVoteTimestamp=1))
    score = c._compute_group_aware_consensus()
    dup = set(range(people, people + k))
    groups = [set(g["members"]) for g in c._unfolded_group_clusters()]
    own = any(len(g & dup) > len(g) / 2 for g in groups)
    top = sorted(score, key=score.get, reverse=True)[:5]
    plain = float(np.mean([x["vote"] > 0 for x in v if x["tid"] in COMMON]))
    return own, st.mean(score[t] for t in COMMON), len(set(top) & set(COMMON)), plain


def main():
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    ks = (0, 1, 2, 3, 4, 5, 6, 8, 10, 15, 20)
    cases = [(100, .85), (30, .85), (50, .85), (200, .85), (100, .75)]
    with ProcessPoolExecutor(max_workers=6) as pool:
        for people, strength in cases:
            print(f"\n{people} people, camps hold views at {strength:.0%}; {runs} runs each")
            print("accounts | duplicates form own group | consensus score of common ground | common ground in top 5 | plain support")
            for k in ks:
                R = list(pool.map(one, [(s, people, k, strength) for s in range(runs)]))
                print(f"{k:3d} | {sum(x[0] for x in R):2d}/{runs} | {st.mean(x[1] for x in R):.3f} | "
                      f"{st.mean(x[2] for x in R):.1f} | {st.mean(x[3] for x in R):.1%}", flush=True)


if __name__ == "__main__":
    main()

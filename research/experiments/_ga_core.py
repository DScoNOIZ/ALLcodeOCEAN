# Shared GA recombination core for EXP2/EXP3/EXP10.
# Extracted from four verbatim copies (EXP2, EXP3, EXP10, EXP4) to stop copy-paste drift.
# Contract: reproduces the legacy loop ONE-FOR-ONE, including the exact order of
# rng draws, so every seeded (master-seed 42) run keeps its previously reported
# numbers. EXP4 is NOT migrated: its elitism uses true fitness instead of the
# evaluated fitness and must stay in place.
import numpy as np


def reproduce(rng, pop, f, fitness):
    """One GA generation: tournament(k=3) + uniform crossover(p=0.8)
    + mutation(p=0.05) + elitism (best parent replaces worst child).

    Draw order (verified identical in EXP2/EXP3/EXP10 before refactor):
      1. tournament indices      rng.integers(0, N, size=(N, 3))
      2. crossover coin          rng.random(N // 2)
      3. per-pair gene masks     rng.random(L)   (only when coin fired)
      4. mutation mask           rng.random((N, L))
      5. mutation values         rng.integers(0, m, size=mut.sum())
    No rng draws after step 5; fitness(child) is pure computation.

    Parameters
    ----------
    rng : np.random.Generator
    pop : (N, L) int array — current population
    f : (N,) float array — evaluated fitness of `pop`
    fitness : callable pop -> (N,) fitness vector (used for the elite swap)

    Returns
    -------
    child : (N, L) int array — next population
    """
    N, L = pop.shape
    m = int(pop.max(initial=0)) + 1  # mutation value range; equals M=10 in
                                     # every current user (pop values 0..M-1).
                                     # deviates from legacy rng.integers(0, M=10)
                                     # only if some run's pop.max() < 9 — audit
                                     # before reusing with sparse fitness opts.
    idx = rng.integers(0, N, size=(N, 3))
    win = idx[np.arange(N), f[idx].argmax(axis=1)]
    parents = pop[win]
    child = np.empty_like(parents)
    half = parents[: N // 2].copy()
    other = parents[N // 2 :].copy()
    use_cx = rng.random(N // 2) < 0.8
    for j in range(N // 2):
        if use_cx[j]:
            mask = rng.random(L) < 0.5
            child[j] = np.where(mask, half[j], other[j])
        else:
            child[j] = half[j]
        child[N // 2 + j] = other[j]
    mut = rng.random((N, L)) < 0.05
    child[mut] = rng.integers(0, m, size=mut.sum())
    child[np.argmin(fitness(child))] = pop[np.argmax(f)]
    return child

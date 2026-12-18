# URT — Information Persistence in Deterministic Chaos

**Project originator: Cornelius Lytollis**

Independent research into memory retention, noncommutative recursion and deterministic chaos. This project does not assume Newton's Cathedral or a physical lattice.

## Core recurrence

For unit quaternions, study q[n+1] = q[n]^2 q[n-1]^l q[n]^-1 q[n-1]^-l, with positive odd integer l.

For l=1 the reduced simplex map is A' = A(1-4d)^2, d' = 4d(1-A-d), where A is squared real amplitude and d is a noncommutativity coordinate. On A=0 the map is the logistic map at parameter 4.

## Research hypotheses

- Coboundary cancellation protects transverse memory despite chaotic phase evolution.
- Small-amplitude persistence scales as J^-2, with J = a/(3-4d).
- Odd powers change the proposed persistence rate by H_l = (3l²+1)/4.
- A coupled Cauchy limit and indefinite aging remain conjectures, not established theorems.

## Reproduce

Run `python3 chaotic_memory.py` for a seeded first-passage experiment using only the Python standard library. It reports censored counts and normalized median estimates. This initial implementation is not yet independently benchmarked.

## Roadmap

1. Verify algebraic trapping and periodic-orbit results.
2. Publish reproducible ensemble data and uncertainty estimates.
3. Build and benchmark a memory cell against conventional recurrent systems.
4. Test noise tolerance, readout accuracy and reservoir-computing applications.
5. Audit mathematical novelty and develop a rigorous continuum limit.

No physical or commercial performance claims are established.

## Historical files

Existing Chaos Lab files are preserved. See [legacy migration record](LEGACY-MIGRATION.md).

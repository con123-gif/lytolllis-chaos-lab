"""Independent URT chaotic-memory research. Cornelius Lytollis."""
import math
import random
import statistics

def step(a, d, l=1):
    A = a*a
    # U_(l-1)(a), evaluated by recurrence
    u, v = 1.0, 2*a
    for _ in range(l-1):
        u, v = v, 2*a*v-u
    return a*(1-4*d), 4*d*(1-A-d)*u*u

def first_exit(j, l, rng, cap):
    d0 = (1-math.cos(2*math.pi*rng.random()))/2
    a = j*(3-4*d0)
    for _ in range(12):
        a = j*(3-4*(1-a*a)*d0)
    d = (1-a*a)*d0
    for n in range(1,cap+1):
        a,d = step(a,d,l)
        den = 3-4*d
        if den == 0 or a/den < j/2 or a/den > 2*j:
            return n
    return None

if __name__ == "__main__":
    rng = random.Random(2026)
    for l in (1,3,5):
        j = .003
        gamma = 2*(3*l*l+1)/math.sqrt(3)
        cap = math.ceil(10/(gamma*j*j))
        times = [first_exit(j,l,rng,cap) for _ in range(100)]
        exits = sorted(t for t in times if t is not None)
        median = exits[49] if len(exits)>=50 else None
        print(l, "exits", len(exits), "median", median,
              "scaled", None if median is None else gamma*j*j*median)

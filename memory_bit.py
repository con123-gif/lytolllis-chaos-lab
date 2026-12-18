import random, math
def run():
    rng=random.Random(351)
    for j in (.01,.003):
        for noise in (0.,1e-7,1e-5):
            correct=0; total=400
            for i in range(total):
                bit=1 if i%2 else -1
                d=(1-math.cos(2*math.pi*rng.random()))/2
                a=bit*j*(3-4*d)
                for k in range(12): a=bit*j*(3-4*(1-a*a)*d)
                d=(1-a*a)*d
                for k in range(1000):
                    a,d=a*(1-4*d),4*d*(1-a*a-d)
                    a=max(-math.sqrt(max(0,1-d)),min(math.sqrt(max(0,1-d)),a+noise*rng.gauss(0,1)))
                correct += (a*(3-4*d)*bit>0)
            print(j,noise,correct,total)
if __name__=="__main__": run()

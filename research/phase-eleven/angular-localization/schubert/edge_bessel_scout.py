import itertools
import json
import numpy as np
from numpy.polynomial.legendre import leggauss

# Exploration only. The two-dimensional convex hull detects a robust target
# for a subsequent rational adjacent-rank comparison.
largest = 64
grid = np.linspace(0,largest,largest*2048+1)
nodes = np.pi*np.arange(1,73)/73
probabilities = 2*np.sin(nodes)**2/73
samples = np.cos(nodes)
freqs = grid[:,None]*samples
values = np.cos(freqs) @ probabilities
derivatives = -np.sin(freqs) @ (samples*probabilities)
del freqs


def at(x):
    return np.interp(x,grid,values)


def diff(x):
    return np.interp(x,grid,derivatives)


t = np.linspace(2.25,largest,1241)
f = at(t)
d = diff(t)
weights, w = leggauss(18)
nodes = (weights+1)/2
w /= 2
heights = (0.005,0.015,0.025,0.05,0.1,0.2,0.25,0.3,0.4,0.5,
           0.6,0.7,0.75,0.8,0.9,0.95,0.975,0.99,1.)
best = (-np.inf,None)
best_pair = (np.inf,None)


def single(h):
    s = t[:,None]*nodes*h
    first = at(s)
    x = t[:,None]-s
    return [f - (first*at(x)) @ w, d - (first*diff(x)) @ w]


singletons = {h: single(h) for h in heights}
trials = total_interior = 0
for h,k in itertools.combinations_with_replacement(heights,2):
    i = nodes[:,None]*h
    j = i+nodes[None,:]*(k-i)
    area = h*(k-h/2)
    weight = (h*(k-i)*w[:,None]*w[None,:]/area).reshape(-1)
    a = t[:,None]*np.broadcast_to(i,j.shape).reshape(-1)
    b = t[:,None]*j.reshape(-1)
    ca = at(a)
    cb = at(b)
    rab = ca*at(b-a)-cb
    f_pair = f - (ca*at(t[:,None]-a)) @ weight + (rab*at(t[:,None]-b)) @ weight
    d_pair = d - (ca*diff(t[:,None]-a)) @ weight + (rab*diff(t[:,None]-b)) @ weight
    vectors = ((f,d),singletons[h],singletons[k],(f_pair,d_pair))
    angles = np.sort(np.array([np.arctan2(y,x) for x,y in vectors]),axis=0)
    gaps = np.concatenate((np.diff(angles,axis=0), (2*np.pi+angles[0]-angles[-1])[None,:]),axis=0)
    margin = np.pi-np.max(gaps,axis=0)
    index = int(np.argmax(margin))
    trials += len(t)
    total_interior += int(np.sum(margin>1e-5))
    if margin[index]>best[0]:
        best = float(margin[index]), {"heights":[h,k],"T":float(t[index]),
                    "vectors":[[float(x[index]),float(y[index])] for x,y in vectors]}
    normalized = np.hypot(f_pair,d_pair)*(1+t)**1.5/(h*k)
    i = int(np.argmin(normalized))
    if normalized[i]<best_pair[0]:
        best_pair = float(normalized[i]), {"heights":[h,k],"T":float(t[i])}
print(json.dumps({"trials":trials,"robust_interior_samples":total_interior,
                  "best_convex_hull_margin":best, "least_normalized_pair_length":best_pair}))

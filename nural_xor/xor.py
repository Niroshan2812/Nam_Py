import numpy as np

X = np.array([[0,0], [0,1],[1,0],[1,1]])
Y=np.array([[0],[1],[1],[0]])

rng = np.random.default_rng(48)
w1 = rng.normal(size=(2,2)); b1=np.zeros(2)
w2 =rng.normal(size=(2,1)); b2 =np.zeros(1)

def sigmoid(x):return 1/(1+np.exp(-x))

for _ in range(1000):
    h= sigmoid(X @ w1 + b1)
    p =sigmoid(h @ w2 + b2)

    d = p - Y
    g = (d @ w2.T)*h*(1-h)
    w2 -= h.T @ d; b2 -= d.sum(0)
    w1 -= X.T @ g; b1 -= g.sum(0)
print(p.round(2).ravel())
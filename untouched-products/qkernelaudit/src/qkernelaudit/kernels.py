"""Classical RBF vs quantum-inspired fidelity kernel (amplitude encoding, classical sim)."""
from __future__ import annotations
import numpy as np
from sklearn.preprocessing import StandardScaler

def _amp_encode(X):
    # L2-normalise rows to unit vectors (amplitude encoding analogue)
    X=np.asarray(X,float)
    n=np.linalg.norm(X, axis=1, keepdims=True)+1e-12
    return X/n

def rbf_kernel(X, Y=None, gamma=None):
    X=np.asarray(X,float); Y=X if Y is None else np.asarray(Y,float)
    if gamma is None:
        gamma=1.0/X.shape[1]
    X2=(X*X).sum(1)[:,None]; Y2=(Y*Y).sum(1)[None,:]
    d2=np.clip(X2+Y2-2*X@Y.T, 0, None)
    return np.exp(-gamma*d2)

def fidelity_kernel(X, Y=None):
    """|⟨ψ(x)|ψ(y)⟩|^2 for amplitude-encoded features (classical simulation)."""
    A=_amp_encode(X); B=_amp_encode(X if Y is None else Y)
    return (A@B.T)**2

def center_kernel(K):
    n=K.shape[0]; H=np.eye(n)-np.ones((n,n))/n
    return H@K@H

def kernel_alignment(K1, K2):
    K1c,K2c=center_kernel(K1),center_kernel(K2)
    num=np.sum(K1c*K2c); den=np.sqrt(np.sum(K1c*K1c)*np.sum(K2c*K2c))+1e-12
    return float(num/den)

def kernel_ridge_proba(K_train, y, K_test, lam=1e-2):
    """K_train: (n,n); K_test: (n,n_test) or (n_test,n). Returns length n_test."""
    y = np.asarray(y, float)
    n = K_train.shape[0]
    alpha = np.linalg.solve(K_train + lam * np.eye(n), y)
    Kt = np.asarray(K_test, float)
    if Kt.shape == (n, n):
        f = Kt @ alpha
    elif Kt.shape[0] == n:
        f = Kt.T @ alpha
    elif Kt.shape[1] == n:
        f = Kt @ alpha
    else:
        raise ValueError(f"K_test shape {Kt.shape} incompatible with n={n}")
    ftr = K_train @ alpha
    lo, hi = np.percentile(ftr, [5, 95])
    p = np.clip((f - lo) / (hi - lo + 1e-12), 0, 1)
    return p

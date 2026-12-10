"""Reproduce the exact single-phase quark decoder and propagation diagnostic."""

import json

import numpy as np


CENTRE = np.array([0.22431,0.00375,0.0389])
WIDTH = np.array([0.00085,np.hypot(0.06,0.19)*1e-3,0.0007])


def decode(inputs):
    k,u,v = inputs.T
    sw = np.hypot(u,v)
    cw = np.sqrt(1-sw**2)
    su,cu = u/sw,v/sw
    sd2 = (k**2-su**2*cw**2)/(cu**2-su**2*cw**2)
    if np.any((sd2<0) | (sd2>1)):
        raise ValueError("the direct inputs cannot be reconstructed")
    sd,cd = np.sqrt(sd2),np.sqrt(1-sd2)
    matrix = np.stack((
        1j*cu*cd+su*cw*sd, 1j*cu*sd-su*cw*cd, -su*sw,
        1j*su*cd-cu*cw*sd, 1j*su*sd+cu*cw*cd, cu*sw,
        sw*sd, -sw*cd, cw,
    ),axis=-1).reshape(-1,3,3)
    quartet = matrix[:,0,0]*matrix[:,1,1]*matrix[:,0,1].conj()*matrix[:,1,0].conj()
    matrix = np.where((quartet.imag<0)[:,None,None],matrix.conj(),matrix)
    ud,_,ub = matrix[:,0].T
    cd,_,cb = matrix[:,1].T
    td,ts,tb = matrix[:,2].T
    gamma = np.angle(-ud*ub.conj()/(cd*cb.conj()),deg=True)
    beta = np.angle(-cd*cb.conj()/(td*tb.conj()),deg=True)
    alpha = np.angle(-td*tb.conj()/(ud*ub.conj()),deg=True)
    checks = [
        np.max(abs(abs(matrix[:,0,1])-k)),
        np.max(abs(abs(ub)-u)),
        np.max(abs(abs(cb)-v)),
        np.max(abs(matrix @ matrix.conj().swapaxes(-1,-2)-np.eye(3))),
        np.max(abs(alpha+beta+gamma-180)),
    ]
    assert max(checks) < 1e-10
    return np.column_stack((abs(td/ts), gamma, alpha)), float(max(checks))


def summarize(centre,width,noise):
    values, error = decode(centre + width*noise)
    nominal,_ = decode(centre[None,:])
    outputs = values[:,:2]
    cov = np.cov(outputs,rowvar=False)
    rho = np.corrcoef(outputs,rowvar=False)[0,1]
    return {"central": nominal[0].tolist(), "precision_check": error,
            "quantiles": np.quantile(values,[0.025,0.975],axis=0).tolist(),
            "covariance_R_gamma": cov.tolist(), "corr_R_gamma": float(rho),
            "gamma_conditional_width": float(np.sqrt(cov[1,1]*(1-rho*rho)))}


if __name__ == "__main__":
    noise = np.random.default_rng(18801).normal(size=(100000,3))
    alternative = CENTRE.copy()
    alternative[1] = 0.00406
    other_width = WIDTH.copy()
    other_width[1] = np.linalg.norm([0.11,0.13,0.18])*1e-3
    print(json.dumps({"exclusive": summarize(CENTRE,WIDTH,noise),
                      "inclusive_u_only": summarize(alternative,other_width,noise)},indent=2))

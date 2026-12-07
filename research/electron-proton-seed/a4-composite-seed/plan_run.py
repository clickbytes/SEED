"""Reproduce the quark-sector SEED study (NumPy only)."""
from itertools import product
import numpy as np

from texture_uncertainty import CENTRAL_MASSES, MASS_ERRORS, CENTRAL_ANGLES, ANGLE_ERRORS

GUT_FIT = np.array([.0214, .00107, .00325, 6.44e-6, .225994, .0465, .00446, np.deg2rad(65.7)])
GUT_DATA = np.array([.0213, .00107, .00326, 6.44e-6, .226235, .0465, .00433, np.deg2rad(65.7)])
GUT_ERROR = np.array([.00054, .00027, .00010, .227e-6, .00085, .00136, .00023, np.deg2rad(3)])
BENCHMARK = np.array([2.2758, .146, .0747, .0206, .00232])
G_D = 1.128 * np.exp(1j*np.deg2rad(303.8))


def left_svd(matrix):
    left, values, _ = np.linalg.svd(matrix)
    return left[..., ::-1], values[..., ::-1]


def angles(v):
    modulus = np.abs(v)
    s13 = modulus[..., 0, 2]
    c13sq = 1-s13**2
    c13 = np.sqrt(c13sq)
    s12 = modulus[..., 0, 1]/c13
    s23 = modulus[..., 1, 2]/c13
    c12 = np.sqrt(np.maximum(0, 1-s12**2))
    c23 = np.sqrt(np.maximum(0, 1-s23**2))
    j = (v[..., 0, 0]*v[..., 1, 1]*v[..., 0, 1].conj()*v[..., 1, 0].conj()).imag
    sin_term = j/c13sq
    cos_term = (modulus[..., 1, 0]**2-(s12*c23)**2-(c12*s23*s13)**2)/2
    delta = np.where(c12*c23*s12*s23*s13 > 1e-14, np.arctan2(sin_term, cos_term), np.nan)
    return np.stack((s12, s23, delta, s13), axis=-1)


def texture(signed, d):
    c = 1-d
    a = np.sqrt(-np.prod(signed, axis=-1)/c)
    b = np.sqrt(np.maximum(0, -np.prod(c[..., None]-signed, axis=-1)/c))
    z = np.zeros_like(c)
    return np.stack((z,a,z,a,np.sum(signed,axis=-1)-c,b,z,b,c), axis=-1).reshape(c.shape+(3,3))


def texture_angles(x, signed):
    d = x[..., 0]
    up, _ = left_svd(texture(signed[..., 0, :], d))
    down, _ = left_svd(texture(signed[..., 1, :], d if x.shape[-1] == 3 else x[..., 1]))
    phases = np.exp(1j*np.concatenate((x[..., -2:], np.zeros(x.shape[:-1]+(1,))), axis=-1))
    return angles(np.swapaxes(up.conj(), -1, -2) @ (phases[..., :, None]*down))


def optimize(residual, initial, low, high, iterations=110):
    """Bounded, batched damped Gauss–Newton with reproducible start points."""
    x = np.clip(initial, low, high)
    error = residual(x)
    damping = np.full(x.shape[:-1], .1)
    eye = np.eye(x.shape[-1])
    for _ in range(iterations):
        jacobian = np.stack([(residual(np.clip(x+step*1e-6,low,high)) -
                              residual(np.clip(x-step*1e-6,low,high)))/2e-6 for step in eye], axis=-1)
        transpose = np.swapaxes(jacobian, -1, -2)
        update = np.linalg.solve(transpose@jacobian+damping[...,None,None]*eye,
                                 -(transpose@error[...,None]))[...,0]
        proposal = np.clip(x+update, low, high)
        trial = residual(proposal)
        accept = np.sum(trial**2,axis=-1) < np.sum(error**2,axis=-1)
        x = np.where(accept[...,None], proposal, x)
        error = np.where(accept[...,None], trial, error)
        damping = np.clip(np.where(accept,damping/2,damping*4),1e-10,1e15)
    return x, np.sum(error**2,axis=-1)


def signed_masses(masses, signs):
    relative = masses / masses[..., -1:]
    return relative*np.array([[sign,-sign,1] for sign in signs])


def fit_texture(signed, data, starts, count):
    positive = np.max(signed[..., :2], axis=-1)
    cap = np.min(1-positive,axis=-1)
    hi = np.full(starts.shape,np.inf)
    hi[...,0] = cap-1e-10 if starts.shape[-1] == 3 else 1-positive[...,0]-1e-10
    lo = np.full(starts.shape,-np.inf)
    lo[...,0] = 1e-10
    if starts.shape[-1] == 4:
        hi[...,1] = 1-positive[...,1]-1e-10
        lo[...,1] = 1e-10

    def residual(x):
        diff = texture_angles(x,signed)[..., :count]-data[..., :count]
        diff[...,2] = (diff[...,2]+np.pi)%(2*np.pi)-np.pi
        return np.nan_to_num(diff/ANGLE_ERRORS[:count],nan=1e6)

    return optimize(residual, starts, lo, hi)


def audit(central_only=False):
    rng = np.random.default_rng(20261222)
    mass_draws = rng.normal(CENTRAL_MASSES,MASS_ERRORS,(1000,2,3))
    angle_draws = rng.normal(CENTRAL_ANGLES,ANGLE_ERRORS,(1000,4))
    for signs in product((-1,1), repeat=2):
        signed = signed_masses(CENTRAL_MASSES, signs)
        cap = 1-np.max(signed[:,:2])
        initial = np.column_stack((rng.uniform(0,cap,1024),rng.uniform(-np.pi,np.pi,(1024,2))))
        initial[:4,0] = [1e-8,1e-6,cap-1e-8,cap-1e-6]
        x, loss = fit_texture(signed,CENTRAL_ANGLES,initial,3)
        roots = {}
        for point in x[loss<1e-12]:
            point[1:] = (point[1:]+np.pi)%(2*np.pi)-np.pi
            if not any(np.linalg.norm(point-old)<1e-4 for old in roots.values()):
                roots[len(roots)] = point
        first_batch = x[:512][loss[:512]<1e-12]
        found_early = sum(any(np.linalg.norm(pt-old)<1e-4 for pt in first_batch)
                          for old in roots.values())
        print('signs', signs, 'roots first/total', found_early,len(roots), 'training minimum', loss.min())
        _, full = fit_texture(signed,CENTRAL_ANGLES,initial,4)
        print('all-angle score minimum',full.min())
        if central_only:
            print('central roots',[(p[0],texture_angles(p,signed)[3]) for p in roots.values()])
            continue
        for root in sorted(roots.values(),key=lambda pt:pt[0]):
            draw_masses = signed_masses(mass_draws,signs)
            samples, score = fit_texture(draw_masses,angle_draws,np.tile(root,(1000,1)),3)
            ok = score < 1e-12
            prediction = texture_angles(samples,draw_masses)[ok,3]
            gap = angle_draws[ok,3]-prediction
            print('root',root[0],texture_angles(root,signed)[3], 'converged',ok.sum(),
                  'prediction quantiles', np.quantile(prediction,[.025,.5,.975]) if ok.any() else [],
                  'gap quantiles', np.quantile(gap,[.025,.5,.975]) if ok.any() else [])
    signed = signed_masses(CENTRAL_MASSES,(-1,-1))
    points = np.column_stack((rng.uniform(.01,.9,(128,2)),rng.uniform(-np.pi,np.pi,(128,2))))
    x, loss = fit_texture(signed,CENTRAL_ANGLES,points,4)
    print('independent d control',loss.min(),texture_angles(x[loss.argmin()],signed))


def modular_matrices(params, g):
    t, ad, bd, au, bu = np.moveaxis(params,-1,0)
    q = np.exp(-np.pi*t/2)
    s2 = np.sqrt(2)
    s37 = np.sqrt(37)
    u = np.stack((6*q*q,-3*q/s2,12*q**3/s2,
                  -16*s2*q**3,-6*q*q,(1+60*q**4)/2,
                  16*q**3,3*q*q/s2,(1-204*q**4)/(4*s2)),axis=-1)
    d = np.stack((2*s2*q*q,q/2,10*q**3,2*s2*q*q,-q,4*q**3,
                  2*s2*q**3*(7*g/s37+3),-3*q*q,-g*(1+252*q**4)/(4*s37)+12*q**4),axis=-1)
    def normalize(array, rows):
        rl = array.reshape(t.shape+(3,3))*np.stack(rows,axis=-1)[..., :, None]
        return np.swapaxes(rl.conj(),-1,-2)
    return (normalize(u,(au*(2*t)**2,bu*(2*t)**1.5,(2*t)**2.5)),
            normalize(d,(ad*(2*t)**3,bd*(2*t)**2,(2*t)**3.5)))


def modular(params,g):
    um, dm = modular_matrices(params,g)
    up,u = left_svd(um)
    down,d = left_svd(dm)
    s12,s23,delta,s13 = np.moveaxis(angles(np.swapaxes(up.conj(),-1,-2)@down),-1,0)
    return np.stack((d[...,1]/d[...,2],d[...,0]/d[...,2],u[...,1]/u[...,2],u[...,0]/u[...,2],
                     np.arcsin(s12),np.arcsin(s23),np.arcsin(s13),delta),axis=-1)


def benchmark():
    value = modular(BENCHMARK,G_D)
    tolerance = np.maximum(2*np.array([1e-4,1e-5,1e-5,1e-8,1e-6,1e-4,1e-5,np.deg2rad(.1)]),
                           .1*GUT_ERROR)
    print('benchmark SVD',value,'table',GUT_FIT, 'difference/tolerance', (value-GUT_FIT)/tolerance)
    um, dm = modular_matrices(BENCHMARK,G_D)
    up,_ = left_svd(um)
    down,_ = left_svd(dm)
    v = up.conj().T@down
    gamma = np.angle(-v[0,0]*v[0,2].conjugate()/(v[1,0]*v[1,2].conjugate()))
    print('SVD delta (deg)', np.rad2deg(value[-1]), 'invariant gamma (deg)',np.rad2deg(gamma))
    q = np.exp(-np.pi*BENCHMARK[0]/2)
    s23u = 12*q**2
    s23d = np.sqrt(37)*s23u/abs(G_D)
    rotation23 = s23d*np.exp(1j*np.angle(G_D))-s23u
    phase13 = 7/np.sqrt(37)+3/G_D.conjugate()
    s13d_complex = -8*np.sqrt(74)*q**3*phase13
    s13u = 64*np.sqrt(2)*q**3
    s12u = -2*np.sqrt(2)*q
    t, ad, bd, au, bu = BENCHMARK
    hats = np.array([ad,bd,au,bu])*(2*t)**np.array([3,2,2,1.5])
    ad,bd,au,bu = hats
    gu,gd = (2*t)**2.5,(2*t)**3.5
    up_norm = np.hypot(bu, gu/np.sqrt(8))
    down_norm = np.hypot(ad/2,bd)
    heavy_down = abs(G_D)*gd/(4*np.sqrt(37))
    rd = bd/ad
    factor = 1-8*rd**2+36*rd**4
    s12d = 4*np.sqrt(2)*q*np.sqrt(factor/(1+32*q**2*factor+4*rd**2))
    ub = (s13d_complex-s13u)*np.exp(-1j*np.angle(rotation23))-s12u*abs(rotation23)
    approximate = np.array([q*down_norm/heavy_down,3*np.sqrt(2)*q**2*ad*bd/(down_norm*heavy_down),
                            3*np.sqrt(2)*q*au/up_norm,72*q**3*bu*gu/up_norm**2,
                            np.arcsin(s12d-s12u),np.arcsin(abs(rotation23)),
                            np.arcsin(144*np.sqrt(2)*q**3),np.angle(ub.conjugate())])
    print('published leading equations',approximate, 'difference/tolerance',(approximate-GUT_FIT)/tolerance)
    print('Eq. 98 phase (deg)',np.rad2deg(np.angle(ub.conjugate())),
          'Eq. 103 principal arcsin (deg)',
          np.rad2deg(np.arcsin(-s23d*np.sin(np.angle(G_D))/abs(rotation23))))
    return bool(np.all(abs(value-GUT_FIT)<=tolerance))


def reduce_modular():
    rng = np.random.default_rng(20261223)
    start = np.column_stack((rng.uniform(1.5,4,128),rng.uniform(np.log(1e-5),np.log(10),(128,4))))
    start = np.vstack((np.r_[BENCHMARK[0],np.log(BENCHMARK[1:])],start))
    def unpack(x):
        return np.concatenate((x[...,:1],np.exp(x[...,1:])),axis=-1)
    for g in (1j,-1j):
        def residual(x):
            return (modular(unpack(x),g)[...,:5]-GUT_DATA[:5])/GUT_ERROR[:5]
        x, loss = optimize(residual,start,[1.5]+[np.log(1e-5)]*4,[4]+[np.log(10)]*4,190)
        idx = loss.argmin()
        val = modular(unpack(x[idx]),g)
        diff = val-GUT_DATA
        diff[7] = (diff[7]+np.pi)%(2*np.pi)-np.pi
        print('g',g,'parameters',unpack(x[idx]),'training score',loss[idx])
        print('8 outputs',val,'residuals in marginal units',diff/GUT_ERROR)


if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['self-test']:
        for delta in (-2.0,-.8,.8,2.0):
            s12,s23,s13 = .2251,.04193,.0037
            c12,c23,c13 = np.sqrt(1-np.array([s12,s23,s13])**2)
            p = np.exp(1j*delta)
            v = np.array([[c12*c13,s12*c13,s13*p.conjugate()],
                          [-s12*c23-c12*s23*s13*p,c12*c23-s12*s23*s13*p,s23*c13],
                          [s12*s23-c12*c23*s13*p,-c12*s23-s12*c23*s13*p,c23*c13]])
            assert np.max(abs(v.conj().T@v-np.eye(3))) < 1e-12
            rephased = np.exp(1j*np.array([1,2,3]))[:,None]*v*np.exp(-1j*np.array([4,5,6]))
            assert np.allclose(angles(rephased),[s12,s23,delta,s13],atol=1e-12)
        assert np.isnan(angles(np.eye(3))[2])
        rot = np.eye(3)
        rot[1:,1:] = [[.8,.6],[-.6,.8]]
        assert np.allclose(angles(rot)[[0,1,3]],[0,.6,0],atol=1e-12)
        for signs in product((-1,1), repeat=2):
            signed = signed_masses(CENTRAL_MASSES,signs)
            for spectrum in signed:
                for d in (0., .3, 1-max(spectrum[:2])):
                    assert np.allclose(np.linalg.eigvalsh(texture(spectrum,np.array(d))),
                                       np.sort(spectrum),atol=1e-12)
        print('CKM convention, phases, rephasing and all signed spectra passed')
    elif sys.argv[1:] in (['texture'], ['texture-central']):
        audit(central_only=sys.argv[1]=='texture-central')
    else:
        if benchmark():
            reduce_modular()
        else:
            print('Reduction gate closed: Table 4 reproduction outside tolerance')

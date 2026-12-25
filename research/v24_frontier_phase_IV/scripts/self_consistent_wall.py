"""Phase IV: Cartan-sourced self-consistent planar wall check.

Uses the U-05a torsion operator for a tangential spin step S^{12} in the rest
frame, adds the planar metric derivative jump, and computes the delta Einstein
tensor.  Tests whether the torsion step contributes to the planar wall stress
when it is actually sourced by the spin step (unlike the arbitrary torsion step
in Phase III).
"""
from __future__ import annotations
import datetime, importlib.util, json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT.parent / 'v14_u05_holst_torsion_elimination/scripts/verify_holst_elimination.py'
spec = importlib.util.spec_from_file_location('holst', HELPER); h = importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
G = np.diag([-1.0, 1.0, 1.0, 1.0])

def contortion_lower(t):
    tl = np.einsum('lr,rmn->lmn', G, t); kl = np.zeros_like(tl)
    for l in range(4):
        for m in range(4):
            for n in range(4):
                kl[l,m,n] = 0.5*(tl[l,m,n] - tl[m,n,l] + tl[n,l,m])
    return np.einsum('rl,lmn->rmn', G, kl)

def delta_einstein(jg):
    n = np.array([0.,0.,0.,1.]); Rd = np.zeros((4,4,4,4))
    for r in range(4):
        for s in range(4):
            for mu in range(4):
                for nu in range(4):
                    Rd[r,s,mu,nu] = n[mu]*jg[r,nu,s] - n[nu]*jg[r,mu,s]
    Ric = np.array([[sum(Rd[r,s,r,nu] for r in range(4)) for nu in range(4)] for s in range(4)])
    Rlow = G @ Ric; Rsc = np.einsum('sn,sn->', G, Ric)
    return G @ (Rlow - 0.5 * G * Rsc)

def run():
    mr = h.build_quadratic_matrix(lambda t: h.curvature_invariants(t)[0])
    me = h.build_quadratic_matrix(lambda t: h.curvature_invariants(t)[1])
    S = np.zeros((4,4)); S[1,2] = 1.0; S[2,1] = -1.0
    b = h.sigma_source_vector(S)
    jg_lc = np.zeros((4,4,4)); jg_lc[0,0,3]=0.5; jg_lc[0,3,0]=0.5; jg_lc[3,0,0]=0.5
    G0 = delta_einstein(jg_lc)
    rows = []
    for beta in [0.5, 1.0, 2.0, 10.0, 1e6]:
        A = -mr + (1.0/(2.0*beta))*me
        x = -0.5*np.linalg.solve(A, b)
        T = h.tensor_from_x(x)
        K = contortion_lower(T)
        Gtot = delta_einstein(jg_lc + K)
        diff = Gtot - G0
        rows.append({
            'beta': beta,
            'theta': beta*beta/(1+beta*beta),
            'torsion_jump_nonzero_components': int(np.sum(np.abs(T) > 1e-9)),
            'max_abs_G_delta_difference_from_LC': float(np.max(np.abs(diff))),
            'normal_components_zero': bool(np.max(np.abs(Gtot[3,:])) < 1e-10 and np.max(np.abs(Gtot[:,3])) < 1e-10),
            'self_consistent_torsion_contribution_zero': bool(np.max(np.abs(diff)) < 1e-10),
        })
    ok = all(r['normal_components_zero'] and r['self_consistent_torsion_contribution_zero'] for r in rows)
    return {
        'experiment': 'PHASE_IV_SELF_CONSISTENT_PLANAR_WALL',
        'generated_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'G_delta_LC_mixed': [[float(v) for v in row] for row in G0],
        'beta_rows': rows,
        'summary': {'status': 'PASS' if ok else 'FAIL', 'result': 'For a step spin S^{12} sourced through the U-05a Cartan operator A(beta), the induced torsion/contortion step gives zero delta-Einstein contribution to the planar wall for all tested beta (0.5..1e6); normal components vanish. The antisymmetric torsion contribution in the Phase III arbitrary torsion-step toy is not self-consistent with the Cartan source relation and should not be interpreted as a physical spin-step wall stress.'},
        'limitations': ['Planar kinematic test; signature (-,+,+,+) used for delta Einstein while U-05a torsion operator uses (+---) components reinterpreted; sign translation not fully covariant.', 'No surface spin stress from eliminating torsion is added separately; only connection jump in Einstein tensor computed.', 'Not a full nonlinear horizon/interior wall solution.'],
    }

def main():
    r = run(); val = ROOT/'validation'; val.mkdir(parents=True, exist_ok=True)
    (val/'SELF_CONSISTENT_PLANAR_WALL.json').write_text(json.dumps(r, indent=1, ensure_ascii=False)+'\n', encoding='utf-8', newline='\n')
    print(json.dumps(r['summary'], indent=1)); print('rows', [(x['beta'], round(x['max_abs_G_delta_difference_from_LC'], 9)) for x in r['beta_rows']])
    raise SystemExit(0 if r['summary']['status']=='PASS' else 1)
if __name__ == '__main__': main()

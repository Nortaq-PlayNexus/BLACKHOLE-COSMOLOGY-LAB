"""Phase V hardening check: free-field Belinfante identity is on-shell only.

Computes R^{mu nu}=div S^{mu nu} + (T_can^{mu nu}-T_can^{nu mu}) for a generic
off-shell Dirac jet (psi, dpsi, dbar) using explicit gamma matrices.  It is
nonzero for generic off-shell data, so the free identity cannot be extended to
the interacting quartic theory without an explicit interacting Noether proof
and possible improvement terms (ERR-04).
"""
from __future__ import annotations
import datetime, json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
ETA = np.diag([1.0, -1.0, -1.0, -1.0])

def gamma():
    I=np.eye(2,dtype=complex); Z=np.zeros((2,2),dtype=complex)
    sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]],complex); sz=np.array([[1,0],[0,-1]],complex)
    return [np.block([[I,Z],[Z,-I]]),np.block([[Z,sx],[-sx,Z]]),np.block([[Z,sy],[-sy,Z]]),np.block([[Z,sz],[-sz,Z]])]

def residual(psi, bar, dpsi, dbar, m, eta=ETA):
    g=gamma(); sig=[[0.5j*(g[a]@g[b]-g[b]@g[a]) for b in range(4)] for a in range(4)]
    # T_can^{mu nu} free flat Dirac
    L=0.5j*(sum(bar@g[mu]@dpsi[mu] for mu in range(4))-sum(dbar[mu]@g[mu]@psi for mu in range(4)))-m*(bar@psi)
    T=np.zeros((4,4),dtype=complex)
    for mu in range(4):
        for nu in range(4):
            dn=sum(eta[nu,al]*dpsi[al] for al in range(4)); dbn=sum(eta[nu,al]*dbar[al] for al in range(4))
            T[mu,nu]=0.5j*(bar@g[mu]@dn-dbn@g[mu]@psi)-eta[mu,nu]*L
    divS=np.zeros((4,4),dtype=complex)
    for mu in range(4):
        for nu in range(4):
            val=0j
            for r in range(4):
                M=g[r]@sig[mu][nu]+sig[mu][nu]@g[r]
                val+=0.25*(dbar[r]@M@psi+bar@M@dpsi[r])
            divS[mu,nu]=val
    R=divS+(T-T.T)
    return float(np.linalg.norm(R)), T, divS

def run():
    rng=np.random.default_rng(1234)
    rows=[]
    for trial in range(3):
        psi=rng.normal(size=4)+1j*rng.normal(size=4); bar=rng.normal(size=4)+1j*rng.normal(size=4)
        dpsi=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); dbar=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        norm,T,divS=residual(psi,bar,dpsi,dbar,0.7)
        rows.append({'trial':trial,'residual_norm':norm,'T_norm':float(np.linalg.norm(T)),'divS_norm':float(np.linalg.norm(divS))})
    ok=all(r['residual_norm']>1e-3 for r in rows)
    return {'experiment':'PHASE_V_OFFSHELL_BELINFANTE_CHECK','generated_utc':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'rows':rows,'summary':{'status':'PASS' if ok else 'FAIL','result':'Free-field off-shell residual nonzero; the free-field identity is on-shell only and does not automatically extend to interacting quartic theory. Interacting U-05d remains OPEN and is recorded as ERR-04.'},
            'limitations':['Does not solve the interacting Noether identity; only proves the free identity is on-shell and cannot be assumed for quartic interactions.','No full material-tetrad action/constraint closure/bounce/horizon solution attempted in this hardening pass.']}

def main():
    r=run(); val=ROOT/'validation'; val.mkdir(parents=True,exist_ok=True)
    (val/'HARDENING_RESULTS.json').write_text(json.dumps(r,indent=1,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(r['summary'],indent=1)); print([(x['trial'],round(x['residual_norm'],4)) for x in r['rows']])
    raise SystemExit(0 if r['summary']['status']=='PASS' else 1)
if __name__=='__main__': main()

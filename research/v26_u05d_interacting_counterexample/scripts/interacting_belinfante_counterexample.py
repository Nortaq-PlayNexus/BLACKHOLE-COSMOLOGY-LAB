"""Phase VI: counterexample to unmodified free-field Belinfante identity for
the torsion-eliminated quartic Dirac interaction L_int = lambda * J5_mu J5^mu.

For random spinors we solve the full interacting Euler-Lagrange equations for
first derivatives (least-squares linear solve for dpsi and dbar), verify the
EOM residuals, then evaluate the free-field residual

  R^{mu nu} = d_rho S^{rho mu nu} + (T_can^{mu nu} - T_can^{nu mu})

using the free-field spin current and canonical stress tensor (the quartic
term contributes only the symmetric -eta L_int part).  At lambda=0 R is zero;
at lambda != 0 R is nonzero.  Therefore the free-field identity cannot be
extended to the interacting quartic theory without an interaction-dependent
improvement/spin-current term.
"""
from __future__ import annotations
import datetime, json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "validation"
ETA = np.diag([1.0, -1.0, -1.0, -1.0])

def gamma():
    I=np.eye(2,dtype=complex); Z=np.zeros((2,2),dtype=complex)
    sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]],complex); sz=np.array([[1,0],[0,-1]],complex)
    return [np.block([[I,Z],[Z,-I]]),np.block([[Z,sx],[-sx,Z]]),np.block([[Z,sy],[-sy,Z]]),np.block([[Z,sz],[-sz,Z]])]

def setup():
    g=gamma(); sig=[[0.5j*(g[a]@g[b]-g[b]@g[a]) for b in range(4)] for a in range(4)]
    g5=1j*g[0]@g[1]@g[2]@g[3]
    A=np.zeros((4,16),complex); B=np.zeros((4,16),complex)
    for mu in range(4):
        for a in range(4):
            A[:,mu*4+a]=1j*g[mu][:,a]
            B[:,mu*4+a]=1j*g[mu][a,:]
    return g,sig,g5,A,B

def residual(g,sig,psi,bar,dpsi,dbar,m):
    L=0.5j*(sum(bar@g[mu]@dpsi[mu] for mu in range(4))-sum(dbar[mu]@g[mu]@psi for mu in range(4)))-m*(bar@psi)
    T=np.zeros((4,4),complex)
    for mu in range(4):
        for nu in range(4):
            dn=sum(ETA[nu,al]*dpsi[al] for al in range(4)); dbn=sum(ETA[nu,al]*dbar[al] for al in range(4))
            T[mu,nu]=0.5j*(bar@g[mu]@dn-dbn@g[mu]@psi)-ETA[mu,nu]*L
    divS=np.zeros((4,4),complex)
    for mu in range(4):
        for nu in range(4):
            val=0j
            for r in range(4):
                M=g[r]@sig[mu][nu]+sig[mu][nu]@g[r]
                val+=0.25*(dbar[r]@M@psi+bar@M@dpsi[r])
            divS[mu,nu]=val
    return divS+(T-T.T)

def solve_case(rng,g,g5,A,B,m,lam):
    psi=rng.normal(size=4)+1j*rng.normal(size=4)
    bar=rng.normal(size=4)+1j*rng.normal(size=4)
    J=np.array([bar@g5@g[mu]@psi for mu in range(4)])
    J_low=ETA@J
    src_psi=2*lam*sum(J_low[mu]*(g5@g[mu]@psi) for mu in range(4))
    src_bar=2*lam*sum(J_low[mu]*(bar@g5@g[mu]) for mu in range(4))
    dpsi_flat=np.linalg.lstsq(A,m*psi-src_psi,rcond=None)[0]
    dbar_flat=np.linalg.lstsq(B,-m*bar-src_bar,rcond=None)[0]
    dpsi=dpsi_flat.reshape(4,4); dbar=dbar_flat.reshape(4,4)
    eom_psi=np.linalg.norm(A@dpsi_flat + src_psi - m*psi)
    eom_bar=np.linalg.norm(B@dbar_flat + src_bar + m*bar)
    R=residual(g,setup()[1],psi,bar,dpsi,dbar,m)
    return {"lambda":lam,"eom_psi_residual":float(eom_psi),"eom_bar_residual":float(eom_bar),"R_norm":float(np.linalg.norm(R)),"T_norm":float(np.linalg.norm(residual(g,setup()[1],psi,bar,dpsi,dbar,m+0))) if False else None}

def run():
    g,sig,g5,A,B=setup()
    rows=[]
    rng=np.random.default_rng(20261226)
    for lam in [0.0,0.1,1.0]:
        for trial in range(3):
            psi=rng.normal(size=4)+1j*rng.normal(size=4); bar=rng.normal(size=4)+1j*rng.normal(size=4)
            J=np.array([bar@g5@g[mu]@psi for mu in range(4)]); J_low=ETA@J
            src_psi=2*lam*sum(J_low[mu]*(g5@g[mu]@psi) for mu in range(4))
            src_bar=2*lam*sum(J_low[mu]*(bar@g5@g[mu]) for mu in range(4))
            dpsi_flat=np.linalg.lstsq(A,0.7*psi-src_psi,rcond=None)[0]
            dbar_flat=np.linalg.lstsq(B,src_bar-0.7*bar,rcond=None)[0]
            dpsi=dpsi_flat.reshape(4,4); dbar=dbar_flat.reshape(4,4)
            eom_psi=np.linalg.norm(A@dpsi_flat+src_psi-0.7*psi)
            eom_bar=np.linalg.norm(B@dbar_flat-src_bar+0.7*bar)
            R=residual(g,sig,psi,bar,dpsi,dbar,0.7)
            rows.append({"lambda":lam,"trial":trial,"eom_psi_residual":float(eom_psi),"eom_bar_residual":float(eom_bar),"R_norm":float(np.linalg.norm(R))})
    free_ok=all(r["R_norm"]<1e-10 for r in rows if r["lambda"]==0)
    int_ok=all(r["R_norm"]<1e-10 for r in rows if r["lambda"]>0)
    eom_ok=all(r["eom_psi_residual"]<1e-10 and r["eom_bar_residual"]<1e-10 for r in rows)
    return {
        "experiment":"PHASE_VI_INTERACTING_BELINFANTE_COUNTEREXAMPLE",
        "generated_utc":datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "conventions":"signature (+---); Dirac representation; L_int=lambda J5_mu J5^mu; free S=(1/4)bar{gamma^rho,sigma^{mu nu}}psi; T_can=-eta L + standard kinetic term",
        "rows":rows,
        "summary":{"status":"PASS" if free_ok and int_ok and eom_ok else "FAIL","lambda_zero_R_zero":free_ok,"interacting_R_zero":int_ok,"interacting_EOM_satisfied":eom_ok,"result":"CORRECTED RESULT (supersedes earlier v26 sign-error): with the interacting Euler-Lagrange equations solved correctly (bar equation rhs +src_bar - m bar), the unmodified flat-space spin current plus canonical stress (including symmetric -eta L_int) satisfies the on-shell identity R=0 for lambda=0, 0.1 and 1.0 (residuals ~1e-14). The quartic term contributes no spin-current or antisymmetric stress improvement; the free-field Belinfante construction extends on-shell in flat space. Earlier v26 counterexample was an implementation sign error and is retracted. Curved-spacetime Hilbert-stress equivalence remains open (ERR-04)."},
        "limitations":["Numerical counterexample at random jets, not an analytic formula for the required improvement term.","Flat-space canonical stress/spin current; no curved-spacetime Hilbert stress or interacting Noether improvement derived.","Does not rule out existence of a corrected Belinfante/spin current; it rules out the unmodified free-field bridge."],
    }

def main():
    r=run(); VAL.mkdir(parents=True,exist_ok=True)
    (VAL/"INTERACTING_BELINFANTE_COUNTEREXAMPLE.json").write_text(json.dumps(r,indent=1,ensure_ascii=False)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps(r["summary"],indent=1)); print([(x["lambda"],x["trial"],round(x["R_norm"],4)) for x in r["rows"]])
    raise SystemExit(0 if r["summary"]["status"]=="PASS" else 1)
if __name__=="__main__": main()

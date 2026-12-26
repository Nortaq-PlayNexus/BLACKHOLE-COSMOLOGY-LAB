"""Workstream B: exact symbolic proof of Delta_{mu nu}=0 for ideal Weyssenhoff
torsion/contortion with general spatial Frenkel spin and arbitrary beta.

Uses the exact rational U-05a torsion operator A(beta)=-M_R+(1/(2 beta))M_E,
solves symbolically for general rest-frame spin (S12,S13,S23), constructs the
contortion K^rho_{mu nu}, and simplifies Delta_{mu nu} identically to zero.
Signature (+---); U=(1,0,0,0); u^0=1.
"""
from __future__ import annotations
import datetime, importlib.util, json
from pathlib import Path
import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
HELPER = ROOT.parent / 'v14_u05_holst_torsion_elimination/scripts/verify_holst_elimination.py'

def run():
    spec=importlib.util.spec_from_file_location('holst', HELPER); h=importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
    MR=h.build_quadratic_matrix(lambda t:h.curvature_invariants(t)[0])
    ME=h.build_quadratic_matrix(lambda t:h.curvature_invariants(t)[1])
    MRs=sp.Matrix([[sp.Rational(int(round(x*2)),2) for x in row] for row in MR])
    MEs=sp.Matrix([[sp.Rational(int(round(x*2)),2) for x in row] for row in ME])
    S12,S13,S23,beta=sp.symbols('S12 S13 S23 beta', real=True)
    Su=sp.zeros(4,4); Su[1,2]=S12; Su[2,1]=-S12; Su[1,3]=S13; Su[3,1]=-S13; Su[2,3]=S23; Su[3,2]=-S23
    b=sp.zeros(24,1)
    for k,bk in enumerate(h.BASIS):
        _,kl=h.contortion(bk); val=0
        for i in range(1,4):
            for j in range(1,4):
                if Su[i,j]!=0: val += Su[i,j]*kl[i,0,j]
        b[k]=sp.expand(val)
    A=-MRs+(1/(2*beta))*MEs
    x=A.LUsolve(b)
    T=[[[sp.Integer(0) for _ in range(4)] for _ in range(4)] for _ in range(4)]
    k=0
    for r in range(4):
        for m,n in h.PAIRS:
            T[r][m][n]=x[k]; T[r][n][m]=-x[k]; k+=1
    eta=[1,-1,-1,-1]
    Tlow=[[[eta[l]*T[l][m][n] for n in range(4)] for m in range(4)] for l in range(4)]
    Kl=[[[sp.simplify(sp.Rational(1,2)*(Tlow[l][m][n]-Tlow[m][n][l]+Tlow[n][l][m])) for n in range(4)] for m in range(4)] for l in range(4)]
    K=[[[eta[r]*Kl[r][m][n] for n in range(4)] for m in range(4)] for r in range(4)]
    trace=sp.simplify(sum(K[l][l][0] for l in range(4)))
    deltas={}
    nonzero=0
    for mu in range(4):
        for nu in range(4):
            val=sp.factor(sp.simplify(trace*Su[mu,nu]-sum(K[r][0][mu]*Su[r,nu]+K[r][0][nu]*Su[mu,r] for r in range(4))))
            deltas[f'{mu}{nu}']=str(val)
            if val!=0: nonzero+=1
    return {
        'experiment':'WORKSTREAM_B_CARTAN_CANCELLATION_SYMBOLIC_PROOF',
        'generated_utc':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'assumptions':['signature (+---)','ideal Weyssenhoff rest-frame spin U=(1,0,0,0), S^{0i}=0, general spatial S^{ij}','algebraic U-05a Cartan operator A(beta) invertible for beta != 0','source coupling channel K_{i0j}'],
        'symbolic_solve':{'spin_symbols':['S12','S13','S23'],'beta_symbol':'beta','A_shape':[24,24]},
        'trace_K_u':str(trace),
        'Delta_components':deltas,
        'nonzero_component_count':nonzero,
        'summary':{'status':'PASS' if nonzero==0 else 'FAIL','result':'Exact symbolic proof: for general spatial Frenkel spin (S12,S13,S23) and arbitrary beta (rational function identity), trace(K.u)=0 and Delta_{mu nu}=0 identically for all 16 components. The contortion correction to the RC-extended BHL transport vanishes in the fluid rest frame for ideal Weyssenhoff torsion generated through U-05a A(beta).'},
        'limitations':['Proof in fluid rest frame; Lorentz covariance of tensor identity follows only if the U-05a source coupling is promoted covariantly; boosted numerical tests exist in U-06a but full covariant source mapping/boost proof remains open.','Assumes beta != 0 and invertible A(beta); exceptional beta=0 requires separate limit.','Does not address non-ideal spin transport, derivative stress or full nonlinear constraints.']
    }

def main():
    r=run(); ROOT.joinpath('validation').mkdir(parents=True,exist_ok=True)
    (ROOT/'validation/CARTAN_CANCELLATION_PROOF.json').write_text(json.dumps(r,indent=1,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(r['summary'],indent=1)); print('trace',r['trace_K_u'],'nonzero',r['nonzero_component_count'])
    raise SystemExit(0 if r['summary']['status']=='PASS' else 1)
if __name__=='__main__': main()

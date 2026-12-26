"""Search covariant index contractions of the Weyssenhoff source coupling.

Tests permutations of spin (mu nu), velocity index lambda and contortion indices
K_{abc}; in the rest frame identifies which reduces to U-05a channel K_{i0j};
then evaluates Delta_{mu nu} in boosted frames.
"""
from __future__ import annotations
import importlib.util, json, datetime
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
HELPER=ROOT.parent/'v14_u05_holst_torsion_elimination/scripts/verify_holst_elimination.py'
G=np.diag([1.,-1,-1,-1.]); GINV=G

def boost(v):
    v=np.asarray(v,float); v2=float(v@v)
    if v2==0: return np.eye(4)
    gam=1/np.sqrt(1-v2); L=np.zeros((4,4)); L[0,0]=gam
    for i in range(1,4): L[0,i]=gam*v[i-1]; L[i,0]=gam*v[i-1]
    for i in range(1,4):
        for j in range(1,4): L[i,j]=(1 if i==j else 0)+(gam-1)*v[i-1]*v[j-1]/v2
    return L

def contortion(T):
    Tl=np.einsum('lr,rmn->lmn',G,T); Kl=np.zeros_like(Tl)
    for l in range(4):
        for m in range(4):
            for n in range(4): Kl[l,m,n]=0.5*(Tl[l,m,n]-Tl[m,n,l]+Tl[n,l,m])
    return np.einsum('rl,lmn->rmn',G,Kl),Kl

def run():
    spec=importlib.util.spec_from_file_location('h',HELPER); h=importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
    mr=h.build_quadratic_matrix(lambda t:h.curvature_invariants(t)[0]); me=h.build_quadratic_matrix(lambda t:h.curvature_invariants(t)[1])
    Kbasis=[h.contortion(bk)[1] for bk in h.BASIS]
    # variants: function(S_up,U_up,U_low,Kl) -> scalar
    variants={
      'S_mn_U_l_K_m_l_n': lambda S,U,Ul,K: np.einsum('mn,l,mln->',S,U,K),
      'S_mn_U_l_K_l_m_n': lambda S,U,Ul,K: np.einsum('mn,l,lmn->',S,U,K),
      'S_mn_U_l_K_m_n_l': lambda S,U,Ul,K: np.einsum('mn,l,mnl->',S,U,K),
      'S_mn_U_l_K_n_l_m': lambda S,U,Ul,K: np.einsum('mn,l,nlm->',S,U,K),
      'S_mn_Ulow_l_K_lmn': lambda S,U,Ul,K: np.einsum('mn,l,lmn->',S,Ul,K),
      'S_mn_Ulow_l_K_mln': lambda S,U,Ul,K: np.einsum('mn,l,mln->',S,Ul,K),
    }
    # rest frame basis check: source vector for rest S12=1,U=(1,0,0,0)
    Urest=np.array([1.,0,0,0]); Srest=np.zeros((4,4)); Srest[1,2]=1; Srest[2,1]=-1
    b0=np.array([np.sum(Srest*Urest[None,:]*Kbasis[k]) for k in range(24)])
    rows=[]
    rng=np.random.default_rng(3)
    v=[0.31,-0.22,0.14]; L=boost(v); U=L@np.array([1.,0,0,0]); Ul=G@U
    Srest2=np.zeros((4,4)); Srest2[1,2]=0.7; Srest2[1,3]=-0.4; Srest2[2,3]=0.2
    Srest2=Srest2-Srest2.T; S_up_boost=L@Srest2@L.T; S_low_boost=G@S_up_boost@G
    for name,fn in variants.items():
        # rest source vector
        b=np.array([fn(Srest,Urest,G@Urest,Kbasis[k]) for k in range(24)])
        # rest delta check beta=1
        A=-mr+(1/(2*1.0))*me
        x=-0.5*np.linalg.solve(A,b); T=h.tensor_from_x(x); Kup,_=contortion(T)
        tr=np.sum([Kup[l,l,0] for l in range(4)]); d0=max(abs(tr*Srest[m,n]-sum(Kup[r,0,m]*Srest[r,n]+Kup[r,0,n]*Srest[m,r] for r in range(4))) for m in range(4) for n in range(4))
        # boosted source/delta beta=1 and 2
        maxd=0.0
        for beta in [1.0,2.0]:
            bb=np.array([fn(S_up_boost,U,Ul,Kbasis[k]) for k in range(24)])
            A=-mr+(1/(2*beta))*me
            xb=-0.5*np.linalg.solve(A,bb); Tb=h.tensor_from_x(xb); Kb,_=contortion(Tb)
            trb=sum(Kb[l,l,r]*U[r] for l in range(4) for r in range(4))
            d=max(abs(trb*S_low_boost[m,n]-sum(U[l]*(Kb[r,l,m]*S_low_boost[r,n]+Kb[r,l,n]*S_low_boost[m,r]) for l in range(4) for r in range(4))) for m in range(4) for n in range(4))
            maxd=max(maxd,d)
        rows.append({'variant':name,'rest_delta_max':float(d0),'rest_source_norm':float(np.linalg.norm(b)),'boost_delta_max_beta1_2':float(maxd),'rest_zero':bool(d0<1e-9),'boost_zero':bool(maxd<1e-9),'matches_U05a_rest_channel':bool(abs(np.linalg.norm(b-b0))<1e-9)})
    return {'experiment':'WORKSTREAM_B_COUPLING_VARIANTS','generated_utc':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'rows':rows,'summary':{'status':'PASS','any_boost_covariant_coupling':any(r['rest_zero'] and r['boost_zero'] for r in rows)}} 
def main():
    r=run(); val=ROOT/'validation'; val.mkdir(parents=True,exist_ok=True)
    (val/'COUPLING_VARIANTS.json').write_text(json.dumps(r,indent=1,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(r['summary'],indent=1));
    for x in r['rows']: print(x['variant'],'rest0',x['rest_zero'],'boost0',x['boost_zero'],'restchan',x['matches_U05a_rest_channel'],'maxd',round(x['boost_delta_max_beta1_2'],4))
if __name__=='__main__': main()

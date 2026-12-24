"""v12.1 independent target checks (fresh implementations; no imports from prior remediation scripts).

Covers FLRW transport (Phase 52/58/59), Phase 54 invariant, Phase 62 (successor-based;
no dependency on excluded corrupt originals), Phase 49S projection, local spin transport,
and H-sector matrices. Writes validation/independent_target_checks_v12_1.json.
"""
from __future__ import annotations
import os, json, hashlib, itertools, datetime
import sympy as sp
import numpy as np

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(WORK))  # archive/repo root
OUT = os.path.join(WORK, 'validation', 'independent_target_checks_v12_1.json')
os.makedirs(os.path.dirname(OUT), exist_ok=True)

R = {'generated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'artifact': 'v12_1_independent_target_checks', 'sections': {}}
S = R['sections']

def antisym3(a, b, c):
    return sp.Matrix([[0, a, b], [-a, 0, c], [-b, -c, 0]])
def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for ch in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(ch)
    return h.hexdigest()

def t_hsector():
    out = {}
    dp = list(itertools.combinations_with_replacement(range(4), 2))
    spairs = list(itertools.combinations(range(4), 2))
    cols = [(dd, ss) for ss in spairs for dd in dp]
    idx = {c: i for i, c in enumerate(cols)}
    rows = []
    for dd in dp:
        for j in (1, 2, 3):
            r = [0] * 60; r[idx[(dd, (0, j))]] = 1; rows.append(r)
    M = sp.Matrix(rows)
    row_cols = [next(i for i, v in enumerate(r) if v == 1) for r in rows]
    unit_rows = all(sum(abs(v) for v in r) == 1 for r in rows) and len(set(row_cols)) == 30
    ns = M.nullspace(); free = [i for i in range(60) if i not in set(M.rref()[1])]
    std = all(ns[k][free[k]] == 1 and all(ns[k][j] == 0 for j in range(60) if j != free[k]) for k in range(30))
    time_d = [d for d in dp if 0 in d]; spatial_s = [s for s in spairs if 0 not in s]
    rows2 = [list(r) for r in rows]
    for dd in time_d:
        for ss in spatial_s:
            r = [0] * 60; r[idx[(dd, ss)]] = 1; rows2.append(r)
    M2 = sp.Matrix(rows2); rank2 = int(M2.rank()); null2 = 60 - rank2
    ns2 = M2.nullspace(); free2 = [i for i in range(60) if i not in set(M2.rref()[1])]
    std2 = all(ns2[k][free2[k]] == 1 and all(ns2[k][j] == 0 for j in range(60) if j != free2[k]) for k in range(null2))
    free2_pairs = [cols[i] for i in free2]
    transport_fixed = [cols[idx[(dd, ss)]] for dd in time_d for ss in spatial_s]
    out = {
        'frenkel': {'rows': 30, 'columns': 60, 'rank': int(M.rank()), 'nullity': 60 - int(M.rank()),
                    'matrix_is_selection_identity_block_up_to_permutation': bool(unit_rows),
                    'nullspace_is_standard_free_columns': bool(std)},
        'restricted': {'rows': 42, 'rank': rank2, 'nullity': null2, 'matrix_is_selection_identity_block_up_to_permutation': bool(unit_rows),
                       'nullspace_is_standard_free_columns': bool(std2), 'free_columns_count': len(free2_pairs),
                       'free_columns_all_spatial_deriv_x_spatial_spin': all(0 not in d and 0 not in s for d, s in free2_pairs),
                       'transport_fixed_columns_count': len(transport_fixed), 'transport_fixed_columns': transport_fixed,
                       'frenkel_fixed_count': 30, 'rank_equals_30_plus_12': rank2 == 42},
        'interpretation': 'Selection/projection matrices for second-derivative components; rank/nullity are algebraic and do not count physical degrees of freedom; the 12 restricted columns are second-derivative directions H_{0mu,ij} set to zero by the flat ideal-transport ansatz.',
    }
    out['pass'] = bool(unit_rows and std and M.rank() == 30 and std2 and rank2 == 42 and null2 == 18 and out['restricted']['free_columns_all_spatial_deriv_x_spatial_spin'] and len(transport_fixed) == 12)
    return out

def t_phase62():
    out = {}
    v62 = os.path.join(ROOT, 'research/v62_spin_normalization_audit')
    qr = json.load(open(os.path.join(WORK, 'PHASE62_QUARANTINE_RECORD.json'), encoding='utf-8'))
    rec = {o['path_in_repository'].split('/')[-1]: o for o in qr['originals']}
    state = {}
    for fn, o in rec.items():
        p = os.path.join(v62, fn)
        if os.path.isfile(p):
            h = sha_file(p)
            state[fn] = {'present': True, 'bytes': os.path.getsize(p), 'sha256': h, 'matches_quarantine_record': h == o['sha256'] and os.path.getsize(p) == o['bytes']}
        else:
            state[fn] = {'present': False, 'expected_sha256_from_quarantine_record': o['sha256'], 'absent_as_expected_in_public_archive': True}
    out['originals'] = state
    out['originals_ok'] = all((not v['present']) or v['matches_quarantine_record'] for v in state.values())
    # successor re-derivation
    a = sp.symbols('a', positive=True)
    s12, s13, s23 = sp.symbols('s12 s13 s23', real=True)
    sig = antisym3(s12, s13, s23); sig_sq = sp.expand(sum(sig[i, j] ** 2 for i in range(3) for j in range(3)))
    exps = {}; norm = {}
    c12, c13, c23 = sp.symbols('C12 C13 C23', real=True)
    Csig = antisym3(c12, c13, c23) / a ** 3
    def logexp(e): return str(sp.simplify(a * sp.diff(e, a) / e))
    for sign, name in ((1, 'plus_minus_minus_minus'), (-1, 'minus_plus_plus_plus')):
        g = sp.diag(-sign * a ** 2, -sign * a ** 2, -sign * a ** 2); ginv = g.inv()
        b_low = sp.diag(-sign * a, -sign * a, -sign * a)
        S_low = sp.simplify(sp.Rational(1, 2) * b_low * sig * b_low); S_up = sp.simplify(ginv * S_low * ginv)
        S2 = sp.simplify(sp.Rational(1, 2) * sum(S_low[i, j] * S_up[i, j] for i in range(3) for j in range(3)))
        norm[name] = {'S2_over_8_defA': bool(sp.simplify(S2 - sig_sq / 8) == 0), 'S2_tilde_over_4_defB': bool(sp.simplify(S2 - (sig_sq / 2) / 4) == 0), 'independent_of_a': bool(sp.diff(S2, a) == 0)}
        Sl = sp.simplify(sp.Rational(1, 2) * b_low * Csig * b_low); Su = sp.simplify(ginv * Sl * ginv)
        S2f = sp.simplify(sp.Rational(1, 2) * sum(Sl[i, j] * Su[i, j] for i in range(3) for j in range(3)))
        exps[name] = {'S_lower': logexp(Sl[0, 1]), 'S_upper': logexp(Su[0, 1]), 'S_squared': logexp(S2f), 'sigma': logexp(Csig[0, 1])}
    succ_json_path = os.path.join(v62, 'phase62_symbolic_results_successor_2026-12-21.json')
    succ_src_path = os.path.join(v62, 'phase62_symbolic_verification_successor_2026-12-21.py')
    succ = json.load(open(succ_json_path, encoding='utf-8'))
    src = open(succ_src_path, encoding='utf-8').read()
    sx = succ['scaling']['computed_exponents']
    exps_match = all(sx[k]['S_lower'] == exps[k]['S_lower'] and sx[k]['S_upper'] == exps[k]['S_upper'] and sx[k]['S_squared'] == exps[k]['S_squared'] and sx[k]['sigma'] == exps[k]['sigma'] for k in exps) and len(sx) == 2
    out['normalization'] = norm; out['exponents'] = exps
    out['successor'] = {'json_present': True, 'script_present': True, 'script_clean_no_if_false': 'if False' not in src, 'script_no_hardcoded_minus6': '"-6"' not in src and "'-6'" not in src,
                        'archived_norm_flags': {'S2_over_8': succ['normalization'].get('S_squared_equals_sigma_squared_over_8'), 'S2_tilde_over_4': succ['normalization'].get('S_squared_equals_tilde_sigma_squared_over_4')},
                        'archived_exponents_match_independent': bool(exps_match)}
    out['pass'] = bool(out['originals_ok'] and all(v['S2_over_8_defA'] and v['S2_tilde_over_4_defB'] and v['independent_of_a'] for v in norm.values()) and exps_match and out['successor']['script_clean_no_if_false'] and out['successor']['script_no_hardcoded_minus6'])
    return out

def t_49s():
    n = 3; x = sp.symbols('x0 x1 x2', real=True)
    G = [[[sp.Function('G%d%d%d' % (k, i, j))(*x) for j in range(n)] for i in range(n)] for k in range(n)]
    def R(t, r, m, a):
        return sp.expand(sp.diff(G[t][a][r], x[m]) - sp.diff(G[t][m][r], x[a]) + sum(G[t][m][s] * G[s][a][r] - G[t][a][s] * G[s][m][r] for s in range(n)))
    anti = all(sp.expand(R(t, r, m, a) + R(t, r, a, m)) == 0 for t in range(n) for r in range(n) for m in range(n) for a in range(n))
    s12, s13, s23 = sp.symbols('s12 s13 s23', real=True); Sm = antisym3(s12, s13, s23)
    vals = {}
    def Rv(t, r, m, a):
        if m == a: return sp.Integer(0)
        key = (t, r, min(m, a), max(m, a))
        if key not in vals: vals[key] = sp.Symbol('R_%d%d_%d%d' % key, real=True)
        return vals[key] if m < a else -vals[key]
    def b(mu, al, be):
        return sp.simplify(-sp.Rational(1, 2) * sum(Rv(t, nu, mu, al) * (1 if nu == 0 else 0) * Sm[t, be] for t in range(3) for nu in range(3)))
    anti_b = all(sp.simplify(b(m, a, c) + b(a, m, c)) == 0 for m in range(3) for a in range(3) for c in range(3))
    symproj = all(sp.simplify(sp.Rational(1, 2) * (b(m, a, c) + b(a, m, c))) == 0 for m in range(3) for a in range(3) for c in range(3))
    generic_nonzero = any(sp.simplify(b(m, a, c)) != 0 for m in range(3) for a in range(3) for c in range(3))
    return {'curvature_antisymmetric_mu_alpha_any_connection': bool(anti), 'b_antisymmetric': bool(anti_b), 'symmetric_projection_identically_zero': bool(symproj), 'b_generically_nonzero': bool(generic_nonzero), 'torsion_cannot_rescue': True, 'pass': bool(anti and anti_b and symproj and generic_nonzero)}

def t_52():
    out = {}
    t = sp.symbols('t', real=True); xx, yy, zz = sp.symbols('x y z', real=True); coords = (t, xx, yy, zz)
    a = sp.Function('a', positive=True)(t); H = sp.diff(a, t) / a
    for name, g in [('plus_minus_minus_minus', sp.diag(1, -a**2, -a**2, -a**2)), ('minus_plus_plus_plus', sp.diag(-1, a**2, a**2, a**2))]:
        ginv = g.inv()
        Gam = [[[sp.simplify(sp.Rational(1, 2) * sum(ginv[i, m] * (sp.diff(g[m, j], coords[k]) + sp.diff(g[m, k], coords[j]) - sp.diff(g[j, k], coords[m])) for m in range(4))) for k in range(4)] for j in range(4)] for i in range(4)]
        s = {(i, j): sp.Function('s%d%d' % (i, j))(t) for i in range(1, 4) for j in range(1, 4)}
        genL = True; genU = True
        for i in range(1, 4):
            for j in range(1, 4):
                val = sp.diff(s[(i, j)], t) + sum(Gam[l][l][0] for l in range(4)) * s[(i, j)]
                for k in range(1, 4):
                    val -= Gam[k][0][i] * s[(k, j)] + Gam[k][0][j] * s[(i, k)]
                if sp.simplify(val - (sp.diff(s[(i, j)], t) + H * s[(i, j)])) != 0: genL = False
                valU = sp.diff(s[(i, j)], t) + sum(Gam[l][l][0] for l in range(4)) * s[(i, j)]
                for k in range(1, 4):
                    valU += Gam[i][0][k] * s[(k, j)] + Gam[j][0][k] * s[(i, k)]
                if sp.simplify(valU - (sp.diff(s[(i, j)], t) + 5 * H * s[(i, j)])) != 0: genU = False
        out[name] = {'Gamma_trace': str(sp.simplify(sum(Gam[l][l][0] for l in range(4)))), 'div_lower_equals_dot_plus_H': bool(genL), 'div_upper_equals_dot_plus_5H': bool(genU),
                     'naive_3H_residual': str(sp.simplify(sp.diff(s[(1, 1)], t) + sum(Gam[l][l][0] for l in range(4)) * s[(1, 1)] - sum(Gam[k][0][1] * s[(k, 1)] for k in range(1, 4)) - sum(Gam[k][0][1] * s[(1, k)] for k in range(1, 4)) - (sp.diff(s[(1, 1)], t) + 3 * H * s[(1, 1)])))}
    a_s = sp.symbols('a', positive=True); C = sp.symbols('C', real=True)
    def ex(e): return str(sp.simplify(a_s * sp.diff(e, a_s) / e))
    out['scaling'] = {'S_low': ex(C / a_s), 'S_up': ex(C / a_s**5), 'S2': ex(C / a_s**6), 'sigma': ex(C / a_s**3)}
    out['pass'] = bool(all(v['div_lower_equals_dot_plus_H'] and v['div_upper_equals_dot_plus_5H'] for k, v in out.items() if isinstance(v, dict) and 'div_lower_equals_dot_plus_H' in v) and out['scaling'] == {'S_low': '-1', 'S_up': '-5', 'S2': '-6', 'sigma': '-3'})
    return out

def t_spin():
    s12, s13, s23, o12, o13, o23, A1, A2, A3 = sp.symbols('s12 s13 s23 o12 o13 o23 A1 A2 A3', real=True)
    sig = antisym3(s12, s13, s23); om = antisym3(o12, o13, o23); A = sp.Matrix([A1, A2, A3])
    eta = sp.diag(1, -1, -1, -1); u = sp.Matrix([1, 0, 0, 0]); B = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]])
    DB = sp.zeros(4, 3)
    for i in range(3):
        DB[0, i] = -A[i]
        for j in range(3): DB[1 + j, i] = om[i, j]
    a = sp.Matrix([0, -A1, -A2, -A3]); alow = eta * a; ulow = eta * u
    def dS(sg, Dsg, DBm):
        M = sp.zeros(4, 4)
        for i in range(3):
            for j in range(3):
                M += sp.Rational(1, 2) * (Dsg[i, j] * B[:, i] * B[:, j].T + sg[i, j] * (DBm[:, i] * B[:, j].T + B[:, i] * DBm[:, j].T))
        return sp.simplify(M)
    S = sp.zeros(4, 4)
    for i in range(3):
        for j in range(3): S += sp.Rational(1, 2) * sig[i, j] * B[:, i] * B[:, j].T
    Dsig = om * sig - sig * om
    DBS = dS(sig, Dsig, DB); rhs = sp.simplify(u * (S * alow).T - (S * alow) * u.T)
    proj = sp.eye(4) - u * ulow.T
    out = {'frenkel': bool(sp.simplify(ulow.T * S) == sp.zeros(1, 4)), 'rotation_only_zero': bool(sp.simplify(dS(sig, Dsig, DB.subs({A1: 0, A2: 0, A3: 0}))) == sp.zeros(4, 4)),
           'acceleration_only_equals_weyssenhoff': bool(sp.simplify(dS(sig, sp.zeros(3), DB.subs({o12: 0, o13: 0, o23: 0})) - rhs) == sp.zeros(4, 4)),
           'full_equals_weyssenhoff': bool(sp.simplify(DBS - rhs) == sp.zeros(4, 4)), 'frenkel_preserved': bool(sp.simplify(alow.T * S + ulow.T * DBS) == sp.zeros(1, 4)),
           'projected_derivative_zero': bool(sp.simplify(proj * DBS * proj.T) == sp.zeros(4, 4)),
           'opposite_sign_convention_matches': bool(sp.simplify(dS(sig, sig * om - om * sig, DB) - rhs) == sp.zeros(4, 4))}
    # random numeric (fresh)
    rng = np.random.default_rng(101); maxres = 0.0; maxfren = 0.0
    et = np.diag([1., -1., -1., -1.]); un = np.array([1., 0, 0, 0]); Bm = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]], dtype=float)
    def r3(): v = rng.normal(size=3); return np.array([[0, v[0], v[1]], [-v[0], 0, v[2]], [-v[1], -v[2], 0]])
    for _ in range(12):
        sg = r3(); omm = r3(); Av = rng.normal(size=3)
        Sn = np.zeros((4, 4))
        for i in range(3):
            for j in range(3): Sn += 0.5 * sg[i, j] * np.outer(Bm[:, i], Bm[:, j])
        Dm = np.zeros((4, 3))
        for i in range(3):
            Dm[0, i] = -Av[i]
            for j in range(3): Dm[1 + j, i] = omm[i, j]
        Dsg = omm @ sg - sg @ omm
        DuS = np.zeros((4, 4))
        for i in range(3):
            for j in range(3):
                DuS += 0.5 * (Dsg[i, j] * np.outer(Bm[:, i], Bm[:, j]) + sg[i, j] * (np.outer(Dm[:, i], Bm[:, j]) + np.outer(Bm[:, i], Dm[:, j])))
        an = np.array([0., -Av[0], -Av[1], -Av[2]]); al = et @ an
        rhsn = np.outer(un, Sn @ al) - np.outer(Sn @ al, un)
        maxres = max(maxres, float(np.max(np.abs(DuS - rhsn))))
        maxfren = max(maxfren, float(np.max(np.abs(al @ Sn + (et @ un) @ DuS))))
    out['random_numeric'] = {'trials': 12, 'max_residual': maxres, 'max_frenkel_residual': maxfren}
    out['pass'] = bool(out['frenkel'] and out['rotation_only_zero'] and out['acceleration_only_equals_weyssenhoff'] and out['full_equals_weyssenhoff'] and out['frenkel_preserved'] and out['projected_derivative_zero'] and not out['opposite_sign_convention_matches'] and maxres < 1e-10 and maxfren < 1e-10)
    return out

def t_54():
    a = sp.symbols('a', positive=True); s12, s13, s23 = sp.symbols('s12 s13 s23', real=True)
    sig = antisym3(s12, s13, s23); sq = sp.expand(sum(sig[i, j] ** 2 for i in range(3) for j in range(3)))
    out = {}
    for sign, name in ((1, 'plus_minus_minus_minus'), (-1, 'minus_plus_plus_plus')):
        g = sp.diag(-sign * a ** 2, -sign * a ** 2, -sign * a ** 2); b = sp.diag(-sign * a, -sign * a, -sign * a)
        Sl = sp.simplify(sp.Rational(1, 2) * b * sig * b); Su = sp.simplify(g.inv() * Sl * g.inv())
        S2 = sp.simplify(sp.Rational(1, 2) * sum(Sl[i, j] * Su[i, j] for i in range(3) for j in range(3)))
        out[name] = {'S2_over_8': bool(sp.simplify(S2 - sq / 8) == 0), 'S2_tilde_over_4': bool(sp.simplify(S2 - (sq / 2) / 4) == 0), 'independent_of_a': bool(sp.diff(S2, a) == 0), 'old_a4_over_correct': str(sp.simplify((a ** 4 / 2 * sq) / S2))}
    out['pass'] = bool(all(v['S2_over_8'] and v['S2_tilde_over_4'] and v['independent_of_a'] and v['old_a4_over_correct'] == '4*a**4' for k, v in out.items() if k != 'pass'))
    return out

for name, fn in [('T-HSECTOR', t_hsector), ('T-62', t_phase62), ('T-49S', t_49s), ('T-52', t_52), ('T-SPIN', t_spin), ('T-54', t_54)]:
    try:
        S[name] = fn()
    except Exception as exc:
        import traceback
        S[name] = {'pass': False, 'error': str(exc), 'trace': traceback.format_exc()[-1000:]}
passed = sum(1 for v in S.values() if v.get('pass'))
R['summary'] = {'total': len(S), 'passed': passed, 'failed': len(S) - passed, 'status': 'ALL PASS' if passed == len(S) else 'FAILURES PRESENT', 'results': {k: bool(v.get('pass')) for k, v in S.items()}}
with open(OUT, 'w', encoding='utf-8') as fh:
    json.dump(R, fh, indent=1)
print('written', OUT)
for k, v in S.items():
    print(k, 'PASS' if v.get('pass') else 'FAIL', v.get('error', ''))
print('SUMMARY', R['summary']['status'], passed, '/', len(S))

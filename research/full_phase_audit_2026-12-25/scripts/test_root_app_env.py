import json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
BASE = Path(tempfile.gettempdir()) / 'v13_cleanroom_app' / 'root_test'
if BASE.exists(): shutil.rmtree(BASE)
BASE.mkdir(parents=True)
for name in ['app','core','database','docs','scripts','tests','visualisation']:
    shutil.copytree(REPO/name, BASE/name, ignore=shutil.ignore_patterns('__pycache__','*.pyc','.pytest_cache'))
for name in ['main.py','pyproject.toml','requirements.txt','README.md','LICENSE','CHANGELOG.md','AUTHORS.md','CITATION.cff','CONTRIBUTING.md']:
    if (REPO/name).exists(): shutil.copy2(REPO/name, BASE/name)
env = dict(os.environ); env['PYTHONDONTWRITEBYTECODE']='1'; env.pop('PYTHONPATH',None)
py = os.environ.get('V13_APP_PYTHON', sys.executable)
t0=time.time()
p = subprocess.run([py,'-B','-X','utf8','-m','pytest','-q','-p','no:cacheprovider','tests'], cwd=str(BASE), env=env, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=600)
print('rc',p.returncode,'sec',round(time.time()-t0,2))
print(p.stdout[-2000:])
print('ERR',p.stderr[-800:])
out = REPO/'research/full_phase_audit_2026-12-25/validation/ROOT_TEST_APP_ENV_CLEAN.json'
out.write_text(json.dumps({'returncode':p.returncode,'seconds':round(time.time()-t0,2),'stdout_tail':p.stdout[-3000:],'stderr_tail':p.stderr[-1200:],'clean_copy_without_database':True}, indent=1)+'\n', encoding='utf-8', newline='\n')

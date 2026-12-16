
import subprocess, os, sys
ROOT = os.path.abspath('.')
GIT = os.path.join(ROOT, 'tools', 'git', 'cmd', 'git.exe')
MG = os.path.join(ROOT, 'recomp', 'lib', 'ModernGekko')
RC = os.path.join(MG, 'vendor', 'dolphin')
DR = os.path.join(RC, 'DolRecomp')
HT = os.path.join(ROOT, 'recomp', 'lib', 'HighlyTheoretical')
PATCHES = os.path.join(ROOT, 'recomp', 'patches')
log = open(os.path.join(ROOT, 'patch_apply2.log'), 'w', encoding='utf-8')

def run(args, cwd, echo=True):
    r = subprocess.run([GIT, '-c', 'core.longpaths=true'] + args, cwd=cwd,
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    msg = (r.stdout + r.stderr).strip()
    if echo and msg:
        log.write(f'  [{r.returncode}] {msg[:600]}\n')
    return r.returncode, msg

def reset_repo(name, path):
    log.write(f'== RESET {name} ({path})\n')
    if not os.path.exists(os.path.join(path, '.git')):
        log.write('  NOT A GIT REPO - skipped\n'); return False
    rc, m = run(['status', '--porcelain'], path, echo=False)
    n = len([x for x in m.splitlines() if x.strip()])
    log.write(f'  dirty entries before: {n}\n')
    run(['checkout', '--', '.'], path)
    run(['clean', '-fdq'], path)
    rc, m = run(['status', '--porcelain'], path, echo=False)
    log.write(f'  dirty entries after reset: {len([x for x in m.splitlines() if x.strip()])}\n')
    return True

def apply_patch(repo, patchfile, label):
    p = os.path.join(PATCHES, patchfile) if not os.path.isabs(patchfile) else patchfile
    if not os.path.exists(p):
        log.write(f'!! MISSING PATCH FILE {label}: {p}\n'); return False
    rc, m = run(['apply', p], repo)
    log.write(f'{"ok " if rc==0 else "FAIL"} {label}\n')
    return rc == 0

MG_LIST = ['moderngekko-local.patch','moderngekko-macos.patch','moderngekko-launcher-signal.patch',
 'moderngekko-aurora.patch','moderngekko-standalone-launcher.patch','moderngekko-ship-hud.patch',
 'moderngekko-cheats.patch','moderngekko-renderer.patch','moderngekko-display-rate.patch',
 'moderngekko-launcher-drop.patch','moderngekko-no-dolphin-runner.patch','moderngekko-cutscene-bars.patch']
DR_LIST = ['dolrecomp-mtmsr-entry.patch','dolrecomp-gather-pipe.patch','dolrecomp-llvm-cpu.patch',
 'dolrecomp-win64-sjlj-frame.patch','dolrecomp-coff-uwtable.patch','dolrecomp-halfword-byterev.patch',
 'dolrecomp-macho-sections.patch','dolrecomp-fast-fp.patch']
HT_LIST = ['highlytheoretical-dsp-shift-wrap.patch','highlytheoretical-lpf-precision.patch']

reset_repo('ModernGekko', MG)
reset_repo('vendor/dolphin', RC)
reset_repo('vendor/dolphin/DolRecomp', DR)
ht_ok = os.path.exists(os.path.join(HT, '.git'))
if ht_ok: reset_repo('HighlyTheoretical', HT)

fails = []
log.write('== APPLY ModernGekko (12)\n')
for f in MG_LIST:
    if not apply_patch(MG, f, f): fails.append(('MG', f))
log.write('== APPLY RecompCore (series order)\n')
series = [l.strip() for l in open(os.path.join(PATCHES, 'recompcore.series'), encoding='utf-8', errors='replace') if l.strip() and not l.strip().startswith('#')]
for f in series:
    name = f if f.endswith('.patch') else f + '.patch'
    if not os.path.exists(os.path.join(PATCHES, name)):
        name2 = 'recompcore-' + name
        if os.path.exists(os.path.join(PATCHES, name2)): name = name2
    if not apply_patch(RC, name, f): fails.append(('RC', f))
log.write(f'== APPLY DolRecomp ({len(DR_LIST)})\n')
for f in DR_LIST:
    if not apply_patch(DR, f, f): fails.append(('DR', f))
if ht_ok and os.path.exists(os.path.join(HT, 'Core', 'yam.c')):
    log.write('== APPLY HighlyTheoretical (2)\n')
    for f in HT_LIST:
        if not apply_patch(HT, f, f): fails.append(('HT', f))
else:
    log.write('== HT skipped (no .git or no Core/yam.c)\n')

log.write(f'== DONE. FAILURES: {len(fails)}\n')
for k, f in fails: log.write(f'   {k}: {f}\n')
log.close()
print('FAILURES:', len(fails))
for k, f in fails[:12]: print(' ', k, f)

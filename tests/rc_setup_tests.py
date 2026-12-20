# SPDX-License-Identifier: MIT
"""Exercise the extracted installer in a fresh disposable copy. Never launch NMS."""
import argparse, hashlib, json, os, shutil, subprocess
from pathlib import Path

def run(stage,inputs,work):
    assert not work.exists() and not work.is_relative_to(inputs) and not work.is_relative_to(stage)
    assert not any((d/'Binaries/NMS.exe').exists() for d in work.parents)
    work.mkdir()
    game=work/'owned game'
    for path in ['Binaries/NMS.exe','GAMEDATA/PCBANKS/NMSARC.audioBNK.pak']:
        (game/path).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(inputs/path,game/path)
    ps=Path(os.environ['SystemRoot'])/'System32/WindowsPowerShell/v1.0/powershell.exe'
    env=os.environ.copy()
    env['PATH']=str(ps.parent)+';'+str(ps.parents[2])
    for key in ['TEMP','TMP','APPDATA','LOCALAPPDATA']:
        (work/key).mkdir()
        env[key]=str(work/key)
    keys=['Binaries/winmm.dll','Binaries/Supermoon/supermoon_playlist.dll','GAMEDATA/MODS/Supermoon_MenuAudio_Test/audio/windows/init.bnk','Binaries/bytebeat-playlist-experimental.enabled']
    def call(action,fail=False,folder=stage):
        cmd=[ps,'-NoProfile','-NonInteractive','-ExecutionPolicy','RemoteSigned','-File',folder/'Supermoon/tools/Setup.ps1','-Action',action,'-Game',game,'-Package',folder,'-ConfirmAction',action.upper()]
        p=subprocess.run(cmd,capture_output=True,cwd=work,env=env,timeout=90,creationflags=subprocess.CREATE_NO_WINDOW)
        body=json.loads(p.stdout.decode('utf-8-sig'))
        assert p.returncode==int(fail),(action,body)
        if fail:assert 'REFUSED' in body['result']
        return body
    def absent():
        assert all(not (game/k).exists() for k in keys)
    for name in ['.Supermoon-Recovery','.Supermoon-Recovery-1.2.1','.Supermoon-Recovery-1.3.0-rc1']:
        (game/name).mkdir()
        (game/name/'keep').write_bytes(b'untouched')
    call('upgrade',True)
    bad=work/'bad'
    shutil.copytree(stage,bad)
    recipe=bad/'Supermoon/build/recipe.json'
    original=recipe.read_bytes()
    recipe.write_bytes(original+b' ')
    call('install',True,bad)
    recipe.write_bytes(original)
    (bad/'winmm.dll').write_bytes(b'foreign')
    call('install',True,bad)
    absent()
    (game/keys[0]).write_bytes((stage/'winmm.dll').read_bytes())
    call('install',True)
    assert (game/keys[0]).read_bytes()==(stage/'winmm.dll').read_bytes()
    (game/keys[0]).unlink()
    assert call('install')['result']=='verified'
    ini=game/'Binaries/Supermoon/playlist.ini'
    assert ini.read_bytes()==(stage/'Supermoon/playlist.ini').read_bytes()
    s=call('status')
    assert s['result']=='candidate_present' and s['game_supported']
    assert Path(s['recovery_root']).name=='.Supermoon-Recovery-1.3.0'
    (game/keys[3]).unlink()
    assert call('resume')['result']=='verified'
    assert call('rollback')['result']=='rolled_back'
    absent()
    assert call('install')['result']=='verified'
    exe=game/'Binaries/NMS.exe'
    exe.write_bytes(b'changed')
    for action in ['install','update','resume','rollback']:
        call(action,True)
    assert call('disable')['result']=='disabled'
    absent()
    for name in ['.Supermoon-Recovery','.Supermoon-Recovery-1.2.1','.Supermoon-Recovery-1.3.0-rc1']:
        assert (game/name/'keep').read_bytes()==b'untouched'
    assert ini.read_bytes()==(stage/'Supermoon/playlist.ini').read_bytes()
    print('PASS isolated policy, recipe and DLL refusal, prior-file refusal, install, status, interrupted resume, rollback, changed-build refusal, disable and preservation')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ['stage','inputs','work']:cli.add_argument('--'+key,type=Path,required=True)
    args=cli.parse_args()
    run(args.stage.resolve(strict=True),args.inputs.resolve(strict=True),args.work.resolve())

# SPDX-License-Identifier: MIT
"""Assemble a reproducible installation ZIP from an exact pinned DLL pair; never install/publish.

The archive has complete default and example INIs. Setup manages four activation
resources and separately completes user configuration with a verified backup.
Never extract directly over an existing game directory.
"""
from pathlib import Path
import argparse,json,zipfile
import hashlib,stat
ROOT=Path(__file__).resolve().parents[1]
MARKER=b'ByteBeat automatic startup v1\r\n'
def load_json(path):return json.loads(read_file(path))
def identity(data):return {'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}


def read_file(path,limit=32*1024*1024):
    no_reparse(path)
    try:s=path.lstat()
    except FileNotFoundError:return None
    if not stat.S_ISREG(s.st_mode) or s.st_nlink!=1 or s.st_size>limit:
        raise ValueError('Unsupported file type, hard link or size: '+str(path))
    data=path.read_bytes()
    if len(data)>limit:raise ValueError('File grew beyond limit: '+str(path))
    return data



from installation_safety import no_reparse


def members(dll_dir,recipe,channel='github'):
    if channel not in ('github','nexus'):raise ValueError('Unsupported channel')
    dll_dir=Path(dll_dir);no_reparse(dll_dir)
    files={}
    for name,rel in [('winmm.dll','winmm.dll'),('supermoon_playlist.dll','Supermoon/supermoon_playlist.dll')]:
        raw=read_file(dll_dir/name)
        if raw is None or identity(raw)!=recipe['DLLs'][name]:raise ValueError('Unqualified DLL input: '+name)
        files[rel]=raw
    files['START_HERE.txt']=(ROOT/('NEXUS_START.txt' if channel=='nexus' else 'START_HERE.txt')).read_bytes()
    files['bytebeat-playlist-experimental.enabled']=MARKER
    # Ordinary installation/recovery uses only Windows PowerShell 5.1. Python
    # development/oracle and version-specific legacy tools stay in source.
    for name in ['Setup.cmd','ManualSetup.cmd','MANUAL_INSTALL.md','SETUP_README.txt','SETUP_SECURITY.txt']:
        files[name]=(ROOT/name).read_bytes()
    for name in ['Setup.ps1','ManualSetup.ps1','setup/Supermoon.Manual.psm1','setup/Supermoon.Setup.psm1','setup/Native.cs','audio_patch.json']:
        files['Supermoon/tools/'+name]=(ROOT/'tools'/name).read_bytes()
    for name in ['DefaultIni.ps1']:
        files['Supermoon/tools/setup/'+name]=(ROOT/'tools/setup'/name).read_bytes()
    files['Supermoon/build/recipe.json']=(json.dumps(recipe,indent=2)+'\n').encode()
    files['Supermoon/playlist.example.ini']=(ROOT/'source/playlist/playlist.example.ini').read_bytes()
    files['Supermoon/playlist.ini']=files['Supermoon/playlist.example.ini']
    if identity(files['Supermoon/playlist.ini'])!=recipe['configuration_defaults']:raise ValueError('Unqualified default INI template')
    for name in ['INSTALL.md','MANUAL_INSTALL.md','README.md','CHANGELOG.md','COPYING','LICENSING.md','ASSET_NOTICE.md','THIRD_PARTY_NOTICES.md']:
        files['Supermoon/'+name]=(ROOT/name).read_bytes()
    # Include the documentation linked by README/INSTALL in the end-user package.
    # Current user guides only. Historical release/qualification prose stays in
    # source rather than being presented as this rebuilt pair's qualification.
    for name in ['CONFIGURATION_AND_LAYOUT.md','SUPPORTED_FORMATS.md','TROUBLESHOOTING.md','RELEASE_NOTES.md','UPDATING.md']:
        files['Supermoon/docs/'+name]=(ROOT/'docs'/name).read_bytes()
    files['Supermoon/LICENSE']=(ROOT/'LICENSE').read_bytes()
    for name in ['Zig-MIT.txt','toolchain-only-winpthreads-MIT.txt','musl-derived-math-per-file-NOTICES.txt',
                 'musl-COPYRIGHT.txt','MinGW-COPYING-ZPL-2.1.txt','Lucent-gdtoa-per-file-NOTICES.txt',
                 'LLVM-libunwind-LICENSE.txt','LLVM-libcxxabi-LICENSE.txt','LLVM-libcxx-LICENSE.txt',
                 'libebur128-COPYING.txt','dr_mp3-repository-LICENSE.txt','dr_mp3-header-and-minimp3-notices.txt',
                 'Berkeley-queue-BSD-3-Clause.txt']:
        files['Supermoon/licenses/'+name]=(ROOT/'licenses'/name).read_bytes()
    assert files['Supermoon/playlist.ini']==files['Supermoon/playlist.example.ini']
    manifest=(json.dumps({'purpose':'Supermoon '+recipe['version']+' Windows x64 Python-free installation',
                         'qualification':recipe.get('qualification','Unspecified; no live qualification implied'),
                         'steam_build_id':recipe['steam_build_id'],
                         'end_user_setup':'Windows PowerShell Desktop 5.1: Setup.cmd automatic; ManualSetup.cmd prepares files for manual copying; no Python or external build tools',
                         'manual_tools_revision':1,
                         'directories':['Supermoon/Music/'],
                         'files':{n:identity(b) for n,b in sorted(files.items())}},indent=2)+'\n').encode()
    files['PUBLIC_FILE_MANIFEST.json']=manifest
    files['SHA256SUMS']=(''.join(identity(b)['sha256']+'  '+n+'\n' for n,b in sorted(files.items()) if n!='PUBLIC_FILE_MANIFEST.json')+identity(manifest)['sha256']+'  PUBLIC_FILE_MANIFEST.json\n').encode()
    return files


def package(dll_dir,output,recipe,channel='github'):
    files=members(dll_dir,recipe,channel);output=Path(output);no_reparse(output)
    # Exclusive creation: never rewrite a release/archive supplied by the caller.
    with output.open('xb') as f:
        with zipfile.ZipFile(f,'w',zipfile.ZIP_DEFLATED) as z:
            info=zipfile.ZipInfo('Supermoon/Music/',(2026,1,1,0,0,0))
            info.external_attr=(0o40755<<16)|0x10;z.writestr(info,b'')
            for name,data in sorted(files.items()):
                info=zipfile.ZipInfo(name,(2026,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
                info.external_attr=0o100644<<16;z.writestr(info,data)
    with zipfile.ZipFile(output) as z:
        if z.testzip() is not None or {n:z.read(n) for n in z.namelist() if not n.endswith('/')}!=files or {n for n in z.namelist() if n.endswith('/')}!={'Supermoon/Music/'}:raise ValueError('Archive verification failed')
    return {'files':len(files),'output':str(output),'identity':identity(output.read_bytes())}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--dll-dir',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
    p.add_argument('--channel',choices=('github','nexus'),default='github')
    a=p.parse_args();print(json.dumps(package(a.dll_dir,a.output,load_json(ROOT/'build/recipe.json'),a.channel),indent=2))


if __name__=='__main__':main()

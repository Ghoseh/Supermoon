# Reproducing Supermoon 1.3.0

This is a complete source snapshot based on v1.2.1-manual-tools1. It uses the
Steam 27085133 profile and a separate recovery store. The earlier release
and upgrade tools stay with their original packages. Never merge installations.

Use Windows x64, Python 3 (tested with 3.14.8) and the Windows x64 distribution
of Zig 0.15.2. Check the archive and zig.exe against build/recipe.json. The
bundled compiler, standard libraries, dr_mp3 and libebur128 are covered in
THIRD_PARTY_NOTICES.md, LICENSING.md, COPYING and licenses/. Keep .gitattributes
and exact file bytes. Build outside the game and leave outputs outside source.

From the source root in PowerShell, set $zig to the verified executable path.

```powershell
py -B tools/verify.py
py -B tools/build.py --zig $zig
```

The build prints a fresh output directory. It normalizes the PE files, checks
the compiled payload against the bootstrap pin and verifies both SHA-256 values
against build/recipe.json. The CPU setting is frozen to reproduce the live pair
(`arrowlake_s-cldemote-enqcmd-kl-pconfig-pku-uintr-widekl`). Older CPUs may
lack required instructions. Broad x64 compatibility has not been demonstrated.
Never change an identity gate to make a divergent build pass.

Set $dlls to the fresh build directory and $out to an existing empty folder
outside the game and the source tree. Use new filenames each time.

```powershell
py -B tools/package_installation.py --dll-dir $dlls --output "$out/Supermoon-1.3.0-windows-x64.zip"
py -B tools/package_installation.py --channel nexus --dll-dir $dlls --output "$out/Supermoon-1.3.0-Nexus-Manual-Download.zip"
py -B tools/package_source.py --output "$out/Supermoon-1.3.0-source.zip"
Get-ChildItem -LiteralPath $out -Filter *.zip | ForEach-Object { py -B tools/verify.py $_.FullName }
```

The manifest and SHA256SUMS list the reviewed source closure. Recheck names,
licenses, asset ownership and hashes before any new snapshot. Compare archive
hashes with the original release receipt. No game data is required to build
or package. The user's own verified local bank is required during setup.

See [test commands](../tests/README.md) and [qualification](QUALIFICATION.md).

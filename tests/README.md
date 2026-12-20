# Release checks

Start at the source root. See [build instructions](../docs/BUILD_AND_PROVENANCE.md)
for $zig and $dlls. All work folders must be new and outside source, game,
previous inputs and prior runs. Keep NMS closed and use only owned inputs.
Use normal Python without -O. Do not commit outputs or game data.

```powershell
py -B tests/manifest_verification_tests.py
py -B tools/run_tests.py --zig $zig --proxy "$dlls/winmm.dll"
py -B tests/package_installation_tests.py --dll-dir $dlls --work "$work/packages"
```

For local static checks, $inputs must contain exact, privately supplied copies
at Binaries/NMS.exe and GAMEDATA/PCBANKS/NMSARC.audioBNK.pak. Keep the inputs
separate from $work. Extract the Nexus package into a clean $nexus folder.
Windows PowerShell Desktop 5.1 is required for setup testing.

```powershell
py -B tests/native_profile_tests.py --image "$inputs/Binaries/NMS.exe"
py -B tools/prepare_audio.py --game $inputs
py -B tests/manual_installation_tests.py --package "$work/packages/extracted" --inputs $inputs --work "$work/manual"
py -B tests/rc_setup_tests.py --stage $nexus --inputs $inputs --work "$work/automatic"
```

The static checks read the image and derive the bank in memory. Installer tests
exercise disposable copies. These checks cannot establish callback lifetime or
soundtrack restoration across schedules. Keep the reliability and remediation
suites and report known failures as documented in [qualification](../docs/QUALIFICATION.md).

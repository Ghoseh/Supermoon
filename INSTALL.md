# Windows setup and removal

Use the Windows ZIP, not the source ZIP. Verify the ZIP SHA-256 against the release checksums. Keep NMS closed, Steam idle and other installers stopped during any change. Use Windows PowerShell Desktop 5.1 and the built-in .NET Framework. No Python or compiler is needed.

1. Back up personal and recovery data. Follow [the transition guide](docs/UPDATING.md) for existing installations.
2. Extract the entire download to a persistent local disk outside NMS and TEMP. Keep this package. Read SETUP_SECURITY.txt at its root.
3. Run Setup.cmd. Choose the folder containing Binaries and GAMEDATA. Check the detected path. Choose Install and type INSTALL. The bank is generated from the verified local archive. Activation comes last.
4. Require **Completed: verified** and Status showing **candidate_present** with the supported executable. Never launch with incomplete files. The separate [manual option](MANUAL_INSTALL.md) is for fresh installations only.
5. Copy music into Binaries/Supermoon/Music before starting. Existing INI values are preserved. Missing settings are added with a backup. Keep .Supermoon-Recovery-1.3.0 with the matching setup tools.

## Remove or recover

Close the game. Run the matching Setup.cmd, check Status, then Disable. Confirm all four files below are absent. Keep the remaining folders, playlist.ini, music, cache, state and recovery records.

- `Binaries/bytebeat-playlist-experimental.enabled`
- `Binaries/winmm.dll`
- `Binaries/Supermoon/supermoon_playlist.dll`
- `GAMEDATA/MODS/Supermoon_MenuAudio_Test/audio/windows/init.bnk`

For interruption, leave NMS closed and inspect Status. Use Resume only with the matching complete package on the supported build. Rollback uses this release's own verified prior state. After a game update use matching Disable only. Never force unknown resources, edit records or relabel old backups. Preserve errors and seek help if recovery refuses. This is a sequence of file changes and can be interrupted.

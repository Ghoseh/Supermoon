# Moving to 1.3.0

Close NMS and wait for Steam updates to finish. Back up the game settings, personal library, playlist.ini, Cache, State, logs, prior setup packages and recovery stores. Keep external music folders safe. Never copy DLLs over an existing installation.

**Previous automatic installation.** Run the old release's own Setup.cmd, choose Status and then Disable. Verify all four files below are absent, even if the old program reports an unsupported game. Keep all older records and tools intact. If recognized Disable is unavailable, stop and get help. Do not roll back an older build on 27085133.

**Previous manual installation.** Use the previous version's own manual removal check and retained preparation folder. Remove only verified files in the order below and confirm zero remain. Stop on unknown or modified files.

- `Binaries/bytebeat-playlist-experimental.enabled`
- `Binaries/winmm.dll`
- `Binaries/Supermoon/supermoon_playlist.dll`
- `GAMEDATA/MODS/Supermoon_MenuAudio_Test/audio/windows/init.bnk`

Now extract this release separately and use Setup.cmd Install. It uses an independent .Supermoon-Recovery-1.3.0 store and never imports or renames old records. Update only applies within this release. ManualSetup.cmd refuses automatic recovery stores. Do not delete any to make it run. Personal music, INI values and cache should stay in place.

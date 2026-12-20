# Supermoon v1.3.0 - No Man's Sky compatibility update

Supermoon now works with Steam build 27085133 on Windows x64 desktop.
Both test tracks played, the playlist advanced automatically and the game
soundtrack returned after teleporting during the desktop test.

## Updating

Close the game. If you used Setup.cmd, run the previous version's Setup.cmd
and choose **Disable**. For a manual installation, follow the previous
manual removal guide. Keep your Music folder, playlist.ini and recovery
folders. Follow [Updating](UPDATING.md) before running the new Setup.cmd.

## Playback

If travel interrupts a track, open personal ByteBeat and press Play again.
Game music can occasionally stay quieter after Stop. A cleanup hang was
reproduced in earlier isolated tests. The gain check can skip the optional
volume boost. Older processors may lack instructions used by this build.
See [Troubleshooting](TROUBLESHOOTING.md) and the [test notes](https://github.com/Ghoseh/Supermoon/blob/v1.3.0/docs/QUALIFICATION.md).

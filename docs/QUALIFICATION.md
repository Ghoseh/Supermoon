# Scope of testing for 1.3.0

The owner tested the exact DLL pair in build/recipe.json in one desktop session
on Windows x64, Steam build 27085133, on 20 December 2026. The owner heard
both WAVs, reported restoration after teleport and perceived no volume drop.
The test did not independently measure output levels or identify the winning
bank. See [release notes](RELEASE_NOTES.md) for playback details.

## Recorded results

- The static check matched the executable, 42 code signatures, four inline
  SDK signatures, eight gain signatures, six call targets, 500 relative fields
  and 22 file-backed pointers. Two runtime-initialized cells cannot be checked
  from the file. All five redirects were observed in the live session.
- The playback report covered about 389 seconds. It recorded two automatic
  advances, title and timing substitutions, 3,816,960 custom PCM frames and
  six 512-frame underruns. No adapter exceptions, adapter faults or failed
  tracks were recorded. Steam recorded exit code 0.
- Gain applied 2,162 times and rejected identity 12,758 times. One callback
  arrived late. The safeguard remains enabled. These counts do not measure
  how much time the listener heard a boost.
- A separate clean build matched both live DLLs. The final packaging revision
  changed setup versioning and recovery storage after that session. The
  runtime source, compiler flags and DLLs are identical. Installer tests used
  extracted ZIPs and disposable local inputs. All 34 installation and manual
  preparation checks passed on the GitHub package. Nexus automatic setup
  checks included partial recovery, rollback, rejection on an unsupported
  game, disable and preservation of old records and user data.
- Both Windows archives reproduced byte for byte. The channel-specific
  START_HERE.txt and its two integrity records are the only differences.

## Still open

M2 reproduced soundtrack restoration failures. H1 timed out during cleanup.
The historical RADAR resource observation remains unresolved. A successful
teleport and exit in one session do not close those findings. Do not claim
four-hour, endless-play or all-schedule coverage. No live MP3, broad CPU,
overlay, multiplayer or VR qualification is implied. The release CPU target
is documented in [build and provenance](BUILD_AND_PROVENANCE.md).

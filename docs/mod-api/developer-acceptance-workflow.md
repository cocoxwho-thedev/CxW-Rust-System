# Developer acceptance workflow

Use a disposable server folder and fresh homes when developing:

```sh
SCRATCH=$(mktemp -d)
export CXW_RUST_HOME="$SCRATCH/game" CXW_RUST_LAUNCHER_HOME="$SCRATCH/launcher"
export XDG_DATA_HOME="$SCRATCH/data" XDG_CONFIG_HOME="$SCRATCH/config"
export CXW_RUST_NO_AUDIO=1 CXW_RUST_LAUNCHER_NO_SELF_UPDATE=1
export CXW_RUST_LAUNCHER_TRASH="$SCRATCH/trash"
export CXW_RUST_LAUNCHER_CLIPBOARD="$SCRATCH/clipboard"
export CXW_RUST_LAUNCHER_DESKTOP="$SCRATCH/desktop"
```

Install and prepare the base release in that scratch launcher home first, then test your own licensed bundle:

1. `cxw-rust-launcher native-build bundle/ --server-output $ENGINE --version TAG --trust-native-code` (scratch homes,
   `CXW_RUST_NO_AUDIO=1`, `CXW_RUST_LAUNCHER_NO_SELF_UPDATE=1`).
2. `cxw-rust-server --dir SERVER config set engine.path=$ENGINE/cxw-rust-engine`; `cxw-rust-server --dir SERVER run`.
3. Join with the same mod's client half where the hook needs one; test lifecycle, tick, command and net hooks.
4. Headless compatibility: the mod's server code must not require an audio device; run the server audio-free (`CXW_RUST_NO_AUDIO=1`).

# CxW Rust System

**CxW Rust System** is CoCo X Who?'s native Rust game system: Minecraft: Java
Edition 26.3 rewritten from scratch in Rust — one native program for Windows,
Linux, and macOS with **no JVM and no Java runtime**. It is built from the
CxW Rust System source tree (the Ely.by-enabled CxW Rust System distribution), rebranded
end-to-end in source as CxW Rust System: binary names, window title,
title-screen watermark, boot text, log prefixes, user-agent, resource folders
(`.local/cxw-rust-system`), and environment variables (`CXW_RESOURCES`,
`CXW_SERVER_JAR`, `CXW_MINECRAFT_DIR`, with the old names still accepted).

CxW Rust System ships in two forms, from this single source tree:

1. **Standalone** — build/run the `CxW-Rust-System` executable on its own
   (this repository's releases), with `CxW-Rust-System-Prepare` preparing
   resources locally from your own Minecraft: Java Edition 26.3 copy.
2. **Embedded in [CxW Launcher](https://github.com/cocoxwho-thedev/CxW-Launcher)** —
   the same binaries are bundled natively inside every CxW Launcher desktop
   package (this repository is referenced there as the `rust-edition/`
   submodule) and launched from the launcher's CxW Rust System page, with your
   Ely.by/Microsoft/offline account handed over through the session-file
   Launch API.

> CxW Rust System is an independent community project. It is not an official
> Minecraft product and is not affiliated with Mojang or Microsoft. It ships
> no Minecraft files: you must own Minecraft: Java Edition 26.3 (played at
> least once) — resources are prepared locally from your copy.

## Build

Requirements: a stable Rust toolchain (see `rust-version` in the root
`Cargo.toml`). The upstream `.cargo/config.toml` enables rustc's parallel
front end (`-Zthreads=8` via `RUSTC_BOOTSTRAP=1`) for faster rebuilds of the
large client crates.

```sh
# Client + prepare tool
cargo build --locked --release -p cxw-rust-game --bin CxW-Rust-System -p cxw-rust-prepare --bin CxW-Rust-System-Prepare

# Run the preparing step, then the game (Windows: add .exe)
./target/release/CxW-Rust-System-Prepare --prepare \
  --server-jar <path-to-26.3-server.jar> \
  --minecraft-dir <your .minecraft dir> \
  --root <your CxW Rust System folder>
./target/release/CxW-Rust-System --resources <root>/.local/cxw-rust-system/26.3
```

The prepare tool needs `research-lock.json` beside the prepare binary (it is
shipped next to it in every package) and Java 25 available (`JAVA_HOME` or on
`PATH`) for the vanilla exporters. Inside CxW Launcher all of this is handled
for you on first Play.

The CxW Rust System GUI launcher (`launcher/`) is intentionally **not** part of
this repository: CxW Launcher replaces it as the native launcher around this
engine.

## Repository layout

The Rust workspace keeps the upstream crate layout (`crates/cxw-rust-*`
package names are internal identifiers; the shipped binaries and all
user-visible text are CxW Rust System). Highlights:

- `crates/cxw-rust-game` — builds the `CxW-Rust-System` binary.
- `crates/cxw-rust-prepare` — builds `CxW-Rust-System-Prepare` (resource
  preparation from your own 26.3 copy, `--check`, exporter compilation).
- `crates/cxw-rust-client*` / `cxw-rust-client-render` — the game client,
  renderer, and auth (including Ely.by session support).
- `research-lock.json` — pinned 26.3 artifacts (hashes) used by the prepare
  step; ship a copy beside `CxW-Rust-System-Prepare`.

## Attribution & license

Based on **CxW Rust System** ([kkerneldev/CxW Rust System](https://github.com/kkerneldev/CxW Rust System)),
the Ely.by-enabled distribution of **CxW Rust System**
([cocoxwho-thedev/CxW-Rust-System](https://github.com/cocoxwho-thedev/CxW-Rust-System)) — Minecraft:
Java Edition 26.3 rewritten from scratch in Rust. Used and modified under the
**GNU LGPL-3.0**; see [`LICENSE`](LICENSE), [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md),
and [`NOTICE`](NOTICE). Ely.by login support is retained from CxW Rust System.

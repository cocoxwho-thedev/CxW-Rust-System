# Nix and NixOS

The repository is a flake (`flake.nix`, and the game's packages in `nix/`). It builds CxW Rust System from source with nixpkgs'
`rustPlatform` and holds none of Mojang's files: the game files still come from `cxw-rust-prepare` and your own
copy of Minecraft 26.3, as everywhere else ([hosting.md](hosting.md), step 2).

| Package | What | Systems |
|---|---|---|
| `cxw-rust-server` | `cxw-rust-server`, with `cxw-rust-engine` (the game without sound or controllers) beside it | Linux, macOS (Apple Silicon) |
| `cxw-rust-engine` | The server build of the game alone | Linux, macOS |
| `cxw-rust-prepare` | `cxw-rust-prepare`, with a JDK 25 for the exporters it compiles | Linux, macOS |
| `cxw-rust-client` | The game and `cxw-rust-ctl` | Linux, macOS |
| `cxw-rust-launcher` | The launcher in an FHS environment (it builds native mods with Cargo) | Linux |

```sh
nix run github:cocoxwho-thedev/CxW-Rust-System#cxw-rust-server -- --version
nix profile install github:cocoxwho-thedev/CxW-Rust-System#cxw-rust-server
```

`overlays.default` adds them to `pkgs`; on Linux, `nix develop` gives the build environment of the workspace.

## Preparing the game files

`cxw-rust-prepare` works in a writable folder (its pinned hashes, the exporters' sources, scratch files). The
Nix wrapper copies one to `$CXW_RUST_PREPARE_ROOT`, by default `~/.local/share/cxw-rust-nix/prepare`, unless you
pass `--root`. Write the files where you want them with `--output`:

```sh
cxw-rust-prepare --prepare --server-jar ~/Downloads/server.jar --output ~/cxw_rust/26.3
```

## A server on NixOS: `services.cxw-rust-server`

```nix
{
  inputs.cxw_rust.url = "github:cocoxwho-thedev/CxW-Rust-System";

  outputs = { nixpkgs, cxw_rust, ... }: {
    nixosConfigurations.box = nixpkgs.lib.nixosSystem {
      system = "x86_64-linux";
      modules = [
        cxw_rust.nixosModules.cxw-rust-server
        {
          services.cxw-rust-server = {
            enable = true;
            eula = true;                      # you agree to https://aka.ms/MinecraftEULA
            openFirewall = true;              # port 25565 by default
            resources = "/srv/cxw_rust/26.3";  # the folder cxw-rust-prepare wrote, copied here
            init = { world = "survival"; players = [ "Alex" ]; op = "Alex"; };
            settings = { "world.difficulty" = "hard"; "server.max_players" = 10; };
          };
        }
      ];
    };
  };
}
```

- The server folder is `/var/lib/cxw-rust-server` (`dataDir`), owned by the `cxw-rust-server` user. The first
  start writes `server.toml` from `init`, as `cxw-rust-server init` would. Every start then sets `port`,
  `resources` and `settings` with `cxw-rust-server config set`, which checks them and keeps the rest of the
  file: the settings you don't name stay yours to edit.
- Give paths as strings, not Nix paths: a Nix path would copy the game files into the world-readable store.
- The service runs `cxw-rust-server run` and stops it with SIGTERM, which saves the world first. Manage it as
  that user: `sudo -u cxw-rust-server cxw-rust-server --dir /var/lib/cxw-rust-server status` (or `cmd`, `logs`,
  `backup`...).
- Nix decides the release: the update check is off (`CXW_RUST_NO_UPDATE_CHECK=1`) and `cxw-rust-server update`
  refuses, since this isn't an install.sh install.
- The unit is hardened (read-only system, no home folders, no capabilities, its own `/tmp` and devices). A
  `resources` folder under `/home` isn't visible to it: keep it elsewhere, such as `/srv`.

### Preparing on the server

Instead of `resources`, `prepare` runs `cxw-rust-prepare` before the server starts, from files you put on the
machine yourself: the 26.3 `server.jar` and a copy of the official launcher's game folder with 26.3 played
once (`versions/26.3`, `libraries`, `assets`), readable by the `cxw-rust-server` user.

```nix
services.cxw-rust-server.prepare = {
  enable = true;
  serverJar = "/srv/cxw_rust/server.jar";
  minecraftDir = "/srv/cxw_rust/minecraft";
};
```

It writes `/var/lib/cxw-rust-server/game-files`, and runs again only when the `cxw-rust-prepare` package or
those paths change. The `cxw-rust-server-prepare` unit has no network at all: nothing is ever downloaded.

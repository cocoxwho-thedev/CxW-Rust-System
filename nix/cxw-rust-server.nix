# cxw-rust-server: server.toml, the CLI and the supervisor. It finds the game beside itself, so the
# engine is linked into the same bin/ (crates/cxw-rust-server/src/engine.rs `program_in`).
{
  lib,
  rustPlatform,
  pkg-config,
  callPackage,
  cxw-rust-engine,
  version,
}:
rustPlatform.buildRustPackage {
  pname = "cxw-rust-server";
  inherit version;
  src = callPackage ./source.nix { };
  cargoLock.lockFile = ../Cargo.lock;

  cargoBuildFlags = [
    "--package=cxw-rust-server"
    "--bin=cxw-rust-server"
  ];

  nativeBuildInputs = [ pkg-config ];

  doCheck = false;

  postInstall = ''
    ln -s ${lib.getExe cxw-rust-engine} $out/bin/cxw-rust-engine
  '';

  passthru.engine = cxw-rust-engine;

  meta = {
    description = "Host a Minecraft: Java Edition 26.3 server with CxW Rust System, the game rewritten in Rust";
    longDescription = ''
      Holds none of Mojang's files: the server reads the game files you prepare from your own copy of
      Minecraft 26.3 with cxw-rust-prepare (docs/hosting.md).
    '';
    homepage = "https://cxw-rust.dev";
    license = lib.licenses.lgpl3Plus;
    mainProgram = "cxw-rust-server";
    platforms = lib.platforms.linux ++ lib.platforms.darwin;
  };
}

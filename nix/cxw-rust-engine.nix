# The server build of the game (`cxw-rust-client --no-default-features`): the game without sound,
# controllers or CxW Rust System's online extras, so it links neither ALSA nor udev. cxw-rust-server runs it
# headless as `cxw-rust-engine` (docs/hosting.md, packaging/server/Dockerfile).
{
  lib,
  rustPlatform,
  pkg-config,
  callPackage,
  version,
}:
rustPlatform.buildRustPackage {
  pname = "cxw-rust-engine";
  inherit version;
  src = callPackage ./source.nix { };
  cargoLock.lockFile = ../Cargo.lock;

  cargoBuildFlags = [
    "--package=cxw-rust-client"
    "--bin=cxw-rust-client"
  ];
  buildNoDefaultFeatures = true;

  nativeBuildInputs = [ pkg-config ];

  # The game's tests read the prepared vanilla files in .local/, which a build never has.
  doCheck = false;

  postInstall = ''
    mv $out/bin/cxw-rust-client $out/bin/cxw-rust-engine
  '';

  meta = {
    description = "CxW Rust System's headless game engine, run by cxw-rust-server";
    homepage = "https://cxw-rust.dev";
    license = lib.licenses.lgpl3Plus;
    mainProgram = "cxw-rust-engine";
    platforms = lib.platforms.linux ++ lib.platforms.darwin;
  };
}

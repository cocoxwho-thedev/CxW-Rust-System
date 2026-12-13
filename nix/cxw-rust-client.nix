# The game (cxw-rust-client, with sound, controllers and CxW Rust System's extras) and cxw-rust-ctl, the tool
# that drives it (docs/agent-control.md). Start it with `cxw-rust-client --resources DIR`, DIR being
# what cxw-rust-prepare wrote.
{
  lib,
  stdenv,
  rustPlatform,
  pkg-config,
  callPackage,
  alsa-lib,
  udev,
  vulkan-loader,
  wayland,
  libxkbcommon,
  libx11,
  libxcursor,
  libxi,
  libxrandr,
  libxcb,
  version,
}:
let
  # wgpu and winit open these with dlopen, so the linker never records them.
  dlopened = [
    vulkan-loader
    wayland
    libxkbcommon
    libx11
    libxcursor
    libxi
    libxrandr
    libxcb
  ];
in
rustPlatform.buildRustPackage {
  pname = "cxw-rust-client";
  inherit version;
  src = callPackage ./source.nix { };
  cargoLock.lockFile = ../Cargo.lock;

  cargoBuildFlags = [
    "--package=cxw-rust-client"
    "--bin=cxw-rust-client"
    "--package=cxw-rust-client-lib"
    "--bin=cxw-rust-ctl"
  ];

  nativeBuildInputs = [ pkg-config ];
  buildInputs = lib.optionals stdenv.hostPlatform.isLinux [
    alsa-lib
    udev
  ];

  doCheck = false;

  postFixup = lib.optionalString stdenv.hostPlatform.isLinux ''
    patchelf --add-rpath ${lib.makeLibraryPath dlopened} $out/bin/cxw-rust-client
  '';

  meta = {
    description = "CxW Rust System, Minecraft: Java Edition 26.3 rewritten in Rust, and cxw-rust-ctl";
    homepage = "https://cxw-rust.dev";
    license = lib.licenses.lgpl3Plus;
    mainProgram = "cxw-rust-client";
    platforms = lib.platforms.linux ++ lib.platforms.darwin;
  };
}

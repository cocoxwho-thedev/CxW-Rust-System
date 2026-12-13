# cxw-rust-prepare: builds the game files CxW Rust System reads from the player's own Minecraft 26.3 and the
# server jar they downloaded themselves. Nothing of Mojang's is fetched or packaged here.
#
# It works in a "root": research-lock.json (the pinned jars' hashes), the exporters' Java sources it
# compiles against those jars, and a writable .local/ for its scratch files. The store is read-only, so
# the package keeps that root in share/cxw_rust/prepare and bin/cxw-rust-prepare (cxw-rust-prepare.sh)
# copies it somewhere writable unless --root is given. The exporters need a JDK of the pinned Java
# version (25): the default JAVA_HOME.
{
  lib,
  stdenv,
  rustPlatform,
  callPackage,
  coreutils,
  jdk25_headless,
  version,
}:
rustPlatform.buildRustPackage {
  pname = "cxw-rust-prepare";
  inherit version;
  src = callPackage ./source.nix { };
  cargoLock.lockFile = ../Cargo.lock;

  cargoBuildFlags = [
    "--package=cxw-rust-prepare"
    "--bin=cxw-rust-prepare"
  ];

  doCheck = false;

  postInstall = ''
    root=$out/share/cxw_rust/prepare
    install -Dm444 research-lock.json -t $root
    install -Dm444 crates/cxw-rust-prepare/src/exporters.rs -t $root/crates/cxw-rust-prepare/src
    mkdir -p $root/mods/cxw-rust-system/src/test
    cp -r mods/cxw-rust-system/src/test/java $root/mods/cxw-rust-system/src/test/

    mkdir -p $out/libexec
    mv $out/bin/cxw-rust-prepare $out/libexec/cxw-rust-prepare
    substitute ${./cxw-rust-prepare.sh} $out/bin/cxw-rust-prepare \
      --subst-var out \
      --subst-var-by shell ${stdenv.shell} \
      --subst-var-by coreutils ${coreutils} \
      --subst-var-by java ${jdk25_headless}
    chmod +x $out/bin/cxw-rust-prepare
  '';

  passthru.java = jdk25_headless;

  meta = {
    description = "Prepare CxW Rust System's game files from your own copy of Minecraft: Java Edition 26.3";
    homepage = "https://cxw-rust.dev";
    license = lib.licenses.lgpl3Plus;
    mainProgram = "cxw-rust-prepare";
    platforms = lib.platforms.linux ++ lib.platforms.darwin;
  };
}

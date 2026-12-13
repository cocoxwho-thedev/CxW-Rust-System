#!/usr/bin/env python3
"""Package a built cxw-rust-client with its prepared resources into a private
tarball for one of your own Linux or macOS machines. The resources are Mojang
assets: keep the archive in ignored .local/ and never publish or commit it.

    cargo build --release -p cxw-rust-game -p cxw-rust-client-lib --bins
    python3 tools/package_native_client.py
"""
import argparse
import hashlib
import io
import json
import platform
import subprocess
import tarfile
from pathlib import Path

try:
    from . import lab
except ImportError:
    import lab

ROOT = Path(__file__).resolve().parent.parent
LOCAL = ROOT / '.local'
# Inputs of the exporters, not read by the game at runtime.
SKIP = {'classes', 'client-classes', 'export.log', 'model-state-export.log'}

LAUNCHER = r'''#!/bin/sh
# Starts CxW Rust System. Saves and options.txt live in $CXW_RUST_HOME
# (default ~/.local/share/cxw_rust), so unpacking an update keeps them.
here=$(cd "$(dirname "$0")" && pwd)
if [ "$1" = "--install" ]; then
    apps="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
    mkdir -p "$apps"
    cat > "$apps/cxw_rust.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=CxW Rust System
Comment=Minecraft Java Edition @MINECRAFT@ in Rust
Exec="$here/cxw_rust.sh"
Icon=$here/cxw_rust.png
Terminal=false
Categories=Game;
EOF
    echo "Added CxW Rust System to the application menu ($apps/cxw_rust.desktop)"
    exit 0
fi
home="${CXW_RUST_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/cxw_rust}"
mkdir -p "$home"
cd "$home" || exit 1
exec "$here/cxw-rust-client" "$@"
'''

README = '''CxW Rust System {version} ({commit}) for {platform}

Run ./cxw_rust.sh (add --help for options, e.g. --render-distance 24 or --creative).
./cxw_rust.sh --install adds CxW Rust System to the application menu.

Saves and options.txt are kept in ~/.local/share/cxw_rust (override with CXW_RUST_HOME).
Esc pauses and releases the mouse; F3 shows the debug screen.

The resources folder contains Mojang's game assets for personal use only;
do not redistribute this archive.
'''


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()


def add_bytes(tar, name, data, mode=0o644):
    info = tarfile.TarInfo(name)
    info.size = len(data)
    info.mode = mode
    tar.addfile(info, io.BytesIO(data))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--binary', type=Path, help='built cxw-rust-client (default: cargo release target)')
    parser.add_argument('--resources', type=Path, default=lab.RESOURCES)
    parser.add_argument('--out', type=Path, default=LOCAL / 'dist')
    args = parser.parse_args()

    if args.binary is None:
        metadata = json.loads(subprocess.run(
            ['cargo', 'metadata', '--format-version', '1', '--no-deps'],
            cwd=ROOT, check=True, capture_output=True, text=True).stdout)
        args.binary = Path(metadata['target_directory']) / 'release/cxw-rust-client'
    if not args.binary.is_file():
        raise SystemExit(f'missing {args.binary}: run cargo build --release -p cxw-rust-game')
    if not (args.resources / 'cxw-rust-resources.json').is_file():
        raise SystemExit(f'missing prepared resources in {args.resources}: run cxw-rust-prepare --prepare (cargo run --release -p cxw-rust-prepare -- --prepare)')
    if not (args.resources / 'assets/minecraft/sounds.json').is_file():
        print('warning: no sound assets; run cargo run -p cxw-rust-prepare -- sounds for audio')

    system = {'Linux': 'linux', 'Darwin': 'macos'}.get(platform.system())
    if system is None:
        raise SystemExit(f'unsupported platform {platform.system()}: CxW Rust System targets Linux and macOS')
    machine = {'AMD64': 'x86_64', 'arm64': 'aarch64'}.get(platform.machine(), platform.machine())
    plat = f'{system}-{machine}'
    commit = git('rev-parse', '--short', 'HEAD') + ('-dirty' if git('status', '--porcelain', '--untracked-files=no') else '')
    version = '0.1.0'
    name = f'cxw-rust-{version}-{commit}-{plat}'

    args.out.mkdir(parents=True, exist_ok=True)
    archive = args.out / f'{name}.tar.gz'
    with tarfile.open(archive, 'w:gz', compresslevel=1) as tar:
        tar.add(args.binary, 'cxw_rust/cxw-rust-client')
        tar.add(ROOT / 'LICENSE', 'cxw_rust/LICENSE')
        tar.add(ROOT / 'LICENSES', 'cxw_rust/LICENSES')  # the GPL text the LGPL needs beside it (section 4b)
        tar.add(ROOT / 'THIRD_PARTY_NOTICES.md', 'cxw_rust/THIRD_PARTY_NOTICES.md')
        ctl = lab.binary(args.binary.parent, 'cxw-rust-ctl')  # built with --bins: scripts and agents play through it
        if ctl.is_file():
            tar.add(ctl, 'cxw_rust/cxw-rust-ctl')
        add_bytes(tar, 'cxw_rust/cxw_rust.sh', LAUNCHER.replace('@MINECRAFT@', lab.VERSION).encode(), 0o755)
        tar.add(ROOT / 'docs/media/icon-256.png', 'cxw_rust/cxw_rust.png')
        add_bytes(tar, 'cxw_rust/README.txt', README.format(version=version, commit=commit, platform=plat).encode())
        for path in sorted(args.resources.iterdir()):
            if path.name not in SKIP:
                tar.add(path, f'cxw_rust/resources/{path.name}')

    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (args.out / f'{archive.name}.sha256').write_text(f'{digest}  {archive.name}\n')
    print(f'{archive} ({archive.stat().st_size / 1e6:.0f} MB)\nsha256 {digest}')


if __name__ == '__main__':
    main()

"""The one Cargo selection the harnesses build their fast-profile programs with.

Cargo settles the features of shared dependencies over every package a command selects, so cxw-rust-client built
under two selections is compiled twice, and the parity prebuild (tools/parity.py, prebuild_commands) makes one Cargo
run per selection. Every harness that builds cxw-rust-client, cxw-rust-ctl, cxw-rust-server, cxw-rust-official or
cxw-rust-relay in the fast profile goes through `command`, naming only the programs it runs. Examples stay in Cargo
runs of their own: building one turns on cxw-rust-client-lib's dev-dependencies, which compile test-only code into the
game.
"""

PACKAGES = ('cxw-rust-game', 'cxw-rust-client-lib', 'cxw-rust-server', 'cxw-rust-official', 'cxw-rust-relay')


def command(*programs):
    """`cargo build` of these programs in the fast profile, with the shared selection."""
    return ['cargo', 'build', '--locked', '--profile', 'fast', *(part for package in PACKAGES for part in ('-p', package)),
            *(part for program in programs for part in ('--bin', program))]

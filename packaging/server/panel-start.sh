#!/bin/sh
# Starts cxw-rust-server in the server folder of a hosting panel (the Pterodactyl egg; docs/hosting.md).
# The program sits in ./cxw_rust/, the prepared game files in ./resources/. The first start writes server.toml
# from the panel's CXW_RUST_* variables (cxw-rust-server init: CXW_RUST_EULA, WORLD, SEED, WHITELIST, PLAYERS, OP,
# ONLINE); the port always follows the panel's allocation (SERVER_PORT).
cd "$(dirname "$0")" || exit 1
if [ ! -f server.toml ]; then
  ./cxw_rust/cxw-rust-server init --yes --port "${SERVER_PORT:-25565}" || exit 1
fi
sed -i "s/^port = .*/port = ${SERVER_PORT:-25565}/" server.toml
exec ./cxw_rust/cxw-rust-server run

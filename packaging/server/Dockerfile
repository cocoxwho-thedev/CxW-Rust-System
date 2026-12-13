# cxw-rust-server in a container (docs/server.md, section 3). Build context: the repository root:
#   docker build -f packaging/server/Dockerfile -t cxw-rust-server .
#
# The image holds none of Minecraft's files. Prepare them on the host from your own Minecraft 26.3
# (cxw-rust-prepare --prepare, see packaging/PLAY.txt) and mount the folder it writes, read-only:
#   docker run -d --name cxw_rust -p 25565:25565 --stop-timeout 180 \
#     -v cxw-rust-data:/data \
#     -v /path/to/.local/cxw-rust-system/26.3:/opt/cxw_rust/.local/cxw-rust-system/26.3:ro \
#     -e CXW_RUST_EULA=true -e CXW_RUST_WHITELIST=true -e CXW_RUST_PLAYERS=Alex,Steve -e CXW_RUST_OP=Alex \
#     cxw-rust-server
#
# CXW_RUST_EULA=true accepts the Minecraft EULA (https://aka.ms/MinecraftEULA) for this server. The first
# start writes /data/server.toml from CXW_RUST_* (EULA, WORLD, SEED, PORT, WHITELIST, PLAYERS, OP); later
# starts use the file. Manage it with `docker exec cxw_rust cxw-rust-server status|cmd|backup|logs ...`.
FROM rust:1-slim-bookworm AS build
WORKDIR /src
COPY . .
# Optional override for builds from a gitless source archive; git clones resolve HEAD from .git.
ARG CXW_RUST_GAME_BUILD_ID
# The server build of the game (no sound, no controllers: it needs neither ALSA nor udev) as cxw-rust-engine.
RUN cargo build --release --locked -p cxw-rust-game --no-default-features --bin cxw-rust-system \
    && cargo build --release --locked -p cxw-rust-server --bin cxw-rust-server \
    && mkdir /out && cp target/release/cxw-rust-system /out/cxw-rust-engine && cp target/release/cxw-rust-server /out/

FROM debian:bookworm-slim
RUN useradd --system --home-dir /data --shell /usr/sbin/nologin cxw_rust \
    && mkdir -p /data /opt/cxw_rust/.local/cxw-rust-system \
    && chown cxw_rust:cxw_rust /data
COPY --from=build /out/ /opt/cxw_rust/
ENV PATH=/opt/cxw_rust:$PATH \
    CXW_RUST_NO_AUDIO=1
WORKDIR /data
VOLUME /data
EXPOSE 25565
USER cxw_rust
# SIGTERM makes cxw-rust-server stop the game cleanly (it saves first): give it --stop-timeout 180.
CMD ["sh", "-c", "test -f server.toml || cxw-rust-server init --yes || exit 1; exec cxw-rust-server run"]

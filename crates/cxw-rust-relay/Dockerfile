# The Play with friends relay, for anyone to run (docs/play-with-friends.md, "Running your own relay").
# Build context: the repository root (the workspace's manifests and lockfile):
#   docker build -f crates/cxw-rust-relay/Dockerfile -t cxw-rust-relay .
FROM rust:1-slim-bookworm AS build
WORKDIR /src
COPY . .
RUN cargo build --release --locked -p cxw-rust-relay \
    && cp target/release/cxw-rust-relay /cxw-rust-relay

FROM debian:bookworm-slim
COPY --from=build /cxw-rust-relay /usr/local/bin/cxw-rust-relay
ENV PORT=7000
EXPOSE 7000
USER nobody
CMD ["cxw-rust-relay"]

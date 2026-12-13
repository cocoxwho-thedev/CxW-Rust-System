# Built from the repository root: docker build -f crates/cxw-rust-telemetry-server/Dockerfile .
FROM rust:1-slim AS build
WORKDIR /src
# The root manifest only for the shared crate's workspace settings (edition, lints).
COPY Cargo.toml Cargo.toml
# Every crate the server's Cargo.lock builds from a path (tests/test_service_images.py checks the list).
COPY crates/cxw-rust-addresses crates/cxw-rust-addresses
COPY crates/cxw-rust-bench crates/cxw-rust-bench
COPY crates/cxw-rust-core crates/cxw-rust-core
COPY crates/cxw-rust-guest-stack crates/cxw-rust-guest-stack
COPY crates/cxw-rust-hooks crates/cxw-rust-hooks
COPY crates/cxw-rust-perf-format crates/cxw-rust-perf-format
COPY crates/cxw-rust-platform crates/cxw-rust-platform
COPY crates/cxw-rust-system crates/cxw-rust-system
COPY crates/cxw-rust-telemetry crates/cxw-rust-telemetry
COPY crates/cxw-rust-telemetry-server crates/cxw-rust-telemetry-server
RUN cargo build --release --locked --manifest-path crates/cxw-rust-telemetry-server/Cargo.toml

FROM debian:stable-slim
COPY --from=build /src/crates/cxw-rust-telemetry-server/target/release/cxw-rust-telemetry-server /usr/local/bin/
# Behind Cloudflare (README "Hosting"): its edge sets CF-Connecting-IP to the client's address.
ENV CXW_RUST_TELEMETRY_DB=/data/telemetry.sqlite3 CXW_RUST_TELEMETRY_TRUST_PROXY=1 \
    CXW_RUST_TELEMETRY_CLIENT_IP_HEADER=cf-connecting-ip
CMD ["cxw-rust-telemetry-server"]

//! The official game executable (docs/layers.md, "How a CxW Rust System crate plugs in").
#![forbid(unsafe_code)]

/// The game identity marker for launcher imports, retained by `main`.
static GAME_IDENTITY: [u8; cxw_rust_game::GAME_IDENTITY.len()] = cxw_rust_game::GAME_IDENTITY;

fn main() {
    cxw_rust_game::run_main(|| {
        std::hint::black_box(&GAME_IDENTITY);
        cxw_rust_official::register();
        cxw_rust_game::main();
    });
}

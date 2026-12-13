//! Gives the Windows executable CxW Rust System's icon and its stack, as cxw-rust-client's
//! (`packaging/windows/exe.rs`).
#[path = "../../packaging/windows/exe.rs"]
mod windows_exe;

fn main() {
    windows_exe::resources("cxw-rust-official");
}

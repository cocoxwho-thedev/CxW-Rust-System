//! Thin executable for the shared server CLI and supervisor library.
fn main() -> std::process::ExitCode {
    cxw_rust_platform::run_main(cxw_rust_server::main)
}

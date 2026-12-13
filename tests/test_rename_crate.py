"""Crate renames must not rename player data paths or the separate registry repo."""
from contextlib import redirect_stdout
import importlib.util
import io
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("rename_crate", Path(__file__).resolve().parents[1] / "tools/rename_crate.py")
rename = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rename)


class RenameCrateTests(unittest.TestCase):
    def test_manifest_and_crate_paths_change_without_touching_player_paths(self):
        source = '''[package]
name = "cxw-rust-mods"
[dependencies]
cxw-rust-mods = { path = "../cxw-rust-mods" }
[dev-dependencies.cxw-rust-mods]
path = "../crates/cxw-rust-mods"
# Put files in cxw-rust-mods/ and enable them in cxw-rust-mods.txt.
'''
        expected = '''[package]
name = "cxw-rust-mod-package"
[dependencies]
cxw-rust-mod-package = { path = "../cxw-rust-mod-package" }
[dev-dependencies.cxw-rust-mod-package]
path = "../crates/cxw-rust-mod-package"
# Put files in cxw-rust-mods/ and enable them in cxw-rust-mods.txt.
'''
        self.assertEqual(rename.rewrite("crates/cxw-rust-mods/Cargo.toml", source), expected)
        self.assertEqual(rename.destination("crates/cxw-rust-mods/tests/file.hmod"),
                         "crates/cxw-rust-mod-package/tests/file.hmod")
        self.assertEqual(rename.destination("crates/cxw-rust-mods-other/src/lib.rs"),
                         "crates/cxw-rust-mods-other/src/lib.rs")
        self.assertEqual(rename.rewrite("crates/cxw-rust-mod-registry/tests/submit.rs", '../cxw-rust-mods/tests/index'),
                         '../cxw-rust-mod-package/tests/index')

    def test_rust_library_identifiers_and_link_arguments_change(self):
        source = '''use cxw_rust_mods::{Content, Side};
mod cxw_rust_mods { fn fixture() {} }
let link = "cxw_rust_mods={}";
let module = cxw_rust_mods::Package;
fn cxw_rust_mods_test_name() {}
let folder = "cxw-rust-mods";
let registry = "https://github.com/cocoxwho-thedev/CxW-Rust-System";
'''
        expected = '''use cxw_rust_mod_package::{Content, Side};
mod cxw_rust_mod_package { fn fixture() {} }
let link = "cxw_rust_mod_package={}";
let module = cxw_rust_mod_package::Package;
fn cxw_rust_mods_test_name() {}
let folder = "cxw-rust-mods";
let registry = "https://github.com/cocoxwho-thedev/CxW-Rust-System";
'''
        self.assertEqual(rename.rewrite("launcher/src/native_mods/prebuilt.rs", source), expected)

    def test_generated_manifest_packages_do_not_rename_player_or_negative_strings(self):
        source = '''for name in [
    "cxw-rust-mods",
] { let dependency = path_dep(&format!("../{name}")); }
let folder = "cxw-rust-mods";
assert!(!dependencies.contains_key("cxw-rust-mods"));
'''
        expected = '''for name in [
    "cxw-rust-mod-package",
] { let dependency = path_dep(&format!("../{name}")); }
let folder = "cxw-rust-mods";
assert!(!dependencies.contains_key("cxw-rust-mods"));
'''
        self.assertEqual(rename.rewrite("launcher/src/native_mods/api.rs", source), expected)
        self.assertEqual(rename.rewrite("launcher/src/export.rs", source), source)

    @unittest.skipUnless(shutil.which("rustfmt"), "requires rustfmt")
    def test_verify_rejects_an_unchanged_file_that_still_needs_the_mapping(self):
        with TemporaryDirectory() as directory, patch.object(rename, "ROOT", Path(directory)):
            crate = rename.ROOT / rename.OLD_PATH
            crate.mkdir(parents=True)
            (crate / "Cargo.toml").write_text('[package]\nname = "cxw-rust-mods"\n')
            consumer = rename.ROOT / "consumer.rs"
            consumer.write_text("use cxw_rust_mods::Manifest;\n")
            rename.run("git", "init", "-q")
            rename.run("git", "add", "--", rename.OLD_PATH, "consumer.rs")
            rename.run("git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                       "commit", "-qm", "Baseline")
            rename.run("git", "mv", rename.OLD_PATH, rename.NEW_PATH)
            (rename.ROOT / rename.NEW_PATH / "Cargo.toml").write_text(
                '[package]\nname = "cxw-rust-mod-package"\n', newline="\n")
            with self.assertRaisesRegex(AssertionError, "unexpected content change: consumer.rs"):
                rename.verify("HEAD")
            consumer.write_text("use cxw_rust_mod_package::Manifest;\n", newline="\n")
            with redirect_stdout(io.StringIO()):
                rename.verify("HEAD")

    def test_book_filters_and_translations_obey_the_boundary(self):
        source = '{{#include ../../crates/cxw-rust-mods/src/lib.rs}}\n(crates/cxw-rust-mods)\ncrates/cxw-rust-mods/**\n'
        expected = '{{#include ../../crates/cxw-rust-mod-package/src/lib.rs}}\n(crates/cxw-rust-mod-package)\ncrates/cxw-rust-mod-package/**\n'
        self.assertEqual(rename.rewrite("docs/modding/src/reference.md", source), expected)
        translation = '{"native.mods": "In cxw-rust-mods; internal type cxw_rust_mods::Package"}'
        self.assertEqual(rename.rewrite("crates/cxw-rust-client/assets/cxw/lang/en_us.json", translation), translation)
        self.assertEqual(rename.rewrite("roadmap/roadmap.toml", 'dev = "cxw-rust-mods/native/"'),
                         'dev = "cxw-rust-mods/native/"')


if __name__ == "__main__":
    unittest.main()

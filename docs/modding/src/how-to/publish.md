# Publishing your mod

CxW Rust System's registry lists mods, modpacks, resource packs and shader packs made for CxW Rust System. Players find them at
[cxw-rust.dev/mods](https://cxw-rust.dev/mods) and in the launcher. Each file is checked before installation.

1. Run `cargo cxw-rust-mod check target/cxw-rust-mod/<id>.hmod` on your package and put its source in a public repository under a suitable licence.
2. Attach the file to a GitHub release of that repository and open a pull request on [cocoxwho-thedev/CxW-Rust-System](https://github.com/cocoxwho-thedev/CxW-Rust-System) that adds your page and version record, as its README's [Publishing without the form](https://github.com/cocoxwho-thedev/CxW-Rust-System#publishing-without-the-form) describes. A maintainer reviews it and stages the file. The form at [cxw-rust.dev/mods/submit](https://cxw-rust.dev/mods/submit) can't take `.hmod` files made with this SDK yet.
3. Publish each new version the same way, with a new `[[versions]]` record. Published versions are pinned and never replaced: submit a new version instead.

Submit explicit version files; the registry refuses entries that follow repositories. The full rules are in [the registry index](../reference/registry-index.md).

Once it is published, its page and its card in the launcher show its rating: players signed in with GitHub on its
page give it 1 to 5 stars, one rating per account, which they can change. Its owners can't rate it, and nobody sees
who rated.

## Integrity and signing

- **Integrity.** Every download is checked against the SHA-256 the index lists before the file reaches the game
  folder.
- **Signing.** Authors sign files with an Ed25519 key (minisign format: a `.minisig` beside the file); the index pins
  each project's public key, so an update signed by another key is refused. Unsigned local files stay allowed, with an
  "unsigned" mark.
- **Takedowns.** A file the registry takes down (`revoked.toml`) is refused by the launcher and turned off where
  installed.

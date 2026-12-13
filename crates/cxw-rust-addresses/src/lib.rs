//! Every built-in address of an outside service vanilla doesn't contact, in one place
//! (docs/layers.md#built-in-addresses). `tools/check_addresses.py` keeps new ones from going
//! anywhere else.
//!
//! This is a CxW Rust System-layer crate: the engine and the platform never depend on it. Platform code
//! that talks to a service gets the address passed in from a CxW Rust System crate.

/// CxW Rust System's official survival server (SMP), offered once at the top of the server list by the
/// game and the launcher (`launcher/links.json` may name another). Its SRV record leads to the
/// port.
pub const OFFICIAL_SERVER: &str = "play.cxw-rust.dev";

/// The official server's earlier addresses: the game and the launcher move a server list's
/// entries for them to [`OFFICIAL_SERVER`], once. A move appends the old address here (and to
/// `official_server_previous` in `launcher/links.json`).
pub const OFFICIAL_SERVER_PREVIOUS: &[&str] = &["cxw-rust.bunchy7s.dev"];

/// Afri-Network, a partner server the game added once below the official server (#9299) until
/// the partnership ended: kept so the game can take back out the entry it added.
pub const WITHDRAWN_PARTNER_SERVER: &str = "afri-network.co.za";

/// [`OFFICIAL_SERVER`] with the port its SRV record gives, for askers that don't look SRV up
/// (the telemetry server's status checks).
pub const OFFICIAL_SERVER_STATUS: &str = "play.cxw-rust.dev:24454";

/// CxW Rust System's website, where the launcher is downloaded: the game started without its prepared
/// files sends the player there.
pub const WEBSITE: &str = "https://github.com/cocoxwho-thedev/CxW-Rust-System";

/// The launcher's download page, named when the game refuses a folder the launcher never
/// registered (a launcher too old to register it).
pub const LAUNCHER_DOWNLOAD: &str = "https://github.com/cocoxwho-thedev/CxW-Rust-System/releases";

/// Minecraft's product links, offered by the official build's Mods screen.
pub const MINECRAFT_WEBSITE: &str = "https://minecraft.net";
pub const MINECRAFT_ISSUES: &str = "https://bugs.mojang.com";

/// The GitHub repository whose main branch is trusted for prebuilt native-mod base commits.
pub const CXW_RUST_GITHUB_REPO: &str = "cocoxwho-thedev/CxW-Rust-System";

/// CxW Rust System's license and issue tracker, offered by the official build's Mods screen.
pub const LICENSE: &str = "https://github.com/cocoxwho-thedev/CxW-Rust-System/blob/main/LICENSE";
pub const ISSUES: &str = "https://github.com/cocoxwho-thedev/CxW-Rust-System/issues";
/// The launcher's README, linked from its settings.
pub const LAUNCHER_README: &str =
    "https://github.com/cocoxwho-thedev/CxW-Rust-System/blob/main/launcher/README.md";

/// Modpack file hosts, including GitHub's release redirects and the loader's Maven repository.
/// The launcher and porting CLI pass this policy to the platform's checked downloader.
pub const MODPACK_DOWNLOAD_HOSTS: &[&str] = &[
    "cdn.modrinth.com",
    "github.com",
    "raw.githubusercontent.com",
    "objects.githubusercontent.com",
    "release-assets.githubusercontent.com",
    "gitlab.com",
    "maven.neoforged.net",
];

/// The cosmetics service: cosmetics, emotes, "Show me as a CxW Rust System player"
/// (`CXW_RUST_COSMETICS_API` overrides it).
pub const COSMETICS_API: &str = "https://cosmetics.cxw-rust.dev";

/// The telemetry ingest server (`crates/cxw-rust-telemetry-server`): opt-in telemetry, the
/// "I'm playing" ping, benchmark uploads (`CXW_RUST_TELEMETRY_URL` overrides it).
pub const TELEMETRY: &str = "https://telemetry.cxw-rust.dev";

/// The performance viewer page a saved capture opens in (`CXW_RUST_PERF_VIEWER` overrides it).
pub const PERF_VIEWER: &str = "https://cxw-rust.dev/perf";

/// The capture upload API behind Share (`CXW_RUST_PERF_CAPTURES` overrides it).
pub const PERF_CAPTURES: &str = "https://cxw-rust.dev/api/perf/captures";

/// Public STUN servers for Play with Friends' NAT discovery: two independent operators, so one
/// outage doesn't break discovery (`CXW_RUST_STUN_SERVERS` overrides them).
pub const STUN_SERVERS: &[&str] = &["stun.cloudflare.com:3478", "stun.l.google.com:19302"];

/// Play with Friends' troubleshooting page, shown to hosts nobody can reach.
pub const FRIENDS_HELP: &str =
    "https://github.com/cocoxwho-thedev/CxW-Rust-System/blob/main/docs/play-with-friends.md#troubleshooting";

/// CxW Rust System community home used by launcher defaults (no CxW Discord invite exists yet).
pub const COMMUNITY_DISCORD: &str = "https://github.com/cocoxwho-thedev/CxW-Rust-System";

/// The sponsoring hosting provider’s referral page.
pub const HOSTING_PARTNER: &str = "https://my.sculkhosting.com/ref/cxw_rust";

/// The official cosmetics shop.
pub const SHOP: &str = "https://github.com/cocoxwho-thedev/CxW-Rust-System/releases";

/// The official launcher installer's product home.
pub const LAUNCHER_ABOUT: &str = "https://github.com/cocoxwho-thedev/CxW-Rust-System";

/// Cargo's canonical source identity for the crates.io registry.
pub const CARGO_CRATES_IO_SOURCE: &str = "registry+https://github.com/rust-lang/crates.io-index";

/// Where CxW Rust System's signed lists and the files they pin are fetched from, tried in order: URL
/// templates with `{tag}` and `{file}` (`cxw_rust_release_sign::dist::fill`). The lists name their
/// own bases; these are where a client finds the lists.
pub const DIST_BASES: &[&str] =
    &["https://github.com/cocoxwho-thedev/CxW-Rust-System/releases/download/{tag}/{file}"];

/// The pinned cxw-rust-mixins archive the launcher downloads for `[[native.mixin]]` builds.
pub const CXW_RUST_MIXINS_SOURCE: &str =
    "https://codeload.github.com/cocoxwho-thedev/CxW-Rust-System-mixins/tar.gz";

/// Where the fork publishes each game build's mod SDK (`sdk-<build id>`) and the game releases
/// whose `sdk.json` names their build; a release's tag and file follow. `CXW_RUST_SDK_BASE`
/// overrides it.
pub const SDK_RELEASES: &str = "https://github.com/cocoxwho-thedev/CxW-Rust-System/releases/download";

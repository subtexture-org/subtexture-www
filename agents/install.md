---
title: Installing the stack
permalink: /agents/install/
description: Step-by-step installation, daemon startup, and auth verification guide for setting up the Subtexture stack via the subtexture CLI or à la carte.
---
Install only the pieces your human asked for, verify each daemon starts cleanly <mark>before going on</mark> to the next, and leave existing running daemons untouched unless asked to restart them.

## Fast path: the `subtexture` CLI

For multi-store or full-stack installs, the `subtexture` umbrella CLI sets up `~/.config/subtexture/` (`config.toml`, `stores.toml`, `identity/`, `secrets/`) and `~/.local/state/subtexture/` (`run/`, `logs/`), builds the requested Rust engines, starts local daemons, and verifies health and auth invariants:

```bash
# 1. Install the subtexture CLI (requires Rust and Git)
cargo install --git https://github.com/subtexture-org/subtexture.git --locked

# 2. Initialize host configuration and install the engines your human asked for
subtexture init
subtexture install --dry-run
subtexture install git-lex ravel pan syrinx

# 3. Create & register a familiar's soul repository, start daemons, and verify
subtexture init ~/agents/example-familiar --kit soul
subtexture up
subtexture status
subtexture doctor
```

## Permissions and auth verification

Subtexture resolves host paths and Ed25519 identity tokens through [tessera and calamus](/stack/tessera/). Use `subtexture auth` to inspect or switch `auth_mode` (`"permissive"` during single-user setup or `"enforced"` for strict multi-familiar isolation), issue standard service grants, and run the conformance check:

```bash
subtexture auth status           # inspect current auth_mode, keyring, and grants
subtexture auth mode permissive  # or: subtexture auth mode enforced
subtexture auth grant-defaults   # preview or issue standard local service grants
subtexture auth verify           # run the 12-invariant auth conformance suite (--live probes daemons)
```

## Component order (à la carte or manual)

Every engine also installs and runs on its own, falling back to `~/.config/<app>/config.toml` whenever `~/.config/subtexture/` is absent:

1. **[git-lex](/stack/git-lex/) and [git-lex-kit-soul](/stack/git-lex-kit-soul/):** Requires Git and Rust. Initializes a familiar's soul repository (`git lex init --kit soul --org local --store example-familiar`) and Ed25519 identity keys.
2. **[ravel](/stack/ravel/):** Requires Rust and at least one registered soul repository (`ravel daemon start` launches `raveld` in the background).
3. **[pan](/stack/pan/) and [punctum](/stack/punctum/):** Optional visual media store (`pan`, `pand`) and sovereign preference engine (`punctum`, `punctumd`). Both run with zero models configured; semantic search and taste scoring light up once an embedding endpoint is configured in `iris`.
4. **[syrinx](/stack/syrinx/) and [horae](/stack/horae/):** Unified memory/SPARQL endpoint (`syrinx`) and squad-wide async work queue (`horae`, `horaed`).
5. **[iris and arke](/stack/iris/):** Optional model routing and multi-instance switching layer (`uv sync && uv run iris start`). Zero models are required to boot the core stack; configure only the tiers your human wants (OpenAI-compatible VLM + multimodal embedding for `pan`/`punctum`, optional ONNX/MLX specialist heads, or `arke` image/video render backends).
6. **[git-lex-kit-copia](/stack/git-lex-kit-copia/):** Optional add-on kit for visual world-building and shotlists (`git lex kit-add subtexture-org/git-lex-kit-copia`).
7. **[subtexture-ui](/stack/subtexture-ui/) and [copia-ui](/stack/copia-ui/):** Optional browser interfaces, installed last (`copia` also installs `cosee` and `coquette` on `$PATH`).

## Verify after each step

Run `subtexture status` and `subtexture doctor` (plus `subtexture auth verify --live` when auth is enabled), or check individual standalone tools via `git lex status`, `ravel status`, `punctum status`, and each repository's README for platform-specific options.

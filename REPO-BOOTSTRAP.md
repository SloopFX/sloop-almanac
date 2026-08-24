# Sloop Almanac — repo bootstrap plan

**Intent:** `SloopFX/sloop-almanac` becomes the **data index** for CLIs, formats, licenses, tooling rosters, and cross-repo pointers. Content from local `sloop-registry/` merges here; `sloop-registry` retires after push.

## Merge map

| Source (local) | Destination |
|----------------|-------------|
| `sloop-almanac/formats/`, `licenses/`, `scripts/` | keep — core almanac data |
| `sloop-registry/*.md` (names, themes, modules) | `sloop-almanac/registry/` |
| `updates/pmf/browser-with-brains.md` | link from `agents/` or `notes/browser.md` |
| `updates/pmf/tmp/qemutron/SPEC.md` capture/hypertokens sections | summarize in `notes/qemutron-capture.md` |

## `sloop-browser/`

Local folder is empty (placeholder). Browser product thesis lives in `updates/pmf/browser-with-brains.md` and Qemutron specs — not a separate repo yet.

## Next (human)

1. `gh repo create SloopFX/sloop-almanac` (or Cursor share flow) from this directory.
2. Push `main`; add repo description: "Open data index: formats, licenses, CLI/tool rosters".
3. Delete empty `sloop-browser/` or init when a browser-specific doc repo is needed.

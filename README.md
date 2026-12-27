# Spritefury Packs

Original content packs for [Spritefury](https://github.com/SuperJMN/Spritefury).

## Current Packs

- `suppa-creatures`: eight original creatures with their own rules, moves, music and tower. It needs no other pack. Where each asset comes from, with its license and credits, is in [ASSET_SOURCES.md](suppa-creatures/docs/ASSET_SOURCES.md).

## Release Archives

Every push to `master` publishes a commit-scoped GitHub release with `suppa-creatures.fury`.

The archive has the Arena install manifest `arena.install.json` at its root. Its `installationId`, `suppa-creatures`, is stable, so an updated archive replaces the installed pack and keeps compatible Tower progress.

Build the same archive locally with:

```bash
python3 scripts/build-release-archives.py --output artifacts/release
```

## License

The original content of this repository (creatures, graphics, shaders, pack data and scripts) is available under the [MIT license](LICENSE).

The audio in `suppa-creatures/assets/audio` is by other authors and is not covered by it. Each file keeps its own license and credits, listed in [ASSET_SOURCES.md](suppa-creatures/docs/ASSET_SOURCES.md). The exact license of `tower-theme.mp3`, by Alexandr Zhelanov, is not recorded, so check with its author before you reuse it.

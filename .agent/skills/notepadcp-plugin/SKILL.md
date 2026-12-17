---
name: notepadcp-plugin
description: Maintain and verify the systemd Units syntax-only NotepadCP plugin using the current manifest format.
---

# Maintain systemd Units

Read the [manifest](../../../systemd-units.json) and [development notes](../../../docs/development.md) first. Use official systemd manual pages to check directive spelling and syntax. Maintain original rules; do not copy third-party lexer assets or execute the sample units.

- Keep a single JSON manifest in the current NotepadCP format. Keep the plugin and language IDs stable; update the plugin version as needed.
- The only capability is `syntax`. Do not add commands, themes, Wasm, regex fields or executable assets. Match file extensions without a leading dot; do not claim `.conf` or other built-in suffixes.
- The lexer supports exact keywords, fixed comment markers and string delimiters, not directive context, nested syntax or section-specific styling. State known limitations explicitly.
- Run `python3 -m unittest discover -s tests -v`. Before delivery, use a disposable NotepadCP configuration and exercise install, automatic language selection, rendering of the original examples and removal.
- Keep both READMEs short and in sync; add detailed maintenance notes under `docs/`.

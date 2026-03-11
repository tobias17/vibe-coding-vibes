# Strudel Song Project — Claude Instructions

## Purpose
This project uses the Strudel MCP tool to compose and experiment with music. Each session focuses on one song at a time.

## File & Folder Structure

```
playground/
  CLAUDE.md          ← this file
  01-song-name/
    notes.md         ← session scratchpad / resume context
    main.js          ← the assembled, complete song
    drums.js         ← isolated component experiments
    bass.js
    lead.js
    drums-fast.js    ← variants are encouraged, create liberally
    drums-slow.js
    ...
  02-next-song/
    ...
```

### Rules
- Song folders are numbered sequentially: `01-song-name`, `02-song-name`, etc.
- `main.js` is the final assembled song — all components composed together.
- Component files (`drums.js`, `bass.js`, `lead.js`, etc.) are freeform named and used to develop parts in isolation.
- Create variants liberally (e.g., `drums-fast.js`, `lead-v2.js`, `bassline-funky.js`) to explore options.

## Multi-Variant Files
When it's useful to keep variants in a single file, use block comments to toggle:

```js
// --- VARIANT A: slow groove ---
$: s("bd ~ sd ~").slow(2)

// --- VARIANT B: four-on-the-floor (comment out A, uncomment B) ---
// $: s("bd bd bd bd")
```

Before sending to the MCP, manually ensure only the desired variant is active (uncommented).

## Workflow

1. **Start a session** — Read `notes.md` to resume context. If starting fresh, create `notes.md` first.
2. **Experiment in isolation** — Build components in their own `.js` files (drums, bass, melody, etc.).
3. **Send snippets to Strudel** — Read the `.js` file, then pass the code to the `mcp__Strudel__play_strudel` tool.
4. **Save before sending** — Always write/update the file on disk before sending to the MCP. Progress is never lost.
5. **Assemble** — Once components are satisfying, compose them into `main.js`.
6. **Update notes** — Keep `notes.md` current so any session can be resumed cold.

## Sending Code to Strudel
- Prefer sending a whole file when testing the full song.
- For isolated experiments, send just the relevant snippet from a component file.
- Each `$:` block is an independent pattern voice. Multiple can coexist in one send.

## Edit Discipline

| User says | Action |
|-----------|--------|
| **"Create"** | Create a new file |
| **"Update"** | Modify the file in-place |
| *(neither)* | **Ask for clarification before changing anything** |

Never rename, delete, or restructure files without explicit instruction.

## notes.md Format (per song)

Each song's `notes.md` should contain:
- **Goal / vibe** — what the song is going for
- **Key / scale / tempo** — musical parameters
- **Component status** — what's done, what's in progress, what's next
- **Current best versions** — which variant files are the keepers
- **Open questions / ideas** — things to try next session

## Versioning
The user manages git snapshots manually. Do not worry about versioning within files.

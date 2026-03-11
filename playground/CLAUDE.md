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

## Variant Files

Each component file (e.g. `leads.js`, `drums.js`) contains all variants for that component, labeled:

```js
// VARIANT A: <name>
$: ...

// VARIANT B: <name>
$: ...
```

**Rules:**
- Never comment out variants. All variants stay in the file as-is.
- When sending to Strudel, extract only the relevant variant's code block and send that chunk.
- Always include `setcps(...)` at the top of every send.

## Variant Playback Workflow

When presenting variants to the user:
1. List all variants upfront (e.g. "Variant A: nylon guitar, Variant B: pizzicato strings, ...")
2. Auto-play Variant A immediately
3. User says `next` to advance to the next variant, or a letter (e.g. `B`) to jump to or replay that variant
4. A single letter response always means **replay that variant** — never interpret it as "keep only this one"
5. To trim the file, the user will explicitly say which to keep (e.g. "keep A and C") — remove the rest only then

## Workflow

1. **Start a session** — Read `notes.md` to resume context. If starting fresh, create `notes.md` first.
2. **Consult docs/** — Check `docs/strudel-samples.md` before choosing instruments.
3. **Experiment in isolation** — Build components in their own `.js` files (drums, bass, leads, etc.).
4. **Save before sending** — Always write the file to disk before sending any snippet to the MCP.
5. **Play variants** — Follow the Variant Playback Workflow above.
6. **Assemble** — Once components are satisfying, compose them into `main.js`.
7. **Update notes** — Keep `notes.md` current so any session can be resumed cold.

## Sending Code to Strudel
- Send only the active variant's code block — do not send the whole file.
- Always prepend `setcps(bpm/60/4)` to every send.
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

## Reference Docs

Project-wide reference material lives in `docs/`. Consult these before starting work on a new song.

| File | Contents |
|------|----------|
| `docs/strudel-samples.md` | All built-in Strudel sample banks and instrument names (GM, VCSL, drum machines) |

Add new docs here as knowledge is accumulated across sessions.

## Versioning
The user manages git snapshots manually. Do not worry about versioning within files.

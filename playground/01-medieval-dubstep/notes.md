# 01 — Medieval Dubstep

## Goal / Vibe
Mash classical/medieval instrumentation with modern EDM/dubstep energy.
Think lutes and flutes over heavy bass wobble and electronic drums.

## Musical Parameters
- **Key / Scale:** D Dorian (dark, medieval feel — D E F G A B C D)
- **Tempo:** ~140 BPM → `setcps(140/60/4)` = `setcps(0.583)`
- **Time signature:** 4/4

## Component Status
- [ ] Lead instruments (lute, flute, strings) — IN PROGRESS
- [ ] Bass / wobble
- [ ] Drums (kick, snare, hi-hats)
- [ ] Percussion (medieval + electronic hybrid)
- [ ] FX / atmosphere
- [ ] main.js assembly

## Current Best Versions
- TBD — first session

## Open Questions / Ideas
- What sample banks are available in this Strudel instance? May need to rely on synthesis.
- Try `pluck` synth for lute-like sound if available
- Consider a tempo drop/half-time section for dubstep heaviness
- Ornamentation (trills, runs) on the flute lead could sell the medieval vibe
- Wobble bass via LPF automation is the key EDM element to add later

## Process Notes
- Strudel tempo: `setcps(bpm / 60 / 4)` for 4/4 time
- To stop playback: stop all `$:` patterns or close the REPL
- Always save file to disk before sending to MCP

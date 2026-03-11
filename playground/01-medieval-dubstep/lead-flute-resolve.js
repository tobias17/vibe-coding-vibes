// lead-flute-resolve.js — Flute: descending resolve (exciting moment)
// Key: D Dorian | BPM: 140

// VARIANT C: descending resolve — falls and holds on the root
$: note("a5@4 g5@2 f5@2 e5@4 d5@8")
  .s("gm_flute")
  .legato(1.0)
  .gain(0.75)
  .room(0.55)
  .slow(4)

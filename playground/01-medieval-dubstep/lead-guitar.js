// lead-guitar.js — Nylon guitar (lute-like) lead
// Key: D Dorian | BPM: 140

// VARIANT A: nylon guitar arpeggio
$: note("d4 ~ f4 a4 ~ g4 ~ f4 e4 ~ d4 c4 ~ d4 ~ ~")
  .s("gm_acoustic_guitar_nylon")
  .gain(0.85)
  .room(0.25)
  .slow(2)

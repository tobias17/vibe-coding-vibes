// lead-flute.js — Flute primary loop variants
// Key: D Dorian (D E F G A B C D) | BPM: 140
// Feel: sparse, haunting, long held notes, breathing space

// VARIANT A: base — gentle rise and fall
$: note("d5@4 f5@4 e5@2 d5@2 c5@4 d5@4")
  .s("gm_flute")
  .legato(1.0)
  .gain(0.75)
  .room(0.55)
  .slow(4)

// VARIANT B: front-loaded — long opening note, quicker descent
$: note("d5@6 f5@2 e5@4 d5@4 c5@4")
  .s("gm_flute")
  .legato(1.0)
  .gain(0.75)
  .room(0.55)
  .slow(4)

// VARIANT C: arch — starts low, peaks on f5, settles back
$: note("c5@4 d5@4 f5@4 e5@4 d5@4")
  .s("gm_flute")
  .legato(1.0)
  .gain(0.75)
  .room(0.55)
  .slow(4)

// VARIANT D: lower register — same feel but an octave down, darker
$: note("d4@4 f4@4 e4@2 d4@2 c4@4 d4@4")
  .s("gm_flute")
  .legato(1.0)
  .gain(0.75)
  .room(0.55)
  .slow(4)

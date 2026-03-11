// Test song in Strudel
samples('github:tidalcycles/Dirt-Samples')

stack(
  // Kick on beats 1 and 3
  s("bd ~ bd ~").bank("RolandTR808"),

  // Hi-hat pattern
  s("hh hh hh hh").bank("RolandTR808").gain(0.6),

  // Snare on beats 2 and 4
  s("~ sd ~ sd").bank("RolandTR808"),

  // Simple melody
  note("c4 e4 g4 a4").s("sawtooth")
    .cutoff(800)
    .resonance(10)
    .slow(2)
)
.cpm(120/4)

# Strudel Built-in Sample Banks

Reference for available instruments and sounds in the Strudel REPL.
Source: strudel.cc docs + VCSL integration.

---

## General MIDI (`gm_` prefix)

### Keyboards & Pianos
- `gm_piano`, `gm_epiano1`, `gm_epiano2`
- `gm_harpsichord` ← great for medieval
- `gm_celesta`, `gm_clavinet`

### Strings
- `gm_violin`, `gm_viola`, `gm_cello`, `gm_contrabass`
- `gm_orchestral_harp` ← great for medieval
- `gm_pizzicato_strings` ← plucked, lute-like
- `gm_tremolo_strings`
- `gm_string_ensemble_1`, `gm_string_ensemble_2`

### Guitars & Bass
- `gm_acoustic_guitar_nylon` ← closest to a lute
- `gm_acoustic_guitar_steel`
- `gm_electric_guitar_jazz`, `gm_electric_guitar_clean`, `gm_electric_guitar_muted`
- `gm_acoustic_bass`, `gm_electric_bass_finger`, `gm_electric_bass_pick`

### Brass
- `gm_trumpet`, `gm_trombone`, `gm_tuba`, `gm_french_horn`
- `gm_brass_section`

### Woodwinds
- `gm_flute` ← great for medieval
- `gm_oboe`, `gm_clarinet`, `gm_bassoon`
- `gm_soprano_sax`, `gm_alto_sax`, `gm_tenor_sax`, `gm_baritone_sax`

### Choir & Pads
- `gm_choir_aahs` ← atmospheric, medieval
- `gm_voice_oohs`

### Tuned Percussion
- `gm_timpani`, `gm_marimba`, `gm_xylophone`, `gm_vibraphone`
- `gm_tubular_bells`, `gm_dulcimer`, `gm_kalimba`
- `gm_glockenspiel`

### Other
- `gm_harmonica`, `gm_accordion`

---

## VCSL (Versilian Community Sample Library)

### Plucked Strings
- `harp`, `folkharp` ← medieval
- `psaltery` ← literally a medieval instrument, with articulations: pluck, spiccato, bow
- `dantranh` (Vietnamese zither)
- `strumstick`

### Keyboards
- `Kawai`, `Steinway`, `FMPiano`, `Piano1`
- `clavisynth`, `wineglass`

### Wind / Reed
- `recorder` (alto, bass, soprano — multiple articulations) ← very medieval
- `saxophone`, `saxello`
- `harmonica` (soft and vibrato variants)
- `didgeridoo`
- `ocarina` (small and full) ← medieval
- `pipe organ` (loud/quiet with pedal)
- `trainwhistle`

### Tuned Percussion
- `xylophone`, `glockenspiel`
- `vibraphone` (standard, soft, bowed)
- `marimba`
- `kalimba` (5 variants)
- `balafon`
- `tubular bells`
- `timpani` (with roll variant)
- `handbells`

### Untuned Percussion
- `agogo`, `bongo`, `conga`, `bassdrum`

---

## Drum Machines
- `RolandTR808` — `bd`, `sd`, `hh`, `oh`, `cp`, etc.
- `RolandTR909`

---

## Tips
- Use `.bank("RolandTR808")` to scope drum samples to a specific machine
- Use `.n(0)` or `.n(1)` to select sample variants within a bank
- Browse all sounds interactively in the **Sounds tab** at https://strudel.cc/
- VCSL sample names may need exact casing — test if uncertain

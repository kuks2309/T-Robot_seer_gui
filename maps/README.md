# maps/

Map (`*.smap`) and model (`*.model.json`) files are **not committed** — they
hold real robot/site data and are gitignored.

To run the SIL simulator or fixture-dependent tests, place your own files here:

- **Map**: GUI → Map tab → **Pull Map** (4011) → save as `maps/<name>.smap`
- **Model**: GUI → Model tab → **Download** (1500) → **Save** → `maps/<name>.model.json`

Tests that need these files skip automatically when they are absent.

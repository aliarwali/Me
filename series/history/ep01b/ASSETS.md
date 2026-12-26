# Episode 1 «ضربةُ حجر»: assets and licences

| Asset | Source | Licence |
|---|---|---|
| Paintings (`art/`) | Generated locally with Tongyi-MAI/Z-Image-Turbo; prompts in `prompts.py` | Apache-2.0 (model) |
| Motion | Generated locally from the paintings with yetter-ai/Wan2.2-TI2V-5B-Turbo-Diffusers (from quanhaol/Wan2.2-TI2V-5B-Turbo) | Base model Wan2.2-TI2V-5B is Apache-2.0. The Turbo model pages state no licence: ask the authors before commercial use |
| Corrections | `retouch.py` paints out small modern details; `strikehit.py` builds the title blow from the painted strike | Original code |
| Motion takes | mason and need: seed 2 (need: frames 1-29, forward then back); close shot of the mason: crop of frames 37-73; all others seed 1 | |
| Motion decoder | taew2_2 by Ollin Boer Bohan | MIT |
| Series logo | `../brand/logo.js` | Original |
| Narration | Synthetic voice, Chatterbox model run locally | MIT (model) |
| Music, ambience, effects | Synthesised in code (`sound.py`) | Original |
| Amiri, Aref Ruqaa fonts | `fonts/` | SIL OFL 1.1 |

All pictures of the past are imaginings and are labelled «رسم تخيّلي» on screen. Known liberties: clothing, faces, group size, the hide scene, children and fire, the fully rebuilt cobble, the town behind Zain. The preview shot reuses a scene of episode 2.

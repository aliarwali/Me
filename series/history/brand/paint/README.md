# Painting and moving the pictures (free, local, CPU)
1. `enc.py` text → embeddings, `gen.py W H 9 name:seed…` → latents, `dec.py` → PNG. Model: Tongyi-MAI/Z-Image-Turbo (Apache-2.0) in folder `z`.
2. `wenc.py text`, `wenc.py img W H name…`, `wgen.py FRAMES name:seed…`, `wdec.py`. Model: FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers (Apache-2.0) in folder `w`; the painting is kept as the first frame.
Each step is its own process, otherwise 15 GB of memory is not enough. Prompts are `prompts.py` and `wprompts.py` of the episode; copy them next to the scripts. Packages: torch, diffusers, transformers, accelerate, sentencepiece, opencv-python-headless.

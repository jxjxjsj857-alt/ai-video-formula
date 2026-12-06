# AI Video Formula for Animation — Lock Character, Sound & Quality

Entry for the make.fun bounty
`u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`.

`main.py` (Python 3.13, standard library only) writes one fixed text — a
compact, repeatable formula for AI animation video — to `/output/entry.txt`.

The formula locks three things across every scene:

- **Character** — one character sheet pasted verbatim in every prompt, fixed
  seed 42, and the same reference image (`milo_ref.png`) carried into every
  scene.
- **Sound** — one voice per character (ElevenLabs Milo voice), a stated sound
  design (rain loop, piano) and a music plan, so dialogue, SFX and score stay
  consistent.
- **Quality** — 9:16, 24 fps, 1080×1920, one Pixar-style 3D look, and motion
  settings that stay smooth.

It is then applied scene by scene to the example story *Milo the Orange Cat
and the Rain Lantern* (three scenes), and ends with how consistency is
carried from one scene to the next (last frame of a scene = first frame of
the next).

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see `LICENSE`.

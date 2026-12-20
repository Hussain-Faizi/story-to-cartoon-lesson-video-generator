# Story to Cartoon Lesson Video Generator

Turn a short lesson idea into a 2-minute cartoon lesson video for children — with AI scene images, talking characters whose mouths move with the voice, narration, burned-in subtitles, and soft background music.

**Main language: Urdu** (narration, dialogue, and subtitles), with an English version produced by the same pipeline.

![16 scene images](output/scenes_grid.png)

## Demo

- Urdu version: [`output/final_video_urdu.mp4`](output/final_video_urdu.mp4) — 123.05 seconds (2:03), 1280×720, 24 fps
- English version: [`output/final_video_english.mp4`](output/final_video_english.mp4) — 123.18 seconds (2:03), 1280×720, 24 fps

### Example lesson

> ایک چھوٹی ہتھنی ایلی سیکھتی ہے کہ اگر ہم کوشش کرتے رہیں اور ہار نہ مانیں تو مشکل کام بھی کر سکتے ہیں۔
>
> *A little elephant named Ellie learns that if we keep trying and never give up, we can do hard things.*

The 16-scene story follows a kids' lesson structure: a hook, a problem, tries and failures, a kind mentor (Bholu the wise tortoise) and a cheerful friend (Chulbuli the bird), a climax, a lesson recap card (آج کا سبق), and a closing question for the child: آپ کس چیز کی کوشش کرتے رہیں گے؟

## Features

- **16 scenes** of about 8–9 seconds each, 20–25 words of simple, kid-friendly narration or dialogue per scene, each line labelled with its speaker and a one-line lesson of the scene
- **Consistent characters** — one fixed English description per character and location, repeated word for word in every image prompt, in a flat-colour 2D children's-book style; images contain no text
- **Talking characters** — four mouth shapes per character (closed, small open, wide open, "oo") switched frame by frame at 24 fps from the voice track's loudness, so mouths move with speech and close in silence; plus blinking, head bob, and breathing so characters look alive
- **Urdu voices** — different text-to-speech voices per character (narrator, child, mentor, friend) with adjusted rate/pitch; English voices in English mode
- **Correct Urdu subtitles** — right-to-left joined script rendered with a proper Urdu font (Noto Nastaliq Urdu), white text with black outline, speaker name in colour, maximum two lines
- **Lesson elements** — Urdu title card, "آج کا سبق" (lesson of the day) card, and a 3-point recap, all inside the 2:30 limit
- **Animation & music** — varied Ken Burns movement per scene, short crossfades, soft generated background music at low volume
- **One-line rerun** — change `TOPIC` for a new story, `LANGUAGE` (`"ur"` / `"en"`) for the language

## Pipeline

```text
TOPIC (one line)
  → 16-scene Urdu script (story.json) + English translation (story_en.json)
  → 16 AI scene images, fixed character descriptions, no text (scenes/)
  → per-scene Urdu/English TTS voices (audio/)
  → mouth-shape animation from voice loudness + blinking/bob (characters/, clips/)
  → Ken Burns scene animation + Urdu subtitles + title/lesson cards
  → crossfades + soft music mix → output/final_video_urdu.mp4 (1280×720, 24 fps)
```

| Stage | Tool |
|---|---|
| Script | Python (`story_data.py`, saved to `story.json` / `story_en.json`, UTF-8) |
| Images | AI image generation, fixed character/style prompts |
| Voices | edge-tts Urdu voices (`ur-PK-AsadNeural`, `ur-PK-UzmaNeural`), gTTS fallback |
| Lip-sync | Sprite mouth shapes driven by audio loudness (Pillow + NumPy) |
| Subtitles | Pillow with libraqm shaping, Noto Nastaliq Urdu; `arabic-reshaper` + `python-bidi` available |
| Assembly | FFmpeg (Ken Burns, crossfades, music mix, H.264 + AAC) |

## Honest notes / fallbacks

This is an AI-assisted pipeline, not a trained model. The build machine had **no GPU**, so PixArt / Stable Diffusion were not run locally; scene images were produced with AI image generation using the same fixed prompts and style. Lip-sync is the sprite-based method (mouth shapes switched by voice loudness), not Wav2Lip/SadTalker, which do not work reliably on flat cartoons. Background music is gentle synthesized tones. Everything is child-safe with no scary scenes.

## Project structure

```text
cartoon_lesson_ai/
├── main.py                  # whole pipeline; edit TOPIC / LANGUAGE at the top
├── story_data.py            # 16-scene script data
├── story.json               # Urdu script (UTF-8)
├── story_en.json            # English translation
├── requirements.txt
├── NotoNastaliqUrdu.ttf     # Urdu subtitle font
├── scenes/                  # scene_1.png … scene_16.png
├── characters/              # mouth-shape sprites per character
├── audio/                   # per-scene voice files + music
├── clips/                   # animated scene clips
└── output/
    ├── final_video_urdu.mp4
    ├── final_video_english.mp4
    └── scenes_grid.png
```

## Run it

```bash
pip install -r requirements.txt   # plus ffmpeg installed on your system
python main.py
```

For a new story, edit only the `TOPIC = "..."` line at the top of `main.py`; set `LANGUAGE = "ur"` or `"en"` to switch language. Clip length follows each scene's audio length + 0.5 s, and the final video is checked to land between 120 and 150 seconds.

## Limitations

- Character appearance can vary slightly between AI-generated scenes despite fixed descriptions.
- Mouth movement follows voice loudness, not exact phonemes.
- Urdu TTS voices are limited to the available neural voices, differentiated by rate and pitch.

## Future ideas

- More lesson topics (kindness, honesty, sharing, hygiene)
- Word-by-word subtitle highlighting
- One-click web interface for teachers and parents

## Author

**Muhammad Hussain Faizi** — Software Engineering student building AI automation and educational media projects.

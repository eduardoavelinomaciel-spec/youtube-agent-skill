---
name: yt-voiceover
description: >-
  Turn a script into a Brazilian Portuguese voiceover (.wav) with the free, local Kokoro TTS and its
  three pt-BR voices. Use for "narrate this", "gerar narração", "voz em português", "testar vozes do
  Kokoro", or when a script is ready and the channel has no voice recording.
---

# yt-voiceover

Free narration, on the user's own machine. No API key, no signup, nothing leaves the computer.

## The voices

| Voice | Sound | Use for |
|---|---|---|
| `pf_dora` | female | reflection, spirituality, self-love, storytelling |
| `pm_alex` | male | curiosities, explainers, general narration |
| `pm_santa` | male, deeper | serious or dramatic stories |

pt-BR quality is good but below English: short sentences and correct punctuation sound best.

## Before you run

1. Read `~/.claude/youtube/voice.md` if it exists, for how the channel talks.
2. Never invent facts to fill the script. Narrate what the user gave you.
3. Needs Python 3.10 to 3.12 on the user's computer. The first run downloads the model, so it needs
   internet access to Hugging Face. If the sandbox blocks it, say so and give the user the command
   to run locally instead of retrying.

## Steps

1. **Test the voices first** if the user has not chosen one: run `python narrar.py --testar`. It
   writes `pf_dora.wav`, `pm_alex.wav` and `pm_santa.wav` from the same sample sentence.
2. **Prepare the text.** Split into short sentences, write numbers out in words, drop emoji and
   stage directions like `[corte]`. A comma is a breath and a full stop is a pause, so punctuate for
   the ear.
3. **Generate:** `python narrar.py roteiro.txt --voz pf_dora --saida narracao.wav`
   Optional: `--velocidade 0.95` for slower, more serious delivery (default `1.0`).
4. **Check it.** Listen to the first fifteen seconds. If a word is mispronounced, respell it
   phonetically in the text and rerun. Do not ship a narration nobody listened to.

## Output

Hand back the `.wav` path, the voice used, and the duration. Say plainly which words, if any, the
voice got wrong.

## Not for

Cloning a real person's voice, or narration that imitates a specific creator.

# How I made PIKA-DON: a 90-second hand-drawn anime drama with Kling 4.5

https://higgsfield.ai/@impressionistcake1557/blogs/how-i-made-pika-don-a-90-second-hand-drawn-anime-drama-with-kling-4-5

PIKA-DON is a 90-second 2D anime short about a village postman and a four-year-old boy on the morning the sky turned white. I made it alone, in about two days, for RUN:TIME Sakuga. Everything was generated in one Higgsfield project, and the full project (characters, key frames, drafts, rejected takes and score) is open for you to explore.

This post is the pipeline that worked for me, with the exact prompt structure, so you can reuse it.

▶️ Watch the film and explore the project: PIKA-DON on Higgsfield

<https://higgsfield.ai/@impressionistcake1557/projects/@id__89629176-067c-4e97-857c-f317baeb1cae>

---

## 1. Story first: one small place, one face

Before any generation I wrote the film in three parts and decided what the audience should feel in each:

- 🌻 Morning: warmth. Two bells answering each other, a sunflower, a clock at 8:14.
- 🔥 The flash: shock. A scream, then a child's cry, then a man who swallows his scream for the boy.
- 🌱 Weeks later: a little hope. A bent bell, one sunflower in the ash.

Two rules made the biggest difference:

- Emotion lives in held close-ups. My first drafts had lots of short shots and felt empty. The fix was fewer shots and 4–5 second close-ups on eyes and faces.
- Set up, then pay off. The mother's white scarf and watering can appear in the morning. Later, under the fallen beams, you only see the scarf. You never see her, and you don't need to.

## 2. Images before video (GPT Image 2.6)

I generated every reference image first, in the same project:

- Model sheets for each character (front, side, back, colors).
- Expression sheets: six faces per character (shock, scream, holding back tears, forced calm, exhausted, weak smile). This is the trick that kept the faces consistent when the acting got intense.
- Locations: the village, the road after the flash, the river, the hall.
- Key frames for the hardest shots (the boy pulling at the beam, the plane from below).
- A props sheet: bicycle, bell, clock, satchel, toy horse.

📌 Tip: give the burnt/after version of a character its own sheet. Kling mixes "clean" and "burnt" if you only give one.






## 3. Video: three long Kling 4.5 generations

Instead of 40 separate clips, I made three multi-shot generations (38s, 35s, 14s) with Kling 4.5 in Reference mode, Precision, 480p drafts first.

Every prompt used the same fixed blocks:

PIKA-DON, part 2 of 3. 34 seconds, 16:9. Ten shots joined by hard cuts.
Start directly on shot 1; never show the reference sheets or a collage.

REFERENCES:
@Image1 KENTA, 19, just after the blast: ... Use only his design.
@Image3 KENTA's expression sheet: use it for shock, screaming,
holding back tears and forcing a calm face.

STYLE: Pure 2D hand-drawn late-1990s cel anime for adults, 24 fps,
animated on twos. Thin even ink lines, two-tone cel shading,
hand-painted backgrounds, film grain. In every close-up the face
stays alive: trembling lips, breathing, tears, hair in the wind.

GEOGRAPHY: The city is always on the LEFT. After the rescue he walks
from frame left to frame right, away from it.

RULES: only one KENTA and one TARO; the mother is never seen;
impact frame only in shot 7 (3 frames of black silhouettes on white).

SHOTS:
1 (0–3s) Close-up, camera low in drifting dust. He lifts his head and
opens his trembling hand: only grey ash on his palm.
2 (3–7s) Extreme close-up, frontal, held. His pupils shrink...

SOUND AND NARRATION: off-screen narrator, an old Japanese man,
deep and slightly rough, voice-over only.

AVOID: no 3D, no photorealism, no frozen frames, no text,
no reference sheets on screen.

What made it work:

- Every shot has a time range, a camera framing first, then the action.
- Screen direction is written as a rule. Danger always left, the hero always moves right. Cuts feel connected.
- "Start directly on shot 1; never show the reference sheets" stopped the reference collage that sometimes appears in the first second.
- "The face stays alive" prevents frozen close-ups.
- Kling speaks Japanese well inside the shot. I wrote the narrator lines in Japanese and added English subtitles in the edit.

When a draft was right, I used Upgrade to 1080p. It keeps exactly the same shots, just sharper.

## 4. One trick that saved a part

I loved the picture of one Part 1 draft, but it had the narrator in English. Instead of regenerating, I separated the audio (voice vs. everything else), kept the original sound effects, and laid the Japanese narrator from another take over it. Same picture, right voice.

## 5. Sound: music in the edit, not in the generation

My prompts all say "No music". Each generation is separate, so music made inside them would change at every cut.

- The score (a dark orchestra with a wordless choir in church-like reverb, and a soft piano at the end) was generated as long cues, then placed over the whole film.
- The silence from his eye to the blast is the loudest moment. I cut the music right before the flash.
- The music ducks automatically under the narrator, the child's crying and the scream, then breathes back up. The voices always stay clear.

## 6. Finishing

- English subtitles timed to the narration.
- The contest watermark (use the one from your own contest project!).
- A short end card.

---

## What I would tell myself before starting

- Write the feeling of each part before the first prompt.
- Make expression sheets. They are worth more than any prompt word.
- Fewer shots, longer close-ups.
- Keep the same prompt blocks for every part; only change SHOTS.
- Put music in the edit and protect the silence.

Thanks for reading. Everything is inside the project: open it, remix it, and tell me what you would do differently. 🌻

All characters are fictional.
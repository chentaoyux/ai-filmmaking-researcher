# How I built a 26-second magical-realism short from references, not luck: the Blue Hour Candy Machine pipeline

https://higgsfield.ai/@aestivex/blogs/how-i-built-a-26-second-magical-realism-short-from-references-not-luck-the-blue-hour-candy-machine-pipeline









Blue Hour Candy Machine is a 26-second, 9:16, silent magical-realism short in ten hard-cut shots: a girl, a vending machine that swallows her coin, and a boy with an amber-crystal staff who appears and vanishes. The video was the last step. Most of the work happened earlier, in making sure the characters and the street stayed the same in every shot. The project is open with prompts, so you can recreate any step.

Step 1: Lock the faces first. I generated each child's face on its own: a front-view, head-and-shoulders shot on a plain white background, so nothing but the face is being decided. The boy's prompt fixed his age, build, skin, eyes and hair. The girl came from a candid, unposed portrait against a plain wall.

Step 2: Turn each approved face into a character sheet. I fed each face back in as a reference and asked for a 16:9, three-panel sheet at 2K: a front costume view with the face cropped out, a full rear view, and one large head-and-shoulders portrait. The prompt tells the model what NOT to carry over from the reference (its clothing, close crop and white background) and demands exactly one visible face on the whole sheet. It also repeats the age and body proportions with the phrase 'never older', because models drift toward adults.

Step 3: Build the street as empty location plates. I generated the street as 21:9 plates (2528x1088) with no people in them. Every plate prompt follows the same skeleton: one key object (a single candy vending machine whose header reads exactly CANDY); a stated lens and field of view (I used 28mm, 35mm and 50mm variants), camera height and distance, and 'distortion off'; a clear standing area in front of the machine so a character can be placed there later; a neutral colour foundation with light contained around each source, so the machine's glow does not tint the whole street; and a hard negative list (no people, no human-shaped reflections, no duplicated machine, no extra text). I made variants for dusk, the reverse angle from the opposite pavement, later dusk, one hour after dusk, and a rainy evening.

Step 4: Write the video prompt as a document, not a sentence. The Seedance 2.5 prompt has four blocks. (1) CHARACTERS AND PLACE: each character and the place tied to an uploaded reference image tag, described in words as well, plus 'keep identical in every shot'. (2) LOOK: one list for the light sources (the machine as warm-white key, sodium streetlights as practicals, the amber staff crystal as a second key), the lens style and the colour. (3) SHOT LIST with timecodes, one action and one camera move per shot, and the hero shot, where the candy pours out, given the longest slot at 5 seconds. (4) RULES: hard cuts only, five fingers, faces, outfits and machine never change, no text, no logos, no extra characters. A storyboard image was included among the references, with the instruction to follow its shot order and framing.

Settings of the final video: Seedance 2.5, 26 seconds, 9:16, 480p, draft mode, one output. It is a draft-resolution render; the project is about the workflow, and every prompt is visible so you can re-render it at higher quality.

What to take from it. Decide faces and place separately, then combine: it is cheaper to redo a plate than a video. Say what must stay clear (the standing area), not only what to show. Repeat the thing the model gets wrong (age, number of faces) in the same words every time. Give the key moment the most seconds.

Try it: open the project, pick any asset and use Recreate to run the prompt with your own characters or a different street, then share what you make. Project: https://higgsfield.ai/@aestivex/projects/blue-hour-candy-machine

<https://higgsfield.ai/@aestivex/projects/blue-hour-candy-machine>
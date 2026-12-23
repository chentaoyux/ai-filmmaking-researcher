# How to Make a Faceless 3D Explainer Short in 3 Steps (Every Prompt Included)

https://higgsfield.ai/@sanjii/blogs/how-to-make-a-faceless-3d-explainer-short-in-3-steps-every-prompt-included

You've seen these videos. A bank card turns to glass. A touchscreen gets sliced in half. A calm voice explains how it really works. There's no face and no camera, just a question you've always had, answered in 30 seconds.

This guide gives you the whole workflow: one prompt to copy, three steps to follow, and a finished 30-second explainer in 1080p at the end. You don't need to know anything about AI. If you can copy and paste, you can do this.

Reference reels. Left: @sparethoughtstudios. Right: @speedy_devv.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/4d11d2fb-4c95-4404-90ea-36d7b4717025.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/4bb33430-afea-4c00-ae18-09f39ad8a878.mp4>)

This is the format you're about to make. One everyday question, a clean 3D answer and a calm narrator. The two reels above are the references this guide is built on. The steps below get you your own 30-second explainer in this style: one prompt in Claude, a few drafts, one upscale. The pictures, the narrator, the labels and the sound all come out of a single AI generation, with no editing.

---

## Before You Start

You need two things:

- Claude (claude.ai). The free plan is enough. Claude finds the idea and writes the video prompt for you.
- Higgsfield. This is where the video is made, with a video model called Seedance 2.5.

<https://claude.ai/>

One word you'll see a lot: a prompt is the text you give an AI to tell it what to make. Both prompts you need are in this guide, ready to copy.

The whole method is one habit: draft first, upscale later.

A draft is a quick, small version of your video (480p). It costs little, so you can try an idea a few times. When one draft looks right, you upscale it: that exact draft is made again as a sharp 1080p video. You only pay full price for a video you already like.

### What it costs

Higgsfield runs on credits. For one 30-second video, this workflow uses:

- A draft (480p): 90 credits.
- The 1080p version of that draft: 480 credits, or 0 credits if you have a free upscale.

For comparison, generating straight in 1080p costs 480 credits per attempt. One failed attempt costs more than five drafts. The Generate button always shows the exact price before you click.

Free 1080p upscales come with eligible paid plans:

- You get your first one right away, before you've made a single draft.
- After that, every 6th Seedance 2.5 draft earns you one more.
- You hold one at a time. If you've already earned the next one, it unlocks when you use the current one.
- The limit is 5 free upscales per day, and each one expires after 1 day. Use it the day you get it.

Unlimited drafts are a limited-time offer on two annual plans:

- Ultra annual: unlimited Seedance 2.5 480p drafts for 365 days.
- Plus annual: unlimited Seedance 2.5 480p drafts for 60 days.
- The offer applies when you buy one of these plans for the first time, or upgrade to one.
- Unlimited drafts still count toward your free upscales. So on these plans the workflow in this guide uses no credits: you draft without a limit, and every 6th draft earns the 1080p upscale, up to 5 a day.
- Unlimited works in the generator on higgsfield.ai. It doesn't apply in Canvas, Supercomputer or through MCP. Unlimited periods vary by model. Speed limitations apply.

On every other plan, a draft costs 90 credits.

See plans and the current offer

<https://higgsfield.ai/pricing>

---

## Step 1: Find Your Idea

Where: Claude. Time: 2 minutes.

A good explainer answers one question everybody has wondered about and almost nobody can answer. You don't have to come up with it. Claude will.

- Open claude.ai and start a new chat.
- Copy the prompt below and paste it in.
- Optional: fill in the three lines under ABOUT ME. If you leave them empty, Claude decides for you. For narration in another language, change the last line. I tested Spanish and it worked.
- Send it. Claude gives you 5 ideas.
- Reply with the number of the idea you like.
- Claude writes your full video prompt in a box with a copy button. Copy it.

### The prompt for Claude

What it does: Turns Claude into your producer. First it pitches 5 explainer ideas. Then it writes a complete Seedance 2.5 prompt for the one you pick: the look, six shots, the narrator's lines and the on-screen labels.

You are my producer for faceless 3D explainer shorts: 30-second vertical videos that answer one "how does this actually work?" question with a clean 3D animation and a calm narrator.

We work in two stages. Never skip ahead.

ABOUT ME (if a line is empty, you decide):
- Topics I like:
- Who watches my videos:
- Narration language: English

STAGE 1: IDEAS
Give me 5 video ideas. Every idea must pass all four checks:
1. It is about something almost everyone has seen or used, but almost nobody can explain.
2. The answer is ONE hidden mechanism that can be shown in 3D: something inside an object, or too small, too fast or invisible to see in real life.
3. It is true. Use only well-established facts. If you are not sure about a fact or a number, leave it out.
4. It needs no real people, brand names, logos or recognizable product designs.

Write each idea like this:
[number]. HOOK: the first line of the video, a question or a surprising statement, max 12 words
THE SECRET: the real explanation in one plain sentence
BEST SHOT: the single most satisfying 3D visual in the video

Then stop and ask me: "Which one? Reply with a number, or say 'more' for 5 new ideas."

STAGE 2: THE VIDEO PROMPT
After I pick a number, write ONE prompt for the Seedance 2.5 video model. It must generate the whole 30-second video, narration included, in a single generation.

First pick the look that fits the idea (or use the one I ask for):
- X-RAY STUDIO, the default, for how everyday things work: dark charcoal studio void, soft glossy floor reflection, faint haze. Objects turn translucent like frosted glass to reveal the parts inside (x-ray cutaway).
- MINIATURE WORLD, for huge things like buildings, cities, factories and size comparisons: isometric miniature diorama seen from above, warm dusk sky, tiny glowing lights.
- GLASS BLUEPRINT, for systems, data and comparisons: black void, objects drawn as glowing glass outlines, simple floating stat cards.

Then write the prompt in exactly this structure:

STYLE (same in every shot): Vertical 9:16, 30 seconds, 6 shots. Premium stylized 3D explainer animation: clean CGI, not photoreal, not cartoon. [The look you picked.] One hero object per shot, centered and large, filling at least half of the frame. [The invisible thing in this story, such as energy, signal, heat, sound or data] is drawn as glowing [one accent color] lines and particles. Thin white leader lines point to parts, with small clean white sans-serif labels. Each label appears once. Slow, smooth camera moves only. No people, no faces, no logos, no brand names. Keep the top fifth of the frame empty.

AUDIO: One calm, curious [male or female] narrator in [language], natural pace, voiceover only. Subtle sound design. No music.

SHOT 1 (0-4s): [what we see, then the camera move]. Narrator: "[the hook]"
SHOT 2 (4-9s): ...
SHOT 3 (9-14s): ...
SHOT 4 (14-20s): ... [the best shot]
SHOT 5 (20-25s): ...
SHOT 6 (25-30s): ... [the payoff: answer the hook in one line]

ON-SCREEN TEXT: only the labels in quotes above, spelled exactly. No subtitles, no captions, no watermarks, no other text.

Rules for the prompt:
- Narration: 60 to 70 words in total, one or two short spoken sentences per shot. A 12-year-old must understand it.
- One simple action per shot. Describe what is visible, not what it means.
- Labels: at most 6 in the whole video, 1 to 3 words or one number each, in double quotes.
- Objects are plain and generic. If a person is needed, show only hands or a faceless figure.
- Keep the whole prompt under 3,000 characters.

Answer in this order:
1. The prompt in one code block, ready to copy.
2. This line: "Settings: Seedance 2.5 · Quality 480p Draft · 9:16 · 30s"
3. A caption for the post (2 sentences, using only facts from the video) and 5 hashtags.
4. This line: "If a draft comes out wrong, tell me what you saw and I'll rewrite the prompt."

When I describe a problem with a draft, change only what caused it and give me the full updated prompt again.

Here are the five hooks I got when I ran it:

- Your bank card has no battery. So how does it pay?
- How do headphones delete the sound around you?
- How does your phone know which way is up?
- Why does a torn QR code still work?
- How does GPS find you when your phone sends it nothing?

I picked number 1.

Your move: copy the prompt, paste it into Claude and pick your idea.

---

## Step 2: Generate Your Drafts

Where: Higgsfield. Time: about 3 to 4 minutes per draft.

Now you turn Claude's prompt into a video. You're making drafts first, so nothing here has to be perfect.

- Press Recreate this prompt on the example below. It opens Higgsfield's video generator with Seedance 2.5 already selected. To use your own idea, replace the text with the prompt Claude wrote for you.
- Click the quality button in the row under the prompt (it shows a resolution, such as 1080p) and choose 480p Draft. The yellow button changes to Generate Draft.
- Click the format button (16:9) and choose 9:16. That's the vertical format for Shorts, Reels and TikTok.
- Set the length to 30s.
- Find the small counter in the same row. Click the arrow at the end of the row if you don't see it. It shows how many videos you get per click. If it says 4/4, lower it to 1. Otherwise you make, and pay for, four videos at once.
- Press Generate Draft.

A few minutes later the draft appears in My generations, marked Preview · 480p.

### The example prompt

What it does: Generates the whole 30-second explainer in one go: six shots, a narrator, sound effects and six labels. The STYLE block at the top locks the look for every shot. It asks for no music on purpose, so you can add a sound from the platform's own music library when you post.

~~~text
STYLE (same in every shot): Vertical 9:16, 30 seconds, 6 shots. Premium stylized 3D explainer animation: clean CGI, not photoreal, not cartoon. Dark charcoal studio void, soft glossy floor reflection, faint haze. One hero object per shot, centered, soft studio lighting. Objects turn translucent like frosted glass to reveal the parts inside (x-ray cutaway). The invisible magnetic field is drawn as glowing electric-blue lines and rings; electric current is drawn as warm gold light. Thin white leader lines point to parts, with small clean white sans-serif labels. Slow, smooth camera moves only. No people, no faces, no logos, no brand names. Keep the top fifth of the frame empty.

AUDIO: One calm, curious male narrator in English, natural pace, voiceover only. Subtle sound design: soft whooshes, a low electric hum, one gentle confirmation beep at the end. No music.

SHOT 1 (0-4s): A plain matte black bank card with no text and no logos floats and slowly rotates. A leader line points to it with the label "NO BATTERY". Slow push-in. Narrator: "Your bank card has no battery. So how does it pay?"

SHOT 2 (4-9s): The card turns translucent like frosted glass. Inside, a thin copper wire coil runs around the edge in several loops and connects to a tiny square chip. Labels "COIL" and "CHIP". Camera orbits a quarter turn. Narrator: "Hidden inside the plastic is a thin wire coil and a tiny chip."

SHOT 3 (9-14s): A small generic payment terminal on a dark pedestal, side view. Electric-blue field rings pulse outward from its top like slow ripples. Narrator: "The payment terminal is always sending out an invisible magnetic field."

SHOT 4 (14-20s): The glass card lowers toward the terminal. A thin dimension line between them reads "4 cm". As the blue field lines pass through the coil, the coil lights up gold and the glow races around the loops to the chip. Macro tracking shot. Narrator: "Bring the card within four centimeters, and that field pushes electricity through the coil."

SHOT 5 (20-25s): Extreme macro on the chip as it lights up. Small gold pulses of light travel from the card back to the terminal. Label "ONE-TIME CODE". Narrator: "The chip wakes up and sends back a one-time code."

SHOT 6 (25-30s): Wide shot. A simple green check mark appears on the terminal screen. The card lifts away and its glow fades. A large clean number "0.5 s" appears beside it. Narrator: "All in under half a second, powered entirely by the terminal."

ON-SCREEN TEXT: only the labels in quotes above, spelled exactly. No subtitles, no captions, no watermarks, no other text.
~~~

### How to judge a draft

A draft looks soft because it's 480p. Ignore the sharpness. Check four things:

- The first 2 seconds. Would you stop scrolling?
- The labels. Are the words spelled right?
- The voice. Does the narrator finish the last sentence?
- The story. Does each shot show what the narrator is talking about?

Reference clips. Left: @speedy_devv. Right: @sparethoughtstudios.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/adb9f84e-6043-4515-9eb6-45c8e8074c61.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/73a25b3a-314c-4fa7-9e98-a006ef2853aa.mp4>)

Compare your draft with the two reference openings above. Both hook you in the first seconds, keep one large object in the frame and use one-word labels. If the object in your draft looks small, or a label is misspelled or shows up twice, generate again. The Claude prompt from Step 1 already asks for one large object that fills at least half of the frame and for short labels.

### If a draft is off

- Try again. Press Generate Draft once more. The same prompt gives a different video every time.
- Ask Claude. Go back to your chat and say what you saw, for example "the card is too small in the first shot". Claude rewrites the prompt.
- Misspelled labels: ask Claude for fewer, shorter labels.
- The voice gets cut off: ask Claude to shorten the narration to 60 words.
- The video came out horizontal: the format was still 16:9. Switch it to 9:16.

Your move: press Recreate, switch the quality to 480p Draft and generate your first draft.

---

## Step 3: Upscale the Winner to 1080p

Where: Higgsfield. Time: a few minutes.

You have a draft you like. Now make it sharp.

- Open My generations and click your best draft.
- On the right, press Generate in 1080p. The same button also appears when you hover over a draft in the grid.
- Wait a few minutes. The 1080p version appears in My generations.
- Open it and press Download.

Reference clips. Left: @sparethoughtstudios. Right: @speedy_devv.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/232f26b4-b0b7-431e-a677-bb6bdcfc74a6.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/6d305d22-cac6-467d-acfe-b239ed24179d.mp4>)

You get the same video, shot for shot, in full quality. Here's what to know before you press the button:

- The number on the button is the price. Turning a 30-second draft into 1080p costs 480 credits. If you have a free upscale, this is where you use it.
- Free upscales don't wait. You hold one at a time, you can use up to 5 a day, and each one expires after 1 day.
- Every 6th draft earns the next one. Drafts you make while testing ideas are not wasted: they add up to your next free upscale.
- Drafts don't wait forever either. You have 7 days to turn a draft into 1080p.
- The small arrow next to the button offers other options, such as 4K. You don't need them for this workflow.

Your move: pick your best draft and press Generate in 1080p.

---

## Post It

Your video is ready. Three things before you upload:

- Use Claude's caption. It wrote one for you in Step 1, with hashtags.
- Label it as AI. Turn on the AI label in the app you post from, and don't present the video as real footage.
- Add captions if you want them. Most apps can add them automatically. The prompt keeps the top of the frame empty, so they have room.

Then make the next one. Go back to your Claude chat, say "more" and you get 5 new ideas. Most of the time per video is waiting for the render.

A note on money: one of my explainer shorts reached 1.5 million views on YouTube Shorts, and that single video earned $260. Individual result. Most people earn less. What you control is how often you post, and with this workflow 5 to 10 explainers a week is realistic.

---

## Ready To Make Your Own?

Start right now: press Recreate. It opens Seedance 2.5 in Higgsfield with the example prompt already filled in. Switch the quality to 480p Draft, press Generate Draft, and your first explainer is rendering.

~~~text
STYLE (same in every shot): Vertical 9:16, 30 seconds, 6 shots. Premium stylized 3D explainer animation: clean CGI, not photoreal, not cartoon. Dark charcoal studio void, soft glossy floor reflection, faint haze. One hero object per shot, centered, soft studio lighting. Objects turn translucent like frosted glass to reveal the parts inside (x-ray cutaway). The invisible magnetic field is drawn as glowing electric-blue lines and rings; electric current is drawn as warm gold light. Thin white leader lines point to parts, with small clean white sans-serif labels. Slow, smooth camera moves only. No people, no faces, no logos, no brand names. Keep the top fifth of the frame empty.

AUDIO: One calm, curious male narrator in English, natural pace, voiceover only. Subtle sound design: soft whooshes, a low electric hum, one gentle confirmation beep at the end. No music.

SHOT 1 (0-4s): A plain matte black bank card with no text and no logos floats and slowly rotates. A leader line points to it with the label "NO BATTERY". Slow push-in. Narrator: "Your bank card has no battery. So how does it pay?"

SHOT 2 (4-9s): The card turns translucent like frosted glass. Inside, a thin copper wire coil runs around the edge in several loops and connects to a tiny square chip. Labels "COIL" and "CHIP". Camera orbits a quarter turn. Narrator: "Hidden inside the plastic is a thin wire coil and a tiny chip."

SHOT 3 (9-14s): A small generic payment terminal on a dark pedestal, side view. Electric-blue field rings pulse outward from its top like slow ripples. Narrator: "The payment terminal is always sending out an invisible magnetic field."

SHOT 4 (14-20s): The glass card lowers toward the terminal. A thin dimension line between them reads "4 cm". As the blue field lines pass through the coil, the coil lights up gold and the glow races around the loops to the chip. Macro tracking shot. Narrator: "Bring the card within four centimeters, and that field pushes electricity through the coil."

SHOT 5 (20-25s): Extreme macro on the chip as it lights up. Small gold pulses of light travel from the card back to the terminal. Label "ONE-TIME CODE". Narrator: "The chip wakes up and sends back a one-time code."

SHOT 6 (25-30s): Wide shot. A simple green check mark appears on the terminal screen. The card lifts away and its glow fades. A large clean number "0.5 s" appears beside it. Narrator: "All in under half a second, powered entirely by the terminal."

ON-SCREEN TEXT: only the labels in quotes above, spelled exactly. No subtitles, no captions, no watermarks, no other text.
~~~

Want your own topic instead? Copy the Claude prompt from Step 1 and you'll have 5 ideas in 2 minutes.

READY TO MAKE YOUR OWN?
GO!

<https://higgsfield.ai/ab/elshlz>
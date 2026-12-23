# Making LEYAK: Balinese folk horror built on one green ring

https://higgsfield.ai/@ubaykors1/blogs/making-leyak-balinese-folk-horror-built-on-one-green-ring

LEYAK – The Hunt Begins is my entry for the Higgsfield RUN:TIME hackathon, where one condition applied: something green has to appear on screen. It is a 90-second Balinese folk-horror short about a temple groundskeeper who finds a dark green akik ring in the monkey forest and slips it on. This post is about how it was made: the rules I set before generating anything, how I kept the cast consistent, a real prompt from the film, and the decisions that shaped the cut. Light spoilers ahead, so watch the film first.

## Start from a real belief

I wanted to put a real Balinese belief on screen. A leak is a person turned into a demon through black magic. I tied it to a very Indonesian object: the akik, a gemstone ring that many people believe carries a power of its own. Once the ring became the center of the story, the contest's mandatory green stopped being a checkbox and became the twist.

## One color rule carries the twist

Before any prompt, I wrote a color rule for the whole film:

- The ring is the only strong green in the film: one solid, dark green stone in antique silver, never neon.
- After the priest pulls the ring off, no green touches the husband again.
- The only other green is the eyes of the macaque, and they match the stone.






That last line is the reveal. When the macaque drops from the tree at dawn, you don't need dialogue to understand who the ring really belongs to. The color tells you. A strict rule like this also helps consistency: if green only lives in two places, you notice right away when a generation breaks it.

## Look rules before pixels

Every shot shares one look: 35mm film, Kodak 500T pushed one stop, heavy grain, deep blacks, no slow motion. Light tells the time of day, so the story stays readable even in fragments:

- Afternoon: warm gold in the monkey forest
- Dusk: red light in the village lane
- Night: torches and fire at the kecak ceremony
- Dawn: cold blue turning gold on the road home
- Coda: flat grey overcast at the beach

Culture is the texture, not decoration: carved pura gates, penjor, canang and gebogan offerings, poleng cloth, kebaya, udeng, the keris, the kecak circle and the melasti procession.

## Elements keep the cast consistent

Every character, prop and location became a reusable Element in Cinema Studio before I generated any video, so each prompt could call them by name:

- Characters: @suamikerja and @suamikecak (the husband at work and in ceremony costume), @istri (his pregnant wife), @jeromangku (the priest), @leak, @kera (the macaque)
- Props: @cincin (the ring), @keris
- Locations: monkey forest, village lane, temple courtyard by night, dawn road, ceremony beach

Stills and Elements were made with Nano Banana 2.1, Soul Cinematic and GPT Image 2.6 Flare. The project holds 233 assets in folders such as CHARACTERS, LOCATION, PROPS, TITLE, AUDIO and seven video folders, VIDEO G1 to G7, one per story block.

## A real prompt from the film

All video is Seedance 2.5. This is the prompt for the moment the priest pulls the ring off the leak's claw:

Single continuous shot, 4 seconds, no cuts. Extreme close-up of two hands in dim, flickering orange firelight, shallow depth of field, the long grey hair of the leak @leak hanging softly at the right edge of the frame. 0.0-1.0s: the clawed, dark, wrinkled hand of the leak trembles in mid-air; on its ring finger sits the ring @cincin, a thick antique-silver setting holding one smooth oval stone of solid, dark, matte deep green that gives off no light. From the left, the old, gentle, weathered hands of the temple priest @jeromangku, with the white cuff of his sleeve, enter the frame and take hold of the trembling claw. 1.0-2.8s: with slow, careful, deliberate fingers he grips the ring and slides it off the claw's finger, pulling it free; the claw resists, quivers, then goes slack. 2.8-4.0s: the ring now rests in the priest's open palm, the green stone dull and dark; beside it the leak's empty hand drops open and falls limply out of frame. Real hands, real skin texture, real weight. LOOK: 35mm film, Kodak 500T pushed one stop, heavy grain, deep blacks, warm flickering firelight, smoke haze, shallow depth of field. Photoreal, practical creature suit. Not 3D, not a cartoon, no slow motion. No blood, no wounds. No text, no words, no music. Exactly one ring in the whole shot; no green light anywhere.

What makes this prompt work:

- One continuous 4-second shot with timecoded beats, so the action happens in a clear order.
- Elements by name (@leak, @cincin, @jeromangku) instead of describing faces and props again.
- The ring described physically every time: setting, shape, finish, and "gives off no light".
- A fixed LOOK line repeated in every prompt of the film.
- Hard limits at the end: no blood, no text, no music, exactly one ring, no green light.

## Draft cheap, upscale only the keepers

That shot was generated as a 480p draft, and only the chosen take was upscaled to 1080p. Seedance Edit handled fixes. Across the seven video folders, more than 100 generations went into a 90-second film. My own clay previs animatics were used only as camera and blocking references, never as motion sources.

## Continuity rules I repeated in every prompt

- Exactly one ring, on the husband's right hand only, until the priest pulls it off.
- In the film the stone stays solid dark green and never glows. Only the poster shows it glowing.
- The wife always wears the same white lace kebaya, dark sash and brown batik sarong.
- Kecak dancers keep their hands on their knees: no raised kecak pose, and no cak chant in the soundtrack.

Models drift when a detail is left open. Writing the rule into each prompt costs a few words and saves regenerations.

## Show less, imply more

Violence is implied, never shown: no blood, no gore, and the keris strike never touches the body on screen. I also cut a third attack beat to keep the film inside its running time.

## Sound and edit

Music, narration, sound effects and ambience were all generated with ElevenLabs and kept in the project's AUDIO folder. The cut was done in CapCut with standard, non-generative tools only, with English subtitles for the narration. A few frames were cleaned with a simple non-generative paint-out to remove an unwanted ring glow.

## Title and cover

The title logo and the cover poster started from my own designs and were finished with GPT Image 2.6 Flare. The title animation is a Seedance 2.5 clip that runs from a black start frame to the title card: carved, cracked stone letters with a fiery reveal.

## The short version

- Pick one real belief and one object that carries it.
- Turn the contest's constraint into the twist.
- Write color, look and continuity rules before the first prompt, then repeat them in every prompt.
- Build Elements first, generate video second.
- Draft at 480p, upscale only the takes you keep.

Every prompt and generation is in the open project, so you can see exactly how each shot was built: watch LEYAK and open the full project. Remix it, borrow the rules, and tell me what you would change.

<https://higgsfield.ai/@ubaykors1/projects/@id__84a7c941-221c-4198-bae6-a6f477d027bb>

This write-up was drafted with an AI assistant from my project notes. The film, the story and every creative decision are mine.
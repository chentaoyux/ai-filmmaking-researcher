# Making MA'AM: a 90-second drama built in 48 hours

https://higgsfield.ai/@designer0/blogs/making-maam

MA'AM is my entry for Higgsfield RUN:TIME, a 48-hour solo hackathon with one condition: something green has to appear on screen. It is a 90-second drama about a 911 dispatcher and a caller trapped in a wrecked car on a rainy night. This post is about how it was made, what worked and what I would change. No spoilers.

## Script first, pixels later

I did not generate a single frame until the script was locked. The whole film is about 100 words of dialogue, so every line had to earn its place. With AI video a single shot is cheap. A late story change is not: it quietly kills shots you have already made.

Before any prompt, I wrote rules for the film:

- We never see the speaker, only the listener.
- Close fragments only: an ear, an eye, a hand, breath in the light of a phone.
- Only screens give light. Cold monitor glow in the call room, green phone backlight in the car.
- Green belongs to one character and to nothing else.

Rules like these sound restrictive, but they solve the hardest problem in AI film for you, which is consistency. If you never show the whole room, the room cannot change between shots.

## Cast and locations before any video

Every character got a reference sheet first: full body, flat light, neutral face, one costume per sheet. The two locations and the phone got the same treatment. Faces were cast in Soul Cinematic, stills and edits went through Seedream 5.5, Nano Banana 2.1 and GPT Image 2.6, and all the video is Seedance 2.5. Only when the sheets were approved did I start on video.



## The screen is a prop

The dispatch monitor is on screen for only a few seconds, but it carries a lot: a date, a clock, a call number, a location. I designed it as a still first, so the text would be exact, and treated it like any other prop. If you watch the film, read it. The numbers are not random.



## 55 video generations for 90 seconds

All the video was made in Seedance 2.5, 55 generations in total. A few habits kept that number low:

- One action per clip. Anything with two hard beats was split into shorter shots.
- Drafts at low resolution first. Only the selected takes were upscaled with the Higgsfield upscaler.
- When a take failed twice, I rewrote the prompt instead of re-rolling the same text.
- What the model struggles with stays off screen. The crash itself is never shown. You get cracked glass, rain and a face, and the sound does the rest.



## Sound is half the film

Because we never see who is speaking, the voices carry the story. The caller's lines were generated in Seed Audio and laid in during the edit. Nora's voice comes from the Seedance takes themselves. The music is ElevenLabs. A few effects, such as the siren, the console chime, the click of the line and a heartbeat, were synthesized in the mix.

Subtitles use two colors: off-white for Nora, pale green for the caller. You always know who is talking, even when the picture stays on the other person.

## Post is where it becomes a film

Editing, color grading, grain, the sound mix and subtitles were all done after generation. The grade is dark and low in saturation, so the only strong color left in the frame is green.

Post is also where continuity gets fixed. A cut on the caller's cheek had to sit in the same place in every shot. One line on the monitor had to change from "UNIT: ---" to "UNIT: M-9 EN ROUTE". Nobody notices these things when they are right. Everybody feels them when they are wrong.

## The cover took three rounds

My first posters looked like every other AI poster, and the faces did not match the film. The fix was simple: use real frames from the film as references. The final idea fits in one image. Nora's eye, and in it the person she will never see.

Below are two of the directions I threw away, and an early handwritten version of the title before it became a quiet serif.



## Working with an AI assistant

I worked with Claude connected to Higgsfield through MCP. The decisions were mine: the story, the casting, which take lives and which one dies. The assistant helped draft and tighten prompts, kept the project folders in order, and helped assemble the edit and the mix. Every prompt and every generation is public in the project, so you can see exactly how each shot was built.

## What I would do differently

- Some viewers only understood the ending on a second watch. I like a quiet ending, but in 90 seconds one more beat on the key detail would have helped.
- One viewer suggested wider shots inside the car. The tight framing was on purpose, to feel trapped, but a couple of wider angles would have given the scene more rhythm.

## The short version

With AI, a single shot is cheap. What takes the time is deciding what stays in the film. I have spent more than ten years designing posters, and it turned out to be the same job: where should the eye go first?

MA'AM is 90 seconds long. Watch the clock on Nora's monitor. Read the date. Look at the photo on her desk.

Thank you to everyone in the RUN:TIME community who watched, commented and left honest notes. You made the film better, and you made the week better.

Watch MA'AM and open the full project

<https://higgsfield.ai/@designer0/projects/@id__f3151758-123f-48e4-86f8-001d3655936d>
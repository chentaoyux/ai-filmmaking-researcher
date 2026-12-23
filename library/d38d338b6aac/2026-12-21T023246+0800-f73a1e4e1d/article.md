# GAISEKAI: how I made an 87-second anime trailer with a story, and what it cost

https://higgsfield.ai/@jehred1990/blogs/gaisekai-how-i-made-an-87-second-anime-trailer-with-a-story-and-what-it-cost

Hi, I'm Ben, from Belgium. GAISEKAI is my entry for RUN:TIME Sakuga: a fake isekai trailer where the legendary hero is a lost Belgian tourist. It runs 87 seconds, has about fifty shots, six voices and one punchline. I'm a beginner, and it took me three days and a little over 30 hours.

I only started working with generative AI less than two weeks ago. What I bring is a love of cinema, which I try to apply shot by shot, and a previous job analysing production problems in industry. Nothing to do with video, but it taught me one habit that turned out to matter most here: when something fails, find the cause before you try again, instead of piling up failed generations.

## What it took

- 87 seconds, about 50 shots
- About 290 generations and about 700 credits, early tests included

Still images: Seedream 5.5 (about a third of the credits). Video clips: Kling 4.5 Preview (about 40%). HD pass: Bytedance Video Upscale (about 4%). Audio: ElevenLabs voices and music on Higgsfield, plus a few video clips generated only to get a voice (about 22%). Time: 3 days, a little over 30 hours.

Most posts here show one great shot. This one is about the other problem: making fifty shots feel like one film. Here is the method, step by step.

## Step 1. Write the film before you generate anything

I wrote the script, every line of dialogue and a shot list with timings first. Each shot got a code, a duration and one sentence saying what it is for. If a shot had no job in the joke, it was cut on paper, where cuts are free.

## Step 2. Lock your characters with reference and expression sheets

Before any animation, I made reference images for every character, prop and set. Then, for the hero, a sheet of the six expressions the story needs: caught off guard, backup idea, clumsy focus, aiming, deadpan, shrug.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NB7REPjtQ01k1BFzUCg6JfnQmy%2Fa0d573bf-ed7b-4733-ad2c-1fe35ff95858.jpg&w=1280&q=85>)










Every later image starts from these sheets. That is what keeps the same face from the airport to the last shot.

## Step 3. Make a start frame and an end frame for every shot

Kling 4.5 starts on the exact picture you give it. So I treated each shot like a key-pose animator would: one image for where it starts, one for where it ends, and I checked both carefully before animating.

The rule I learned the hard way: a bad detail in the input never fixes itself. It just gets animated.

## Step 4. Direct the camera with numbers, not adjectives

"Low angle, dramatic" gives a different result every time. So I had a small camera planner built: Claude wrote it to my specifications. I place the characters and the camera on a top-down map of the set, pick the height, tilt and lens, and it writes the camera part of the prompt for me, for the first and the last frame.






[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NB7REPjtQ01k1BFzUCg6JfnQmy%2Fff706ef9-1ef6-454f-8939-1f3912dad4a9.jpg&w=1280&q=85>)







A piece of what it writes for the invocation shot: "CAMERA MOVE, one smooth continuous move from the first to the last frame: dolly forward 1.8 m; tilt 4° up. FIRST FRAME - camera 0.40 m above the ground (at knee height), tilted 10° upward (low-angle shot), 24 mm wide-angle lens. The horizon line sits 72% down from the top of the frame. The tourist: middle ground, centre of frame (50% from the left edge), about 5.2 m from the camera, facing the camera, framed full length."

With positions, distances and a horizon line, two generations of the same shot finally agree with each other.

## Step 5. Give hard shots a perspective guide

The HEADSHOT letters fly across the square in perspective and then fall. Describing that in words failed. What worked was a plain guide image: a grid floor, a block for the target and the letters laid out in the right perspective, used as the layout for the real frames.

Left: the guide. Right: the start and end frames generated from it.

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3NB7REPjtQ01k1BFzUCg6JfnQmy/9c8ce6b5-e960-47af-8113-dfce528f38f6.jpg>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3NB7REPjtQ01k1BFzUCg6JfnQmy/9dd60041-2e20-46ca-a706-bdfaa39dc48e.jpg>)

And this is the sound I recorded with my mouth to time this shot. More on that in the Sound section below.






[AUDIO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3NB7REPjtQ01k1BFzUCg6JfnQmy/3636d820-e5b4-402d-b1f6-5c48e80d96a7.mp3>)







## Don't underestimate Paint!

When a generated image has only minor flaws (a hand or a prop in the wrong place, or the wrong object altogether), I don't reroll it. I fix it roughly by hand first:

1. In Paint, cut out the element that is wrong, leaving a wide white outline around it. No need to be clean.

2. Put it back at the right size and in the right position on the image.

3. Give this rough collage back to the image model, with the empty set as a second reference, and simply ask it to repair the image.




The model is much better at cleaning up a clumsy collage than at guessing a position from words. The final image is still generated, you just showed it where things go. I already used this trick on my previous project.

A simpler variant, when nothing needs to move: just erase the part that is wrong with a white patch and ask the model to redraw only that. In the example below, both hands were wrong, so I blanked them out and asked for the fix. The two techniques complement each other.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NB7REPjtQ01k1BFzUCg6JfnQmy%2Fef6bc4be-ab5e-424a-a410-b6335af4adf7.jpg&w=1280&q=85>)







## Step 6. Draft cheap, then pay for quality

Every shot was first generated as a low-resolution draft. I only spent credits on the HD pass once the motion and the acting were right. That made it affordable to throw away most takes: about 290 generations for about 50 shots.

I directed the edit. Claude assembled it with scripts (ffmpeg and OpenCV) from my HD clips, while I made the calls. I only used DaVinci Resolve to reorder a few shots, and Claude used my exported timeline for the new order. Subtitles exist in French, English and Japanese.

## Sound: sync to the shot, not to the clock

Voices, narration and music were generated separately from the picture, then placed in the edit. Three habits kept them in sync:

- Every sound and every subtitle is placed relative to the start of its shot, never at an absolute time. When a shot gets shorter or moves, its sound and its subtitle move with it.
- The gag is timed by ear. For the headshot, I simply recorded the sound effects with my mouth, in the rhythm I wanted, and Claude timed the cut on that audio file. Then I listened and gave the exact moments, down to a tenth of a second, until the "Boum" landed.
- Small fixes beat regenerating: a slight speed change on a line, a short fade at each cut, the music lowered under dialogue.

## Step 7. What went wrong

- Timing the gag. The "Boum" and the shot had to be tightened in the edit several times before the joke landed.
- Transitions between two shots of the same action needed several attempts, and in one case I joined two takes.
- Small details drift: a logo, a halo, a hand. I checked every start and end frame for them before animating.
- Fast cutting. A generation lasts at least 3 seconds, so you cannot frame each shot of a rapid sequence one by one with a start and an end frame. For those, I had to switch to reference mode, describe the actions in order and ask the model for sakuga-style cuts inside a single generation. You give up exact framing and get the rhythm in return.
- The truck. A big object moving fast, a camera move and parallax in the background: I could not get all three under control with a start and an end frame. The truck shot went through the same route as the fast cuts: reference mode, actions described in order, sakuga-style sequence. 






[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NB7REPjtQ01k1BFzUCg6JfnQmy%2F1bab7ba8-ecec-40e8-baeb-f2a3beb5bd37.jpg&w=1280&q=85>)







## What I would tell another beginner

- The story is the cheapest part to fix. Fix it first.
- Prepare the input. Reference sheets, start frame, end frame.
- Give the model measurements for the camera.
- Draft small, upscale last.
- Don't be afraid to compose in the edit. A failed clip often holds one good element you can reuse. And you can generate only the piece a scene is missing. For one shot, I generated just the hero's head turning to the right on a green background, then keyed it into another video.

The film with English subtitles: https://youtu.be/rHjHQvrS_L4 - Honest feedback is welcome, on the story first, then on the method.

<https://youtu.be/rHjHQvrS_L4>

Updated on December 20 after a review and corrections with Claude: the number of shots, the description of the edit, the number of voices and the credit breakdown.
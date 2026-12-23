# HOW TO MAKE AI FOOTAGE LOOK LIKE BODYCAM, NOT A MOVIE

https://higgsfield.ai/@graphicchamp/blogs/bodycam-look-ai-footage

The fire looked too good. That was the problem.

I was building a warehouse fire that was supposed to look like it was filmed on a camera clipped to someone's chest. What came back was a movie poster. Golden flames lined up along the beams. A camera that glided. Smoke that looked placed by an art director. Every frame was gorgeous, and that's exactly why none of it was believable.

"Realistic" didn't fix it. To these models, realistic still means pretty.

What fixed it was describing everything that's wrong with the camera instead of asking for quality. And a bodycam has plenty wrong with it.

Real body-worn camera footage, mounted at chest height: ultra-wide fisheye lens with strong barrel distortion, curved edges, horizon tilting and bobbing with every step, heavy video compression with blocky artifacts in the dark areas, rolling-shutter wobble on fast movement, auto-exposure pumping when flames flare up, highlights blown out, shadows crushed to black. Not cinematic, not a render, not CGI.

That paragraph is the whole look. The fisheye bends straight roof beams into curves. The camera rides on a body that's breathing and walking, so the frame rocks instead of gliding. The cheap encoder turns dark corners into mush. When a flame jumps, the exposure panics and the whole frame dips for a beat. Write each of those down and the model gives up on making it pretty.

Keep the last sentence. Without it, the movie shine creeps back in.

Height is the one almost everybody misses. A bodycam isn't at eye level, it's at the sternum. It looks slightly up at doorways and faces, and the wearer's own body keeps getting into the frame. I added gloved hands and forearms occasionally entering the bottom of the frame, and that did more than all my style words put together.

Light is simpler than people make it. Name one source and let the rest go dark: only the fire, warm orange falling off into near-black, red and white emergency lights strobing across wet ground. Leave it unnamed and the model will quietly invent a key light from nowhere.

AI fire has its own problem. It traces edges like a neon sign, and real fire never does that. Mine got patchy, ragged flames, never outlining edges, then all the mess that comes with it: embers, sparks, ash, heat shimmer, steam rising off wet cobblestones.

The explosion was my favourite panel. The frame jolts and spins as the wearer is knocked back, sky and ground swapping places for a second. There's no camera operator here, just a body, and the body's flinch becomes the camera move.

If your model does sound, lean into it. Bodycam audio is terrible in the best way: muffled roar, heavy breathing right on the mic, jacket fabric scraping it, boots on wet stone, sirens somewhere far off. No music.

Then the text. Real bodycams burn a timestamp and ID into the corner, and AI turns that into gibberish every time. So I prompt no text, overlays, badges, logos or numbers anywhere and add a clean timestamp in the edit if I really want one. And never real agency names or insignia. It's a made-up fire, so it shouldn't pass as an official recording.

The skeleton:

[SUBJECT + LOCATION]
Real body-worn camera footage at chest height: ultra-wide fisheye,
strong barrel distortion, horizon bobbing and tilting with each step,
heavy compression with blocky dark areas, rolling-shutter wobble,
auto-exposure pumping, highlights blown, shadows crushed.
Wearer's gloved hands occasionally enter the bottom of the frame.
Not cinematic, not a render, not CGI.
Light: only [real light source], falling off into near-black.
Real [subject] physics: [how it actually behaves, mess included].
Camera reacts: [jolt / spin / knocked back] when [event].
Sound: breathing close to mic, fabric rub, footsteps, [ambient]. No music.
No text, overlays, badges, logos or numbers anywhere.

The cover image is my test run: six bodycam frames of the same warehouse in a 3×2 sheet, made in Seedream 5.5 with exactly this structure. That one image then goes into the video model as the location reference, so every shot keeps the chest-height look.





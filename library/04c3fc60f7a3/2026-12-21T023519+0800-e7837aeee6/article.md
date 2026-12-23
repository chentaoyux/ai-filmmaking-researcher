# Muse 2.0 on Higgsfield: How to Use Meta's New Image and Video Models

https://higgsfield.ai/@slowjow/blogs/muse-2-0-on-higgsfield-how-to-use-meta-s-new-image-and-video-models

Meta's Muse 2.0 model family is now on Higgsfield, and it comes in two parts. Muse Image 2.0 handles text-to-image, single-image edits and multi-image composition. Muse Video 2.0 handles text-to-video, reference-based generation, and editing or extending an existing clip. If you followed Higgsfield Arena, you may have already voted on it: the video model was tested there before launch under the codename "Black Swan."

Here is what each model does, how to set it up, and the prompting habits that Higgsfield's own early tests say get the best results.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_310Dfv2yNeay9vNRIUUxUKg4804%2Ffbdeb53a-1361-4b90-9c00-db4842efa4bd.png&w=1280&q=85>)

## Muse Image 2.0 at a glance

- Modes: Text-to-image, Edit (one image) and Composition (2 to 10 images).
- Quality: 1K by default, or 2K. There is no 4K, so use Higgsfield's Upscale tool if you need a bigger file.
- Aspect ratios: Auto, 1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3, 4:5, 5:4 and 21:9.
- Batch size: 1 to 4 images per run.
- References: Up to 10 images in PNG, JPEG, WebP or GIF, each up to 50 MB.
- Output: PNG, in about 5 to 15 seconds per image.

According to Higgsfield's tests, the image model is strongest at faithful edits that keep faces, lighting and composition intact, and at small local changes. It also does well with consistent new angles, Soul image inputs, film and handmade looks, readable text and layouts, and character sets. Its weak spot is short prompts, which tended to come out flat and ad-like.

## Muse Video 2.0 at a glance

- Modes: Text-to-video, References, Edit and Extend.
- Length: 4 to 30 seconds, 5 by default.
- Quality: 720p MP4.
- Aspect ratios: 16:9 (default), 9:16, 4:3, 3:4, 1:1 and 21:9.
- Audio: Always on, including character voices.
- Prompt length: Up to 32,000 characters.
- References: Up to 20 images, 5 videos and 5 audio files. Each video must be at least 4 seconds, with 30 seconds maximum combined.
- Edit and Extend: Both start from one video of at least 4 seconds. Edit can also take reference images; Extend takes nothing else.

The video model shines at acting: expressive delivery, consistent character voices, realistic camera behavior and readable on-screen text. Action scenes and object handling were harder, with faces and bodies sometimes drifting. That tells you where to point it first: dialogue scenes, talking characters and slower cinematic moments.

## Pricing right now

Muse Video 2.0 has promotional pricing until December 22, 2026, at 1 credit per second of generated video. Higgsfield's post does not list Muse Image 2.0 pricing, but both models show the credit cost on the Generate button before you confirm.

## How to make an image with Muse Image 2.0

- Open Image and select Muse Image 2.0.
- Click + in the prompt bar to add references. For an edit, upload the image you want to change here first. Only use images you own or have permission to use.
- Write your prompt. For a new image, describe the lighting, the style and the concept. For an edit, describe only what should change.
- Set the aspect ratio, quality and batch size.
- Check the credit cost on Generate, then click it.
- Find your results in the Image section and in Assets.

## How to make a video with Muse Video 2.0

- Open Video, select Create Video, and choose Muse Video 2.0 in the left control bar.
- Pick a mode: References, Edit video or Extend video.
- Upload the references that mode allows.
- Write your prompt and tag references with @.
- Set the duration and aspect ratio.
- Check the credit cost on Generate, then click it.

You can also save your own Muse Video 2.0 preset or start from one in the preset library.

## An example prompt to start from

Higgsfield's tips favor concrete over long: who, where, what, where the light comes from, an ordered chain of actions, a clear camera position, and short quoted dialogue. Here is a prompt I put together following those rules for a 10-second, 16:9 clip:

A woman in her 60s in a small bakery before dawn. Warm light from the open oven on her left, the rest of the room in blue shadow. She pulls a tray of bread out, sets it on the counter, wipes her hands on her apron, then looks up at the camera and smiles. Camera at counter height, slowly pushing in from across the room. Shallow depth of field, the window behind her soft. She says quietly, in a tired but happy voice: "First batch is always the best." Sound: oven door creak, tray on wood, a radio playing low in the background.

Notice there is no "masterpiece, 8K, ultra detailed." The post says quality buzzwords like that tend to make results look plastic.

## Tips from Higgsfield's early tests

For images

- Always name the light, style and concept. Without them, images can come out overexposed.
- For cinematic frames, have an assistant such as Claude study film stills and write their light and mood into your prompt.
- Be precise about the task. When blending faces, for example, give the proportion of each face.
- If the content filter rejects a prompt or upload, rephrase or try a different reference.

For video

- Show emotion through physical action instead of naming it. Naming an emotion can produce stock acting.
- Keep the action chain short. Too many actions and the model starts inventing or dropping some.
- Set the camera by its position and whose point of view it takes.
- Describe sound explicitly, and write the prompt in the language you want spoken, since the video follows the prompt's language.
- Time codes work: the model can follow them to within about half a second in a single shot, even across 30 seconds.
- For multi-shot clips, use 3 to 6 timed shots for 15 seconds, or up to 17 shots for 30 seconds. Give each shot its look, camera, rules and sound.
- For video-to-video, name the source camera and keep prompts under about 1,500 characters.
- For animation, describe both the visual style and the style of motion.
- Run several takes. Results vary between runs.

For cinematic work, Higgsfield suggests starting from film-style keyframes, such as Soul 2 or Soul Cinema images built from film-still references. Muse Video 2.0 can pick up director, cinematographer, camera, lens and film-era styles, and carry color over from a film reference.

## Who should try it

If your work leans on characters who talk, react and stay consistent from shot to shot, Muse Video 2.0 is worth testing this week while it costs 1 credit per second. If you mostly edit existing images and need faces and lighting to survive the edit, Muse Image 2.0 is the one to try first.

## Sources

- Higgsfield blog, "Introducing Muse 2 on Higgsfield: Meta's New Image and Video Model Family" (Dec 16, 2026)
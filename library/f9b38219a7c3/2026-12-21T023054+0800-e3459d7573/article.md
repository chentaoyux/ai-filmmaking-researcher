# Higgsfield AI Filmmaking Pipeline: The Masterclass Breakdown

https://higgsfield.ai/@mat_consultinglab/blogs/higgsfield-ai-filmmaking-pipeline-the-masterclass-breakdown

Full replay of the live on YouTube: youtube.com/live/38f14vHSCFo. Timestamps in brackets point to it.
The six Claude skills Adil used in the live are free to download from his post: Free Higgsfield Skills for Live Workshop Practice https://higgsfield.ai/@adilinthewildtempo/blogs/free-higgsfield-workshop-skills


<https://www.youtube.com/live/38f14vHSCFo>

<https://higgsfield.ai/@adilinthewildtempo/blogs/free-higgsfield-workshop-skills>

On December 16 Higgsfield ran a five-hour live masterclass: how the team made Arena Zero Act 2, followed by a scene built live for their next film, Rave. Most of it is worth watching, but five hours is a lot. This is the breakdown: the rules, the techniques, which model does what and why. Not the exact numbers of that one production (they generated 100 faces for one character; the point is not "generate 100", the point is how casting works).

## The pipeline in one line

Script, then assets (characters, locations, props), then a shot list, then an LLM turns the shot list into a long structured prompt, then you generate takes, then you edit. Same as a traditional production, with one extra step in the middle: in AI film the asset step replaces casting, costume design and location scouting. [34:00]

## 1. Assets before video

Run the same prompt twice without references and you get two different people in two different bars. No consistency means no film. Every character, location and recurring prop gets its own image first. [36:04]

- Anything that shows up in more than two shots gets its own image. Weapons, a jukebox, an earpiece. [37:07]
- Save every asset as an element and call it with an @tag in the prompt, so you never re-upload. [37:07]
- Name versions the way a script supervisor would: Leo_original, Leo_flamethrower, Leo_chainsaw, or V1, V2. You will need to find them again. [53:00]
- Around 70% of the video's quality comes from the input images, the location above all. The video model doesn't fix a bad input, it spreads it into every frame. [38:13]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F662f1989-cd75-40f1-b26b-0efa69d7a10d.jpg&w=1280&q=85>)

## 2. Images: three steps, two models, one job each

- Describe what you want to the LLM in plain words, the way you'd brief a producer. It writes the long image prompt (they can run to thousands of characters). [41:24]
- First look in Soul (Soul Cinema or Soul 2). It gives a cinematic still by default, from a short prompt.
- Every change in Seedream 5.5. It edits what you ask and keeps the textures of the original.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2Fb77537cd-bd70-4a97-80c4-f2f9abc047f4.jpg&w=1280&q=85>)

Why not one model for everything: each image model leaves its own fingerprint, and that fingerprint carries into the video. GPT Image makes edges and lashes sharper than a real lens would; Nano Banana makes skin rubbery, with flat light and faces that drift toward a generic one. Soul is the base for anything cinematic. [40:20] [1:25:08]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F1f06d404-d8ee-4870-9481-15947c611f38.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F1496def5-57aa-4e67-95c0-08903ab7bf24.jpg&w=1280&q=85>)

### Edit in one pass, always from the original

Five edit passes on the same image (add glasses, change eyes, change hair) destroy the skin texture. Undo them one by one and you don't get the original back. One pass per edit. Not happy? Go back to the original and edit that. [50:55]

For small fixes (a stray object in the background), make the fix as a separate edit and mask it onto the original instead of re-rendering the whole frame. [42:26]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F882d6810-9885-4300-a3fc-d89d147d8462.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F0b5179d7-d996-4755-a678-13573466bcaf.jpg&w=1280&q=85>)

## 3. Locations

### What makes a location good

Three checks before you stop iterating: [43:28]

- Motivated light. Every bright area needs a source you can point to (a window, blinds, a monitor). A lit corner with no source is slop, and it ruins the video.
- An anchor. At least one big object (a couch, a truck, a stage) so you can block the scene in words: "Leo stands to the right of the couch".
- A three-quarter angle. Shoot the space from an angle, not dead on: more depth, more of the room visible, less for the video model to invent.

Then build a reverse (back) view of the same space, and test the location in video before using it: a few shots from different angles, checking that objects stay put, light stays consistent and textures don't jump. [42:26]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F7a4f38bb-58ac-46cd-b1a5-9957fe832674.jpg&w=1280&q=85>)

### The material swatch technique

This is the part that isn't written anywhere else. Image models that are good at layout (Seedream, Nano Banana Pro, GPT Image) get textures wrong: oversharpened or plastic. Soul gets textures right. So the location is split into two jobs: [2:35:58]

- Build the layout in grey clay with Seedream 5.5: the set, the objects, the composition, no textures, no color. Generate a handful of options (Seedream costs more than Soul, so fewer) and pick one.
- List the materials in that layout and generate a texture swatch for each one in Soul: sand, rusted metal, painted panels, cables, stones, wall paintings.
- Regenerate the location in Seedream 5.5 with the clay layout plus all the swatches as references.

The result keeps the composition you chose and gets real surfaces: textured sand, rust where metal would rust, dust settled over old paint, light that matches the shadows. [2:52:20]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2Ff8193f73-eaff-44dc-8ec4-37d9921de7c5.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2Fa5227adc-03ea-435e-a1e2-b826173cbe8a.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F9d4ba256-dbd1-43eb-9b6c-4db875502764.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2Fd57b8eb6-468b-4c87-842d-1404fe675fb0.jpg&w=1280&q=85>)

Then the usual check: a short test clip with the character in the location (a close-up and a wider walking shot). You're not judging the directing, only whether face, location and light hold from shot to shot. [2:54:25]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F57742c55-ef9e-4848-99ba-9c5a8401f2b9.jpg&w=1280&q=85>)

## 4. Characters

### Casting is a selection, not a single prompt

Images are cheap, so casting works like real casting: generate many face options from a short description, close-up only, on a grey background, and pick. Don't over-describe at this stage unless the director has precise requirements (age, ethnicity, a birthmark on the left cheek). [1:42:03]

Then wardrobe separately, same logic: many outfit options on grey, from a short description of the world. Pick one. [1:55:00]

Then combine face and outfit into the character sheet in Seedream 5.5, at the highest resolution available (4K). Sheets and locations always at maximum quality: the video model has more to work with. [2:07:52]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F3a83e921-85e2-4421-9cfc-6b02e50c80f5.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F174ad2f7-1ffa-4c87-96f7-1e666d1bc713.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F9c6da4b9-702c-4742-8661-8b6f0ccb41d4.jpg&w=1280&q=85>)

### The sheet that works

- Neutral grey background, so nothing from the background ends up in the video.
- One face close-up and two full-body views (front and back) cut at the neck. The small face in a full-body panel is low resolution; in wide shots the video model grabs it and the face changes from shot to shot. Remove it and the model has only one face to use. [45:36]
- Imperfections on purpose: an asymmetric face, real skin, light with depth. Perfect symmetric faces are what triggers the uncanny valley. [47:44]
- Few panels. The 15-panel sheets you see online confuse the model: which of the 15 faces should it use? [2:24:02]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F09f55413-df2b-47cd-aee3-6c828389aa3a.jpg&w=1280&q=85>)

### One sheet per state

Generations have no memory of earlier scenes. If the character loses an arm, gets a scar or changes clothes, that state gets its own sheet and its own name, and from that point of the story onward only that sheet is used. It's the script supervisor's job, done with elements. [48:47]

A new outfit for the same character is built from the original face image, not from the finished sheet: editing an already edited image adds a second layer of slop. [2:40:15]

### A character is a video

The step up from the image sheet: a short video ID with two panels on grey. A close-up where the character speaks, and a full-body view where they turn around without speaking. It carries the face, the expressions, the voice, and any signature move (a way of drawing the blades, a laugh). [1:01:22] [2:20:43]

The voice is designed, not picked from presets: describe the person behind the voice (calm, collected, witty) instead of pitch and speed, generate a few options from scratch with Seed Audio 1.5, choose, and use it as input for the video ID. [2:14:11]

An honest note from the live: with Seedance 2.5 the built-in voices had become generic, so a separate voice was essential. With the newer model they tested (Happy Wan) the invented voices were good enough that the audience preferred the version without voice input. The rule depends on the model: test it, don't freeze it. [2:28:29]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F64ccf764-15f7-4849-b865-73628f153845.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F75b15727-5c87-4f63-a3bf-0e0c610afa95.jpg&w=1280&q=85>)

## 5. Directing: the shot list comes first

Four shot sizes (extreme wide, wide, medium, close-up) alternated through the scene; angles (low, high, three-quarter, long lens) chosen on purpose. [55:05]

Every shot in the list has four fields: size and angle, what happens, the line, the seconds. If you can't fill one of them, the shot isn't ready to generate. [57:11]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F58e4668f-eb85-4158-865e-743be4192a83.jpg&w=1280&q=85>)

- Fit the shots to the model's maximum length. Seedance 2.5 does up to 30 seconds per generation, Happy Wan up to 45. If the shots don't fit, split them across generations and join them in the edit. [58:14]
- A generation is a take on set. You won't use all of it and you'll rarely nail it on the first try. Most of the creative decisions happen in the edit. [1:00:20]
- Two takes of the same multi-shot generation can be intercut: with the same assets, shot 1 from take A and shot 3 from take B cut together cleanly. In the live, a 7-shot sequence came out of two generations. [4:28:27]
- Edit as you go. Put every take on the timeline right away instead of generating everything first: you see what's missing. [4:24:57]

### What you give the LLM

The request that becomes the video prompt: which model, how many shots, how long each one, who and where with @tags, what happens, the lines in quotation marks, and the tone ("quiet and unhurried"). The LLM, with shared skills, writes a prompt of 6,000 to 10,000 characters. The whole team uses the same skills so every shot is directed the same way. [1:10:57]

- Acting: give the emotional context, not the muscles. With the newest models, "he just lost his job" works better than describing which muscle twitches. [4:11:48]
- If you prefer drawing, give the storyboard to the LLM to write the prompt, not to the video model as an input. [4:09:42]
- Start frames are an old workflow: assets plus reference-to-video. [3:00:02]

## 6. When words aren't enough



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2Fcde6fc69-d882-4cb5-af1b-68b02e99e345.jpg&w=1280&q=85>)

- Grey-box previs as video input. For a camera move or a blocking you can't get from a prompt (they needed 40 tries on one move), build it with grey blocks in Blender or three.js, render it, and give the render to the video model. [1:04:31]
- Direct the previs, not the video model. In the live, the first previs had the bike going the wrong way and the camera too close to the mountain: they fixed the previs, then generated. [4:44:57]
- Whatever you put in the previs, the model copies. Purple lines drawn on the mountain came back as an inconsistent texture. Leave out the details you want the model to invent. [5:10:22]
- Handheld feel: move a phone as the camera inside the Blender previs (an in-house app for now, announced as a future product). [1:09:50]
- A video of how an object works. A jukebox whose pearls changed in every shot became consistent once a short "how it works" clip was used as input whenever it appeared. [1:05:36]
- A top-down map. Give the location image to the LLM, ask for a top view with the anchor marked, draw the camera path on it (or sketch it on paper) and use it as input. [1:05:36]
- A two-second context shot for blocking. Open the generation with a wide shot that tells the model who sits where, then cut to the close-ups. You throw away those two seconds; the other 28 keep placement, location and light consistent. [1:07:42]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F70ed0983-4607-446c-b6e4-a41d41d94c29.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F5986f854-aed9-4c9e-8258-d3ac813f9160.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F380f43ae-020b-41ec-90e9-bcb0c03a54e5.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F5f1e6bc4-9e51-4352-b43f-e1257bb7a0ce.jpg&w=1280&q=85>)

## 7. Slop, and how to fix it

Slop is whatever gives the generation away. [1:19:48]

It has three levels, and you fix from the bottom up: [1:20:51]

- Integrity: morphing, broken physics, size drift, contact that doesn't happen. If this is broken, no amount of directing saves the shot.
- Logic: cause and effect breaks. A hit leaves no trace, a wound disappears in the next shot, light comes from nowhere.
- Cinema: everything is technically fine but you don't believe it. Blocking, acting, framing, light, a generic look.

In images, the tells are: flat light everywhere, plastic skin, oversharpening, mush in fine details, no depth of field (foreground and background equally sharp), a CG or game look. And neon and cyberpunk palettes read as AI by themselves, however good the image. [1:23:00]

When a shot fails, name what broke (the asset, the prompt, a forgotten state) and change one thing at a time. [1:26:11]



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2Fea90e22e-0536-4498-8979-b5903fa7ab7f.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3EiASBkEAs5YZ6I7VlTBl7jKxid%2F932e7e1e-3f75-4c78-a10b-c9fdc9a7ff01.jpg&w=1280&q=85>)

## 8. Production habits

- Draft low, upscale only the winner. Iterate at low resolution (Seedance 2.5 has a 480p draft mode), upscale only the takes on the locked timeline. [1:27:13]
- Connect the LLM to Higgsfield via MCP and let it generate in batches inside the project, instead of copying prompts by hand. [1:37:54]
- Folder structure from day one: characters, locations, scenes, with subfolders for faces, outfits and so on. [1:39:59]
- A board per film with characters, locations and the assets each scene uses. [2:50:08]
- Turn repeated technical instructions into skills (grey background, three panels, close-up only) and keep your requests about creative choices. [2:06:49]
- One LLM chat per project: it remembers how you built the first character, so "do it the same way" is enough for the next. [2:43:30]
- Post-production like any film: pick the takes, edit, sound effects, music, color grade (a LUT built for the film, applied to the whole timeline), upscale. [1:27:13] [4:41:26]
- Log footage is no longer needed. They generated Rave's assets in log to grade Seedance output; with the newer models it's an unnecessary step. [3:07:57]

## Checklist

- Shot list with all four fields filled before any prompt.
- Every recurring element saved as a named, versioned element.
- Images: LLM writes, Soul creates, Seedream edits. One pass per edit, always from the original.
- Locations: motivated light, an anchor, a three-quarter angle, a reverse view, a video test. Layout in grey clay, textures from Soul swatches, recombined.
- Characters: cast from many options, wardrobe separate, sheet in 4K on grey, face only in the close-up, one sheet per state, a video ID when voice and behavior matter.
- When the prompt can't do it: previs, map, object video, context shot.
- Fix slop from integrity up, one change at a time.
- Re-test your rules on every new model.

Source: Higgsfield AI Filmmaking Masterclass with Adil, YouTube live, December 16, 2026. Screenshots from the live stream.






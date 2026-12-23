# LMKS Creator Guide — The Fold: Bend a City with Claude, Blender & Higgsfield

https://higgsfield.ai/@lmks/blogs/the-fold-guide

## THE FOLD.

A cinematic world-bending guide by LMKS.

## WHAT WE'RE GOING TO CREATE.

0:00 / 0:00

THE FOLD. Shot for real, folded with Claude, Blender and HappyWan on Higgsfield.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_37hHWNRx2JyhqP2bQyWEP8iF8MJ/a6f6cdb0-fa34-43cc-94ab-f5a1919990ed.mp4>)

You saw the film. A rider at a river, and the whole city behind him rolls up into the sky. This guide shows you exactly how it was made, step by step, so you can bend your own world.

Here's the short version: I shot the clip for real. Claude tracked my camera, rebuilt the city in Blender and bent it. HappyWan on Higgsfield turned the grey 3D city into a real one. The camera, the rider and the location are real. Only the world behind me moves.

<https://higgsfield.ai/s/higgsfield-x-cinematic-series-december-lmksilv-ehZrKx>




Left: the real shot. Right: the exact same frame after the fold.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_37hHWNRx2JyhqP2bQyWEP8iF8MJ%2Fe80135f4-f40e-4232-8b18-76d1ca2dde8f.jpg&w=1280&q=85>)

No VFX team, no 3D skills. You talk to Claude in plain English, and Claude does the Blender work for you.

## WHAT YOU NEED.

- Your own clip. 5 to 8 seconds, shot on any camera.
- Claude desktop app with two connectors: Higgsfield and Blender.
- Blender 5.1 or newer. Free. You never have to learn it.
- A Higgsfield account for HappyWan.
- An editor like Premiere Pro or DaVinci Resolve for the final cut.

<https://claude.ai/download>

<https://www.blender.org/download/>

<https://higgsfield.ai/s/higgsfield-x-cinematic-series-december-lmksilv-ehZrKx>

## 00 | SHOOT THE PLATE.

Everything starts with a real shot.

Go out and shoot. This workflow builds on top of your footage, not instead of it. The better your clip, the better the fold.

- A big background. A skyline, a street, a coastline. Lots of windows, roofs and edges.
- A clear hinge. A line where the ground can start to bend: a riverbank, a road edge, a bridge. In my shot it's the far bank of the river.
- You in the foreground. You stay real. Leave some space between you and the hinge.
- Short and steady. 5 to 8 seconds. Tripod or a slow handheld move. No fast pans.
- Locked settings. Lock exposure and focus, so nothing changes mid-shot.

A longer lens makes the city look huge and close behind you. That's what sells the scale.




## 01 | CONNECT YOUR TOOLS.

Set up your studio once.

Claude sits in the middle of this workflow. It builds and animates the 3D scene in Blender for you and talks to Higgsfield. You need two connections. Each takes a few minutes:

- Higgsfield in Claude: go to higgsfield.ai/mcp, click Add Higgsfield to Claude and follow How to connect?
- Blender in Claude: follow the official tutorial Using the Blender connector in Claude. In short: install the Blender MCP add-on, start its server inside Blender, then add the Blender connector in Claude under Customize → Connectors.

<https://higgsfield.ai/mcp>

<https://claude.com/resources/tutorials/using-the-blender-connector-in-claude>

Then open Blender, start a new chat in Claude and ask: “Can you see my Blender scene?” If Claude describes your scene, you're ready.

Ask Claude for a screenshot of the Blender viewport whenever you want to check its work. You stay the director.




## 02 | TRACK YOUR CAMERA.

Your real camera, rebuilt in 3D.

Drag your clip into the Claude chat and paste the prompt below. Claude follows dozens of points on the background, like window corners, rooftops and the tree line, through every frame. It stays off you and the bike, because only the background tells the truth about the camera.

From those points Claude solves your camera: the focal length, the height, the tilt and every small shake. The Blender camera now moves exactly like your real one. This is the step that turns AI into a real CGI tool.

Camera track: points locked to the skyline, camera solved

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_37hHWNRx2JyhqP2bQyWEP8iF8MJ%2F816cf1d7-e9ec-4bcd-944f-335d08b2ca34.jpg&w=1280&q=85>)

Paste this into your Claude chat ↓

I'm sending you my clip. Open Blender and match my real camera exactly.

1. Export every frame of the clip. Keep its exact resolution and frame rate.

2. Track at least 50 points on the background through the whole clip: window corners, roof edges, the tree line. Stay off me and the motorcycle.

3. Solve the camera from those tracks: focal length, position, tilt and every bit of shake. Create a Blender camera that moves exactly like it, frame by frame.

4. Check the match: show me the tracked points projected through the Blender camera on top of my footage at the start, middle and end of the clip. Every point must stay on its feature.

If the points slide, the city will slide. Don't move on until every point sticks.




## 03 | BUILD THE CITY.

Every building, rebuilt in grey.

Now Claude rebuilds everything behind you as simple grey 3D shapes, seen through your tracked camera. Every building becomes a block that stands exactly where the real one stands, with the same width and roof height. The trees, the riverbank and the water follow the real silhouettes.

Build the whole background, not just the sky. HappyWan turns everything in the blockout into one consistent world, so the more of your background is in 3D, the cleaner the result. Only you and the bike stay from the original.

Why grey? The blockout only carries shape and motion. The look comes later, from your own footage.

City build: the skyline rebuilt 1:1 as grey blocks

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_37hHWNRx2JyhqP2bQyWEP8iF8MJ%2F325a4f44-8127-4cd8-b7d4-9d105ecb159a.jpg&w=1280&q=85>)

Paste this into your Claude chat ↓

Rebuild the background of my shot as a simple grey 3D blockout, seen through the tracked camera.

1. Use the tracked camera. Don't change it.

2. Rebuild every visible building as one grey box. Each box must match the real building's position, width and roof height in the frame exactly.

3. Add the tree line, the riverbank and the water as simple grey shapes that follow the real silhouettes.

4. Extend the city beyond the frame with a few hundred simple blocks of varied height on a street grid, so there is a whole world to bend.

5. No textures. One neutral grey clay material and soft daylight.

6. Overlay the render on my footage at 50% opacity at the start, middle and end of the clip. Fix anything that doesn't line up.

Leave out me and the motorcycle. They stay real.

The 50% overlay is the most important check of the whole workflow. If the blocks don't sit on the real buildings, the AI won't keep your city.




## 04 | BEND THE WORLD.

Not a hinge. A curve.

The city doesn't flip up like a door. The ground behaves like one giant sheet of paper: it starts to curve at the hinge and rolls the whole city up behind it.

The buildings never bend. They stay rigid and tilt with the ground they stand on. That one rule is what makes it feel real.

In Blender this is a single bend controlled by one value: the bend angle. Claude sets it up. You only decide how far and how fast.

Bend rig: one value drives the whole fold

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_37hHWNRx2JyhqP2bQyWEP8iF8MJ%2F32eeb603-7074-463a-b184-1874532ce344.jpg&w=1280&q=85>)

Paste this into your Claude chat ↓

Rig the city so it can bend up like a sheet of paper, Inception style.

1. The bend starts at the riverbank and runs parallel to it. Everything in front of that line, like the water and the foreground, stays flat.

2. Behind the line, the ground curves upward along one smooth arc and carries every building with it. The buildings stay rigid and keep their shape. They only tilt with the ground under them.

3. Control the whole bend with one value, the bend angle, so I can animate it.

4. Animate it over the full length of my clip: almost invisible at first, then a slow ease-in that keeps accelerating. End at about 55 degrees.

5. Show me a wide side view of the bend at 15, 35 and 55 degrees so I can check the shape.

Approve the motion in grey before you spend a single credit. Changing a curve in Blender takes seconds. Regenerating a video doesn't.




## 05 | RENDER THE BLOCKOUT.

Your shot, in grey.

Claude renders the bend through your tracked camera, with the same length, frame rate and resolution as your clip. Because it's your real camera, the grey city shakes and moves exactly like your shot.

Render the background only, without you and the bike. Match the focus of your footage: if the city is soft in your shot, it should be soft in the blockout.

Blockout: the grey city folding through the real camera

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_37hHWNRx2JyhqP2bQyWEP8iF8MJ%2F5c7b724b-e281-4b62-8a1f-677eee4cda23.jpg&w=1280&q=85>)

Paste this into your Claude chat ↓

Render the bend through the tracked camera as a video with the same length, frame rate and resolution as my clip.

Render only the background: the grey city, the river and the trees. Leave out me and the motorcycle. No grid, no helper objects.

Match the depth of field of my footage, so the background is as soft or as sharp as in the real shot.

Then make a preview with my original footage of me and the motorcycle on top of the blockout, so I can check the timing.

Watch the preview. If the timing feels right in grey, it will feel right in the final shot.

## 06 | LOAD THE TEXTURES.

Grey becomes real.

Open Higgsfield, go to Video and select HappyWan in References mode (not Edit). Upload two videos, in this order:

<https://higgsfield.ai/s/higgsfield-x-cinematic-series-december-lmksilv-ehZrKx>

<https://higgsfield.ai/s/higgsfield-x-cinematic-series-december-lmksilv-ehZrKx>

- @Video1: your grey blockout. It brings the camera move and the fold.
- @Video2: your original clip. It brings the look: the city, the light, the colors and you.

Match the settings to your clip: the same aspect ratio and the full length. Then paste the prompt.

HappyWan on Higgsfield: blockout as @Video1, original as @Video2, the full prompt pasted in.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_37hHWNRx2JyhqP2bQyWEP8iF8MJ%2F9bb08836-54ba-44b6-a5f6-f7e9bc8b5d76.jpg&w=1280&q=85>)

Copy the full prompt below and paste it into the HappyWan prompt field. All of it, not a shortened version. Type @ to link Video1 and Video2 if they don't turn into tags.

~~~text
@Video 1 · 35s is a grey 3D blockout of my shot, made in Blender. @Video2 is my original live-action footage of the same shot.

Take the camera move, the city layout and the fold from @Video 1 · 35s, frame by frame. The river, the riverbank and the whole city behind it bend upward like one giant sheet of paper, Inception style. Copy the curve, its timing and its speed exactly. Do not copy the grey blocks or their flat look.

Turn the grey clay into the real city from @Video2: the same towers, trees, river and sky, with real materials, reflections and atmospheric haze in the distance. As the ground rises, new streets, rooftops and city blocks appear behind the skyline.

Only the ground bends. Every building and tree stays rigid and tilts with the ground it stands on. The water stays one continuous surface that curves with the bank.

Keep the rider and the motorcycle from @Video2 untouched. Same light, same colors, same soft depth of field. The motion is slow, heavy and smooth, with monumental scale. Add subtle film grain.

No melting, no stretching, no floating pieces, no flooding and no camera change.
~~~

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_37hHWNRx2JyhqP2bQyWEP8iF8MJ/a6f6cdb0-fa34-43cc-94ab-f5a1919990ed.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_37hHWNRx2JyhqP2bQyWEP8iF8MJ/a6f6cdb0-fa34-43cc-94ab-f5a1919990ed.mp4>)

<https://higgsfield.ai/ai/video?model=happy-wan&aspectRatio=4%3A3&resolution=1080p&duration=8&prompt=%40Video1+is+a+grey+3D+blockout+of+my+shot%2C+made+in+Blender.+%40Video2+is+my+original+live-action+footage+of+the+same+shot.%0A%0ATake+the+camera+move%2C+the+city+layout+and+the+fold+from+%40Video1%2C+frame+by+frame.+The+river%2C+the+riverbank+and+the+whole+city+behind+it+bend+upward+like+one+giant+sheet+of+paper%2C+Inception+style.+Copy+the+curve%2C+its+timing+and+its+speed+exactly.+Do+not+copy+the+grey+blocks+or+their+flat+look.%0A%0ATurn+the+grey+clay+into+the+real+city+from+%40Video2%3A+the+same+towers%2C+trees%2C+river+and+sky%2C+with+real+materials%2C+reflections+and+atmospheric+haze+in+the+distance.+As+the+ground+rises%2C+new+streets%2C+rooftops+and+city+blocks+appear+behind+the+skyline.%0A%0AOnly+the+ground+bends.+Every+building+and+tree+stays+rigid+and+tilts+with+the+ground+it+stands+on.+The+water+stays+one+continuous+surface+that+curves+with+the+bank.%0A%0AKeep+the+rider+and+the+motorcycle+from+%40Video2+untouched.+Same+light%2C+same+colors%2C+same+soft+depth+of+field.+The+motion+is+slow%2C+heavy+and+smooth%2C+with+monumental+scale.+Add+subtle+film+grain.%0A%0ANo+melting%2C+no+stretching%2C+no+floating+pieces%2C+no+flooding+and+no+camera+change.>

Hit Generate. Then lay the result over your blockout in your editor: the city should follow the grey shapes.

Generate two or three takes and keep the best one. It's faster than fighting one prompt for hours.




## 07 | MAKE IT BELIEVABLE.

The last ten percent is what people notice.

- Put yourself back on top. Check the helmet, the bike and your hands. If the AI touched anything on you, cut yourself back in from the original clip with a simple mask.
- Fix the frame rate. If the AI clip comes back at 24 fps and your footage runs at 25, speed it up to 25 instead of interpolating. Interpolated frames make the background pulse.
- Clean it and add grain. A light deflicker, a touch of denoise and fresh film grain over the whole shot glue the AI and the real footage together.
- Sound sells the scale. Deep rumbles, slow creaks and distant impacts. A rising city should sound heavy.

Roto: a matte on the rider and the bike keeps the real you on top

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_37hHWNRx2JyhqP2bQyWEP8iF8MJ%2F43bd390d-fefe-4487-986c-68a32c6bd6c7.jpg&w=1280&q=85>)

The slower the bend starts, the bigger the world feels. Give the audience a second to notice that something is wrong.




## MAKE IT YOUR OWN.

Start with one shot and one clear hinge. Once it works, try other worlds: a street that rolls up behind a car, a coastline that curls over the sea, a field that folds into the sky.

The prompts above are the exact ones I used for THE FOLD. But the look is the least important part. The workflow is the point: shoot it for real, track it, build it, bend it, then let the AI finish it.

Build it in grey first. The blockout is where you direct. The AI is where you finish.

Go out and shoot. AI is a tool to extend your creative vision, not to replace it.

## THE TOOLS.

- Higgsfield with HappyWan (References mode)
- Claude desktop app with the Higgsfield connector and the Blender connector
- Blender 5.1 or newer (free)
- Premiere Pro or DaVinci Resolve for the final edit

<https://higgsfield.ai/s/higgsfield-x-cinematic-series-december-lmksilv-ehZrKx>

<https://higgsfield.ai/s/higgsfield-x-cinematic-series-december-lmksilv-ehZrKx>

<https://claude.ai/download>

<https://higgsfield.ai/mcp>

<https://claude.com/connectors/blender>

<https://www.blender.org/>

## x LMKS

Tag me when you bend your own world. I want to see it.

---

FOLLOW ME ON INSTAGRAM
FOLLOW

<https://www.instagram.com/lmksilv/>
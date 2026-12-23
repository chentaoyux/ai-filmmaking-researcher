# Animate a portrait with Blender and Happy Wan

https://higgsfield.ai/@sia/blogs/animate-a-portrait-with-blender-and-happy-wan

Watch the wink in the top half, then look at Kang Bora below. One 12-second Blender animation drives her expressions. The cursor, zooms and cherry blossoms all come from the edit.

Start with an expression-ready face rig, one portrait and a Higgsfield account. The one Happy Wan Edit used here cost 24 credits, excluding discarded tests. It took about 24 minutes from submission to local save, including retrieval. That’s one run, not a time estimate for the whole tutorial.

## 01 · Animate the face and render two passes



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_34Mcdmmxba7fCmB11jA9uTzINEJ/8cf08db2-56bd-480c-ad88-95b08950da55.mp4>)

Blender above, Kang Bora below. Watch both backgrounds change at 7.5 seconds.

In Blender 5.3, choose File → Open and load your rig. The object names, Wire opacity and Glass eyes below belong to the example rig, Bora - Grab.blend. Use the equivalent controls on yours.

Click here to open Blender

<https://www.blender.org/>

USC ICT FaceKit FaceKit provides geometry and expression shapes, not a ready-made Bora scene.

<https://github.com/USC-ICT/ICT-FaceKit/tree/da5f95a607f5e6b37755b38d3385d7f2853732e5>

Select 01 FACE → Object Data Properties → Shape Keys → Big grin. Hover over Value and press I to key each pose.

Try this grin: 0 at frame 54, 1 at 69, 0.98 at 78, 0.94 at 88 and 0 at 99. The cheeks, lips and jaw move together. Key head turns on 02 HEAD and tongue movement with Out and Curl on 04 TONGUE.

Key the full performance by source frame: 1 neutral · 21 puff · 41 wink · 69 grin · 102 crooked sneer · 130 sideways jaw · 157 jaw drop · 181–182 tongue out · 209 curl · 239–240 wide open jaw · 281 reset.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F0a272ef1-8338-4b16-b383-cdb47e265195.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F41bbaca4-c2c4-4a6d-bc26-94ed4a772de2.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F8f9df622-4723-48ad-954e-740de2fbb41e.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F3ba543b5-194f-4e55-b4a8-93e69e2c8c12.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F63e33a04-32e9-4a04-b547-c66327287d44.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F60c886d9-0a32-4d82-924c-ba2ea6a8a661.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F1d74774f-12a7-46bd-88d4-92edb119e0ef.jpg&w=1280&q=85>)

Keep the camera wide and fixed. Render frames 1 to 288 twice at 1080 × 960, 24 fps. For the clean pass, set Wire opacity to 0 and use Glass eyes. Restore the mesh and display eyes for the upper panel.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F5840fcdc-8064-4311-8aec-f1f581bf0bdb.jpg&w=1280&q=85>)

Upload only the clean pass. Keep the wireframe for the edit.

### Play the clean upload · 12 seconds

Use this wide view as the source video in Step 2.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_34Mcdmmxba7fCmB11jA9uTzINEJ/93624504-7745-41fb-8ed5-09ac3c03f7f7.mp4>)

288 silent frames, without the wireframe, pointer or zooms.

### Optional: get the original face mesh

The Grab scene already contains the mesh. To build your own rig, open USC ICT FaceKit and choose Code → Download ZIP for the neutral face and 55 expression shapes.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F2b869aa1-0876-419d-a4eb-1cebe9e15075.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F53f0207e-2fd4-4b16-8e99-b73cf5fbfa0a.jpg&w=1280&q=85>)

## 02 · Transfer the expressions to Kang Bora

On the Higgsfield home page, choose Video → Create video → Model → Happy Wan. Click Edit under the model, not Edit video at the top.

Add the clean clip to Add video to edit. Put one portrait in Add references. Paste P01 below into Prompt.

Set 720p, Auto aspect, audio off and one result. Check the quote, then click Generate. The screenshots show the default settings before you change them.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2Fdade6085-e27a-4d59-b438-b86a5ba4bcdc.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2Fcf701b99-3a80-4780-96cd-25dd03ea0035.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F4b05c706-e3ff-4159-9d04-04690248b669.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F93dff36f-67c1-4c7f-b93e-4216d21d3b9a.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2Ffc9925d5-96f7-46b8-8aec-4ae7f5a5c348.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2Fad0663b8-c441-46fa-b61f-d769f3a71c8b.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2Fd97deda4-8659-40a0-8057-51eeb8fdea9d.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F8d8d7e6c-4736-42e7-bb10-6781f35d641d.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F7db3cb65-1973-492c-b89e-977d4f9a894e.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F7f267cbe-70aa-42a1-9586-d27b47b5c0be.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2Fd1cd4cd9-64a6-4c1a-952a-5a8a61cbc167.jpg&w=1280&q=85>)

### P01 · Transfer the expressions



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F9bf702f5-c23b-4889-ae85-0242290914f5.jpg&w=1280&q=85>)

Upload: Source video = Grab - Motion.mp4. Image 1 = the Kang Bora portrait. The four stills below them are results, not uploads.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F10b7ce7b-515d-4589-8d09-1178be010046.jpg&w=1280&q=85>)

Drawn setup: 12 seconds, Auto, 720p, audio off, one result.

Source clip: 0–12.000 s, clean Blender motion. Keep on the timeline: 0–11.875 s, all 285 frames. Hold the last frame for source frames 286–288.

Exact prompt used

Replace the entire gray 3D bust in the video with Kang Bora from the single image reference, one continuous photoreal close-up from frame one. Use the video strictly as her performance. Use the image for her identity, pink twin ponytails, dark headphones, nose bandage, natural skin, black jacket and gray studio background. Preserve her identity and those details throughout. Lock the camera. Keep all of her face in frame, including her chin. Only subtle natural movement in the hair.

Match the source exactly frame by frame, even at its most comically exaggerated. Follow her head turns, eyebrow height, eye direction, lips, teeth, tongue and jaw with full intensity. Do not soften the expressions into a normal smile. In order, puff both cheeks into a huge pout, squeeze one eye shut, pull into a wide toothy grin, snap into a crooked snarling grimace, slide the jaw sideways with pursed lips, then drop it open. At 7.5 seconds stick her tongue far out and down while squinting, then at 8.7 seconds curl its tip up toward her nose. Pull it back in, open her eyes and jaw as wide as possible in a silent yell at 10 seconds and settle back into the starting angle. Anatomically coherent tongue and teeth. No dialogue, cuts, extra subjects, text, cursor, mesh or overlays.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_34Mcdmmxba7fCmB11jA9uTzINEJ/a88a52b4-27dd-49b0-a9eb-c4cb3f9518c4.mp4>)

Compare the wink and tongue curl with the rig. The expressions differ slightly. The camera stays wide and the background stays grey.

## 03 · Match the cursor and both zooms

Build the pointer as a separate layer. It only looks like someone is dragging the face. The expressions are already animated.

Click here to open Node.js Download if you’re building the pointer path.

<https://nodejs.org/en>

Click here to open Python Choose Downloads for the compositing tools.

<https://www.python.org/>

Hold the same poses in both panels. The optional schedule below adds 114 frames to the 288-frame performance, giving you 402 frames at 24 fps.

Pick a mesh point and project it into the camera view. During a drag, key the pointer’s hotspot (the arrow tip) to that point’s screen position on each frame. Move smoothly between drags without resizing the pointer.

Use stepped keys on the same Reel frames for the Blender camera and the portrait crop. Anchor both on the eye: zoom in by 1.21× per step at 37, 39, 41 and step back out at 62, 64, 66. Anchor on the tongue tip for 1.18× steps at 267, 269, 271 and back out at 301, 303, 305.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F14b9dfe8-abf6-4698-96de-5949e52b9d86.jpg&w=1280&q=85>)

Eye: source frames 27–47 → Reel frames 37–65. Tongue: source 187–216 → Reel 267–304.

### Optional: find the local tools

The pointer path was built in Node.js. Python combined the layers and matched the zooms.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2Fbfe0e06c-110b-4036-bb5f-35de73a00b6a.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F380a5481-a779-4320-8f2a-eb0d07e62520.jpg&w=1280&q=85>)

### Optional: match the holds in this edit

Source frame → extra copies. Count from frame 1 on the original clip. Repeat each listed frame in both panels.

2→5 · 24→5 · 31→3 · 43→5 · 78→5 · 86→2 · 105→5 · 113→3 · 135→22 · 141→10 · 156→6 · 161→3 · 185→6 · 192→3 · 212→5 · 240→5 · 253→5 · 277→3 · 288→13

For example, source frame 135 plus 22 copies fills Reel frames 168–190 inclusive. Place the click at 181.

### Why 7.5 seconds means two different things

In P01, count from the start of the 12-second upload. At 7.5 seconds, source frame 181, the tongue comes out.

In the 16.75-second edit, the holds delay that movement. At 7.5 seconds, Reel frame 181, you’re still on source frame 135. That’s where the pointer clicks.

## 04 · Reveal the Sakura background

Build the grove in Blender and the blossom background in the edit. Neither needs another AI generation.

Cherry blossom photograph by Kouji Tsuru The background behind Kang Bora.

<https://unsplash.com/photos/a-path-lined-with-blooming-cherry-blossom-trees-lzgHW5MDX-k>

Top: render the grey trees and moving leaves behind the rig for Reel frames 181–402. Add the pointer on top, once.

Bottom: sample the grey along both sides of each frame. Make matching pixels transparent, protect the face, hair and jacket, then feather the mask edge so there’s no hard outline.

Put the photo behind Kang Bora and layer transparent Blender blossoms over it. Keep petals clear of her face. Zoom the whole composite together.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F05ed6ea2-7929-42cd-a71a-df0030684dc0.jpg&w=1280&q=85>)

On Reel frame 181, start a circular reveal at the click, 910 pixels from the left and 345 from the top of the upper panel. Expand it on both panels over 10 frames. Both backgrounds should be fully visible by frame 191 and stay until the end.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F09622eda-cfd5-4859-8c96-7885ce6964e4.jpg&w=1280&q=85>)

## 05 · Export the split screen

Stack the 1080 × 960 Blender panel above the matching 1080 × 960 portrait panel. Check the wink and the background click in both halves before exporting.

Click here to open FFmpeg

<https://ffmpeg.org/>

On the FFmpeg home page, choose Download for your system. Start with two finished panels, each 402 frames at 24 fps.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F44b60d20-3e60-4691-bbe1-a46b7470e35e.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_34Mcdmmxba7fCmB11jA9uTzINEJ%2F91801560-433f-40b8-bb7e-5d868f9bc614.jpg&w=1280&q=85>)

### Stack the finished panels with FFmpeg

The original edit used Python. This tested alternative runs in a terminal, not in P01. Open the folder with both files and replace top.mp4 with your Blender filename and bottom.mp4 with your portrait filename.

Example export command

ffmpeg -n -i "top.mp4" -i "bottom.mp4" -filter_complex "[0:v][1:v]vstack=inputs=2[v]" -map "[v]" -an -c:v libx264 -crf 14 -pix_fmt yuv420p -r 24 -frames:v 402 "split.mp4"

Check split.mp4: silent H.264, 1080 × 1920, 24 fps, 16.75 seconds.
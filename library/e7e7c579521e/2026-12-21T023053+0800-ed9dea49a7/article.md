# How I Rebuilt Times Square in Blender and Unreal Engine 5 With AI

https://higgsfield.ai/@unrealsensei/blogs/how-i-rebuilt-times-square-in-blender-and-unreal-engine-5-with-ai

Use promo code HIGGSGIFT_75 for up to 75% off an eligible Higgsfield plan. Apply promo code and check your discount at checkout. GPU rentals use credits.

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

I gave my AI agents a little too much time in Times Square. They started building the insides of buildings I was never going to enter.

What I actually wanted was the view from the street. I wanted to stand on the red steps, look down Broadway and see the billboards reflected in the pavement. Then I wanted to walk through it in Unreal Engine 5.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KJGMOizrn303xzK5lyKopGcrt7%2F24c22269-340e-446b-a58e-536adf6680d0.jpg&w=1280&q=85>)

Look at the bottom half of the frame. The signs are doing as much work on the ground as they are on the buildings.

Higgsfield sponsored this build. I used Higgsfield MCP to give my agents access to Blender on Higgsfield GPU while I kept Unreal running on my PC.

For your first pass, pick one intersection and one camera. You’ll have an editable Blender file, a render you can compare to a real photo and a scene you can walk through in Unreal. Already have a .blend file? Check GPU prices and skip to the render test in step 6.

<https://higgsfield.ai/gpu>

## 1. Connect your agent and price one GPU

Using ChatGPT? Connect Higgsfield to ChatGPT, sign in and mention @Higgsfield in your chat. If you’re using Claude, use the button below. You only need one connection. Use Copy prompt to keep working in the same chat.

<https://higgsfield.ai/mcp?tab=chatgpt>

CONNECT HIGGSFIELD MCP IN CLAUDE

Then recreate the workflow

Connect MCP

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/be2c4.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/54ec6.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/39792.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/07bf8.svg>)

Type /gpu in the connected chat. If your app doesn’t show the picker, use this prompt.

~~~text
Show me the Higgsfield GPU options for Blender Studio. Compare one L40S with one RTX PRO 6000 if available. Show the VRAM, current credits per hour and estimated cost of a 10-minute test for each. Recommend one for a single street corner. Wait for my approval before starting anything.
~~~

<https://claude.ai/new?q=Show%20me%20the%20Higgsfield%20GPU%20options%20for%20Blender%20Studio.%20Compare%20one%20L40S%20with%20one%20RTX%20PRO%206000%20if%20available.%20Show%20the%20VRAM%2C%20current%20credits%20per%20hour%20and%20estimated%20cost%20of%20a%2010-minute%20test%20for%20each.%20Recommend%20one%20for%20a%20single%20street%20corner.%20Wait%20for%20my%20approval%20before%20starting%20anything.&model=claude-fable-5-2>

At 71 credits an hour, ten minutes on an L40S works out to about 12 credits. At 98 an hour, an RTX PRO 6000 comes to about 16 credits. Check the rate in your picker. The estimate assumes you stop after ten minutes.

See Blender GPU prices ↗

<https://higgsfield.ai/gpu>

Choose Blender Studio, set the GPU count to 1 and check the price. Once you’re ready, select Start rental and then Open desktop. You should see Blender on the remote computer. Have your references ready before you start the clock.

## 2. Get one corner right before building the block

On Santa Monica Pier, I needed to know where the Ferris wheel sat on the deck before I cared about the color of a single light. An aerial view gives you the footprint. Street photos give you the heights and details.

Attach an overhead view with a scale, a street photo and one side view. Pick a measurement you trust, like the width of a marked crossing. These are my prompts adapted for a smaller build. You can change the location in the first one.

~~~text
Use Blender on my running Higgsfield computer. Build just the Times Square intersection in my references. Use meters and set the origin at the nearest crosswalk corner. Calibrate the overhead view with the known distance. Block out the road, curbs, red steps, façades and billboard shapes. Match the street photo with one fixed camera. Save corner_v01.blend and render a 960 × 540 gray preview. Flag any dimensions you had to guess. Stop for review.
~~~

<https://claude.ai/new?q=Use%20Blender%20on%20my%20running%20Higgsfield%20computer.%20Build%20just%20the%20Times%20Square%20intersection%20in%20my%20references.%20Use%20meters%20and%20set%20the%20origin%20at%20the%20nearest%20crosswalk%20corner.%20Calibrate%20the%20overhead%20view%20with%20the%20known%20distance.%20Block%20out%20the%20road%2C%20curbs%2C%20red%20steps%2C%20fa%C3%A7ades%20and%20billboard%20shapes.%20Match%20the%20street%20photo%20with%20one%20fixed%20camera.%20Save%20corner_v01.blend%20and%20render%20a%20960%20%C3%97%20540%20gray%20preview.%20Flag%20any%20dimensions%20you%20had%20to%20guess.%20Stop%20for%20review.&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KJGMOizrn303xzK5lyKopGcrt7%2F7552d2df-b7eb-495f-a5d7-067871e0043f.jpg&w=1280&q=85>)

The street grid gives every building a place to go. I can check the shape of the intersection before adding a single ad.

Compare the curb, roofline and nearest billboard against the photo. If all three drift in the same direction, check the camera first. If only the billboard is off, fix that mesh.

## 3. Split the scene into files your agents can share

For the pier I had different agents working on the wheel, the coaster and the buildings. Each agent could open Blender, render its part and make changes without saving over somebody else’s work.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KJGMOizrn303xzK5lyKopGcrt7%2Fffa797b4-b6fc-4573-8602-0a3b37c4df3e.jpg&w=1280&q=85>)

wheel.blend, coaster.blend and buildings.blend share a scale and origin. The assembly file brings them together.

For Times Square I used T3 Code with GPT‑6.3 Astra in persistent mode, four more Astra agents and Claude Opus 5.5 as a separate visual reviewer. The key was to ask for that split explicitly. One GPU can run several Blender instances. Add a machine when jobs start waiting on one another.

My Times Square prompt, adapted for a fixed budget

~~~text
Rebuild the visible exteriors of Times Square in Blender and Unreal Engine 5. Gather geographic data and reference photos. Use my approved blockout, shared world origin, meters, axes and material names. Keep a master assembly and link each separate .blend file into it.
If supported, coordinate four parallel builders for streets, west façades, east façades and signs. Otherwise run those tasks in sequence. Have an independent reviewer compare renders with the photos and rank the three most visible errors after each pass.
Use Higgsfield GPU for Blender and Higgsfield MCP for reference images. Use only my approved computer. Quote any extra rental or generation and wait for my approval. Import a first pass into my local UE5 project early if you have access. Otherwise export it for me.
Make a daylight version and a blue-hour version with illuminated fictional ads, wet pavement and puddles. Save timestamped versions, a build log and fixed-camera renders every 10 minutes. Report progress hourly. Stop at my agreed time or credit limit and ask for review before expanding the map.
~~~

<https://chatgpt.com/?q=%40Higgsfield%0A%0ARebuild%20the%20visible%20exteriors%20of%20Times%20Square%20in%20Blender%20and%20Unreal%20Engine%205.%20Gather%20geographic%20data%20and%20reference%20photos.%20Use%20my%20approved%20blockout%2C%20shared%20world%20origin%2C%20meters%2C%20axes%20and%20material%20names.%20Keep%20a%20master%20assembly%20and%20link%20each%20separate%20.blend%20file%20into%20it.%0AIf%20supported%2C%20coordinate%20four%20parallel%20builders%20for%20streets%2C%20west%20fa%C3%A7ades%2C%20east%20fa%C3%A7ades%20and%20signs.%20Otherwise%20run%20those%20tasks%20in%20sequence.%20Have%20an%20independent%20reviewer%20compare%20renders%20with%20the%20photos%20and%20rank%20the%20three%20most%20visible%20errors%20after%20each%20pass.%0AUse%20Higgsfield%20GPU%20for%20Blender%20and%20Higgsfield%20MCP%20for%20reference%20images.%20Use%20only%20my%20approved%20computer.%20Quote%20any%20extra%20rental%20or%20generation%20and%20wait%20for%20my%20approval.%20Import%20a%20first%20pass%20into%20my%20local%20UE5%20project%20early%20if%20you%20have%20access.%20Otherwise%20export%20it%20for%20me.%0AMake%20a%20daylight%20version%20and%20a%20blue-hour%20version%20with%20illuminated%20fictional%20ads%2C%20wet%20pavement%20and%20puddles.%20Save%20timestamped%20versions%2C%20a%20build%20log%20and%20fixed-camera%20renders%20every%2010%20minutes.%20Report%20progress%20hourly.%20Stop%20at%20my%20agreed%20time%20or%20credit%20limit%20and%20ask%20for%20review%20before%20expanding%20the%20map.>

I’d add the surrounding blocks only after the street view works. For a camera pulling back over Manhattan, simple boxes of the right heights are enough in the distance. Specify exteriors only unless you plan to go inside.

## 4. Bring the first pass into Unreal

I asked for an early Unreal build so I could catch scale and import problems while the city was still cheap to change. Try one block in a test level first.

~~~text
Save a copy of the approved block. Export the selected static meshes as FBX with consistent pivots and include a 1 m cube for scale. Keep the textures and material assignments together. Import into a fresh UE5 test level if available, or give me the files and import steps. Check that the cube measures 100 cm. Add simple collision to the road and sidewalks, then test a walk from the curb to the steps. Report any floating props, blocked paths or flipped faces.
~~~

<https://claude.ai/new?q=Save%20a%20copy%20of%20the%20approved%20block.%20Export%20the%20selected%20static%20meshes%20as%20FBX%20with%20consistent%20pivots%20and%20include%20a%201%20m%20cube%20for%20scale.%20Keep%20the%20textures%20and%20material%20assignments%20together.%20Import%20into%20a%20fresh%20UE5%20test%20level%20if%20available%2C%20or%20give%20me%20the%20files%20and%20import%20steps.%20Check%20that%20the%20cube%20measures%20100%20cm.%20Add%20simple%20collision%20to%20the%20road%20and%20sidewalks%2C%20then%20test%20a%20walk%20from%20the%20curb%20to%20the%20steps.%20Report%20any%20floating%20props%2C%20blocked%20paths%20or%20flipped%20faces.&model=claude-fable-5-2>

I keep the camera at player height for this check. If the curb feels like a wall, fix it now. A fly-through won’t tell you that.

## 5. Put the light from the signs on the street

At blue hour, the upper half of Times Square looked great. The lower half was concrete. Adding patches of wet pavement gave the billboards a second place to show up.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KJGMOizrn303xzK5lyKopGcrt7%2F26e8dd6e-3346-47c5-8452-4e1437a7bd46.jpg&w=1280&q=85>)

The darker strips between the reflections are deliberate. Leave some of the pavement dry.

~~~text
Make one original billboard for the largest sign using Higgsfield. Match the panel’s aspect ratio. Use a fictional brand, a short headline and two strong colors. Show me the generation cost first and wait for approval. Put the approved art on an emissive material. In Unreal, vary the pavement roughness with a patchy mask and make puddles smoother than the dry areas. Render the same camera with the sign off and on. Keep the lettering readable and check that its colors reach the pavement.
~~~

<https://claude.ai/new?q=Make%20one%20original%20billboard%20for%20the%20largest%20sign%20using%20Higgsfield.%20Match%20the%20panel%E2%80%99s%20aspect%20ratio.%20Use%20a%20fictional%20brand%2C%20a%20short%20headline%20and%20two%20strong%20colors.%20Show%20me%20the%20generation%20cost%20first%20and%20wait%20for%20approval.%20Put%20the%20approved%20art%20on%20an%20emissive%20material.%20In%20Unreal%2C%20vary%20the%20pavement%20roughness%20with%20a%20patchy%20mask%20and%20make%20puddles%20smoother%20than%20the%20dry%20areas.%20Render%20the%20same%20camera%20with%20the%20sign%20off%20and%20on.%20Keep%20the%20lettering%20readable%20and%20check%20that%20its%20colors%20reach%20the%20pavement.&model=claude-fable-5-2>

I made most of the Times Square textures procedurally. Later I used Higgsfield to generate short video ads for some of the screens. Start with a still. Once the reflection works, you can swap in a loop.

## 6. Render a few frames before you rent more GPUs

My Santa Monica Pier animation took 4 hours 4 minutes on my RTX 4090. Four RTX PRO 6000s on Higgsfield finished it in 51 minutes 41 seconds. That saved me over three hours on this shot. The hardware and the GPU count both changed.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KJGMOizrn303xzK5lyKopGcrt7%2F3c4dc250-e65a-4606-b9cb-bf9c8c242763.jpg&w=1280&q=85>)

Each GPU takes a different frame. That’s why the four views show different points in the camera move.

If you already have a scene, pack your external resources in Blender and attach a copy of the .blend file. Open Higgsfield GPU and test the first, middle and last frames on one machine.

<https://higgsfield.ai/gpu>

~~~text
On the approved Higgsfield GPU, open my packed .blend file. Check for missing textures and caches. Use Cycles GPU rendering with my existing camera, resolution, samples and denoising. Render the first, middle and last frames as numbered PNGs. Report seconds per frame, peak memory and estimated credits for the full sequence. Show me the previews and wait.
~~~

<https://claude.ai/new?q=On%20the%20approved%20Higgsfield%20GPU%2C%20open%20my%20packed%20.blend%20file.%20Check%20for%20missing%20textures%20and%20caches.%20Use%20Cycles%20GPU%20rendering%20with%20my%20existing%20camera%2C%20resolution%2C%20samples%20and%20denoising.%20Render%20the%20first%2C%20middle%20and%20last%20frames%20as%20numbered%20PNGs.%20Report%20seconds%20per%20frame%2C%20peak%20memory%20and%20estimated%20credits%20for%20the%20full%20sequence.%20Show%20me%20the%20previews%20and%20wait.&model=claude-fable-5-2>

If the frames look right and you’re on a deadline, compare the quote for more GPUs. I’d check the total credits as well as the finish time.

~~~text
Compare my single-GPU estimate with a four-GPU option using the current rate. Show both totals and wait for my approval. If approved, split the frame list into non-overlapping jobs, one per GPU. Keep render settings identical. Check for missing or duplicate frames, retry only failures within budget and assemble the sequence in order.
~~~

<https://claude.ai/new?q=Compare%20my%20single-GPU%20estimate%20with%20a%20four-GPU%20option%20using%20the%20current%20rate.%20Show%20both%20totals%20and%20wait%20for%20my%20approval.%20If%20approved%2C%20split%20the%20frame%20list%20into%20non-overlapping%20jobs%2C%20one%20per%20GPU.%20Keep%20render%20settings%20identical.%20Check%20for%20missing%20or%20duplicate%20frames%2C%20retry%20only%20failures%20within%20budget%20and%20assemble%20the%20sequence%20in%20order.&model=claude-fable-5-2>

## 7. Save the project and stop the clock



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KJGMOizrn303xzK5lyKopGcrt7%2F5df09966-8522-405c-9461-2a6f9ce4b88d.jpg&w=1280&q=85>)

Back on my PC, I used Unreal for the final lighting and retargeted the robots to the Game Animation Sample skeleton so I could explore the pier.

Times Square took about 19 hours. I had up to three cloud GPUs running at once and used 4,384 rental credits. The 15 generated images used another 17.5 credits. My AI coding plan was separate. The four-GPU test above was for the pier.

~~~text
Save and pack this project’s .blend files, textures, exports, previews and build log. Give me the download location and check that the files are readable. Stop every Higgsfield computer started for this project. Confirm each one has stopped and report rental and generation credits separately.
~~~

<https://claude.ai/new?q=Save%20and%20pack%20this%20project%E2%80%99s%20.blend%20files%2C%20textures%2C%20exports%2C%20previews%20and%20build%20log.%20Give%20me%20the%20download%20location%20and%20check%20that%20the%20files%20are%20readable.%20Stop%20every%20Higgsfield%20computer%20started%20for%20this%20project.%20Confirm%20each%20one%20has%20stopped%20and%20report%20rental%20and%20generation%20credits%20separately.&model=claude-fable-5-2>

Check My computers & GPUs and press Stop on any project machine still running. Download a copy and reopen it locally before you move on.

If you’re following along, pick a corner you know well. The first time you walk around it in Unreal, you’ll know exactly what the AI got wrong. That’s your next prompt.

Connect Higgsfield to your agent and get one camera angle working.

<https://higgsfield.ai/mcp>

BUILD YOUR FIRST STREET CORNER IN BLENDER
Open Higgsfield GPU

<https://higgsfield.ai/gpu>
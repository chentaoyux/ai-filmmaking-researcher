# One boy, one dragon and 31 credits: How I made The Last Ember

https://higgsfield.ai/@aminprod/blogs/one-boy-one-dragon-and-31-credits-how-i-made-the-last-ember

I almost spent my entire budget on a shot with two copies of the same boy. One was walking along the catwalk. The other was already downstairs feeding the dragon. Look through the grating in the first few seconds and you can see his yellow coat.




That mistake taught me more about directing an AI short than the fire sequence did.




The choice that drives the film




Ren walks into a freezing furnace carrying a glowing fuel core. He sees how exhausted the chained dragon is, drops the core and kneels beside it. I wanted the sound of the tongs hitting the grate to tell you he’d made up his mind.




I made two character sheets in Gemini. Ren’s sheet paired his face with a full figure and a detail of the tongs. The dragon’s paired its coiled body with a close view of the eye. I used both sheets in the same order for both Wan 3.0 generations on Higgsfield. I kept the stone and snow cold so your eye could follow the yellow from Ren’s coat to the coal to the dragon.




What fit inside 31 credits




I chose 16:9, 480p and native sound for both takes. Higgsfield quoted 22.5 credits for 30 seconds and 8.25 for 11 seconds. That’s 30.75 for the two video generations at the prices I saw. Using the first video as an additional reference for the second would have doubled that second quote to 16.5. I kept the image references and designed the transition around one detail instead.




Where I hid the cut




I ended the first prompt with the dragon opening its eye. The next prompt began with that eye already filling the frame. The drawings came back at different angles. A short gold flash at 31.25 seconds covers the switch, and the sound drops away just before the chains snap.




How I took the second Ren out of the shot




My first crop hid the duplicate but made the camera jerk sideways. I went back to the raw clip and marked two frames. At frame 98, the second face is visible below the rail. By frame 110, both figures are easy to spot.




I started the pan much earlier, around source frame 24. I kept the lower edge of the frame above the second boy and let the first boy walk out on the left. Only then did I tilt down toward the dragon and ease back out. The audience gets a moment to look at the chains before Ren comes back into view.




Try this on your own shot. Pause at the first frame where the mistake becomes obvious. Now scrub backward until you can see where the camera could have started moving. Give the viewer something worth looking at along that path.




How 41 seconds became 45




I used Python, OpenCV and FFmpeg for the edit. I spread the first take across 750 frames at 24 fps and played all 330 frames of the second at 24 fps. That gave me 1,080 frames, exactly 45 seconds. I slowed the sound to 96% and 80% respectively while preserving pitch. I brought up the quiet footsteps, softened the fire roar and added rising sparks around the column. The quote and credits brought the running time to 52.5 seconds.




The 4K file is an upscale from 854 × 480. You can still see softness in the tighter crops, and the tongs reappear in a wide shot. Next time I’d make a separate reference for Ren with empty hands after he drops them.




The detail I’d keep is the quiet after the clatter. For a few seconds, the boy has nothing left to give the dragon except his company.




Amin Prod

Pause around 3.5 seconds. Ren is on the walkway and beside the dragon at the same time.

My original prompts, in carousel order

Take 1 • 30 seconds

Continuous cinematic hand-drawn 1990s Japanese theatrical 2D anime shot. Use the first image as character design for Ren, a soot-stained young smelter apprentice with messy black hair, worn vivid warning-yellow coat and iron tongs holding a glowing gold fuel core. Use the second image as design for Kogane-Ryu, an exhausted ancient Eastern dragon with charcoal scales, branching antlers and dim gold ribs, chained in a snowy concrete furnace pit. Never show reference sheets or split screens. Palette slate gray, ash black, icy blue-white, with only yellow and gold saturated. Bold ink contours, hard three-tone cel shading, charcoal hatching and subtle film grain.

0–15 seconds: a 24mm high-angle crane descends smoothly alongside Ren as he walks down an iron catwalk into the cavernous open furnace pit. Snow and ash drift in foreground parallax, his breath fogs, boots clank on grating. Below, the chained dragon breathes weakly and lifts its enormous head. Maintain spatial continuity and consistent anatomy.

15–28 seconds: camera smoothly arcs into a gentle intimate push-in past Ren's profile toward the dragon's tired eye. Ren looks at the glowing core, hesitates, opens his tongs and lets it fall into the abyss. Tongs clatter onto the grating. He reaches forward and gently presses his forehead to the dragon's brow. Fingers tremble, frost melts, whiskers drift.

28–30 seconds: close on the dragon's eye opening, igniting gold. Hold the charged moment. Seamless camera movement with no cuts, no text or dialogue. Weighty animation on twos, expressive acting. Native sound synchronized to action: freezing wind, distant furnace hum, rhythmic boots, frail dragon breathing, metal clatter, a distant falling echo and a soft mournful flute note fading to silence at the eye ignition.

Take 2 • 11 seconds

Begin with an extreme close-up of Kogane-Ryu's glowing golden eye, filling the frame. Match the charcoal ink lines, hard cel shading, frosty scales and icy slate palette of the reference designs. One continuous 1990s theatrical 2D anime camera move. The eye flashes gold. Pull back rapidly but smoothly to reveal the enormous antlered dragon rearing in a snowy concrete furnace pit, rusty chains snapping into sparks. Ren in his worn vivid yellow coat crouches on the iron catwalk. The dragon releases a towering golden-yellow pillar of fire through the concrete roof. Hand-drawn black and gold impact frames, tumbling block-shaped debris and glowing embers. Crane upward through the broken roof into the snowy night. End on Ren looking up in quiet awe as gold embers drift across him. Only yellow and gold saturated. No cuts, dialogue or text. Native sound: brief silence, chain snaps, deep fire roar, rising orchestral strings, taiko and wordless choir, settling into soft ember crackle and wind.
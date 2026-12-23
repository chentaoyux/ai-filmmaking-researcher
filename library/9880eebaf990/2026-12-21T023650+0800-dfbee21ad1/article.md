# I Made a 45-Second AI Commercial for $31 Instead of $460 (Full Workflow)

https://higgsfield.ai/@sanjii/blogs/i-made-a-45-second-ai-commercial-for-31-instead-of-460-full-workflow

## Why this commercial cost 15x less

This entire 45-second commercial cost me about 722 credits, around $31. Do it the usual way and you're looking at over $460. That's 15 times more for the exact same commercial.

I didn't downgrade the model. It's still Seedance 2.5 at full 1080p quality, done in just 3 steps.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ed74bcdd-504a-4204-876d-3d2a5eed9fd6.mp4>)

The whole magic of this approach is that most of the work happens without spending a single credit, literally for $0. So you can generate commercials, short films or anything else while spending less than anyone else.

This guide walks through the whole system: building reference sheets, the $0 step that kills retakes, the most cost-effective video models and the smartest way to save credits in 2027. Every Claude request is included, ready to copy.

## The credit math

Before you start generating, one quick thing that actually affects your math: picking the right plan on Higgsfield.

Plan

	

Price

	

Credits

	

Per credit




Starter

	

$15

	

200

	

7.5¢




Plus

	

$49

	

1,000

	

4.9¢




Ultra

	

$129

	

3,000

	

4.3¢

Skip Starter. It's the most expensive per credit, and it doesn't even include Seedance 2.5. The only two plans that make sense are Plus and Ultra. Ultra gives you 74% more credits per dollar than Starter, so that's the one I always choose.

Here's what that means in real video. One second of Seedance 2.5 at 1080p costs 16 credits.

Ultra: 3,000 credits ÷ 16 = 187 seconds of 1080p a month
Plus: 1,000 credits ÷ 16 = 62 seconds of 1080p a month

So Ultra gives you over three minutes of full-quality footage every month, and Plus gives you a full minute.

At least on paper. The usual way, you write a prompt, hit generate and the camera does the wrong thing. You tweak the prompt and generate again, and again. By the time you get one usable shot, you've paid for 15 generations and kept only one. At that rate, 14 out of every 15 credits go to shots you throw away, no matter which plan you're on.

With this workflow, you lock every camera move and every cut before spending a single credit. You pay for one shot, and you keep that one shot.

Seedance 2.5, 1080p

	

The usual way

	

This workflow




Takes you pay for per shot

	

15

	

1




One 45-second commercial

	

10,800 credits, $464

	

722 credits, $31




A month of Plus covers

	

Not even one

	

1 commercial




A month of Ultra covers

	

Not even one

	

4 commercials

The usual way, a whole month of Ultra doesn't cover even one commercial, and you need to buy more credits every time.

## Step 1: Build the reference sheets

Step one is building reference sheets for your recurring elements. Instead of leaving consistency up to luck, these sheets lock in how everything looks in every single frame, right from the start. Your characters stay consistent even when the location changes, and if an object takes damage, it stays damaged instead of snapping back to how it looked before.

My commercial has three recurring elements: the car, the driver in his racing suit and the location. To build them, open Higgsfield, head into Cinema Studio and start a new project.

### The car sheet



What it does: Turns one reference photo into a prompt for a clean four-angle sheet. The car is the first and most important sheet: it needs multiple angles so it stays recognizable in every cut. I'm using a Porsche, so I drop a reference photo of the car into Claude with this request.

~~~text
Give me a prompt that will generate this object from 4 angles: front view, rear view, 3/4 view, and top-down view.
~~~

<https://claude.ai/new?q=Give%20me%20a%20prompt%20that%20will%20generate%20this%20object%20from%204%20angles%3A%20front%20view%2C%20rear%20view%2C%203%2F4%20view%2C%20and%20top-down%20view.&model=claude-fable-5-2>

Then drop that prompt and the car photo into Nano Banana 3.0, and you get a clean four-angle sheet like the one above. Cost so far: 1.25 credits.

Tip: you can use ChatGPT or Gemini too, but I prefer Claude because I get consistently good results with the prompts it writes.

### The driver



What it does: Writes the prompt for the main character: our race car driver, uniform and all. For this one I use Higgsfield Soul 2.0, and it's the same move every time: ask Claude for the prompt, paste it in and hit generate.

~~~text
Give me a prompt for the main character of a Porsche commercial: a race car driver.
~~~

<https://claude.ai/new?q=Give%20me%20a%20prompt%20for%20the%20main%20character%20of%20a%20Porsche%20commercial%3A%20a%20race%20car%20driver.&model=claude-fable-5-2>

Each roll is only 0.125 credits, so you can easily generate a few options and pick the best one. I ran 5 variations and went with the strongest. Total cost for the character: 0.625 credits.

### The location



What it does: Writes a few location prompts to run as one batch through Soul Location, right there in Cinema Studio.

~~~text
Give me a few prompt variations for an empty forest road with a tunnel.
~~~

<https://claude.ai/new?q=Give%20me%20a%20few%20prompt%20variations%20for%20an%20empty%20forest%20road%20with%20a%20tunnel.&model=claude-fable-5-2>

I ran four of them and kept my favorite. That added half a credit.

Sheet

	

Model

	

Rolls

	

Credits




Car, four angles

	

Nano Banana 3.0

	

1

	

1.25




Driver

	

Soul 2.0

	

5

	

0.625




Location

	

Soul Location

	

4

	

0.5




Total

	

3 sheets

	

10

	

2.375

All three reference sheets together: about 2.4 credits.

## Step 2: The $0 step (Blender previz)

Once the sheets are ready, we hit the wildest part of the workflow, because it's completely free.

You'll need Blender. And before you panic thinking "I don't know 3D, that's way too complicated", relax. You don't model or animate anything by hand anymore. You connect Blender to Claude using MCP, and you direct your entire 3D scene through chat.

Why bother with Blender for an AI video? Simple: you can't direct a fast-paced commercial with text alone. The AI has to guess the camera angle, the speed and when to cut, which is why people burn 15 generations chasing one shot.

So we split the job in two:

- Blender gives you near full control of the camera, the motion and the editing.
- The AI video model only handles how it looks.

### Ugly grey blocks are the point



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/055439df-90bd-4519-b1f3-76fc7fce3d2f.jpg>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/d4b2e1be-1a3b-442a-ae07-46a206624aac.jpg>)

Look at my Blender scene: it's just ugly grey blocks. No textures, no fancy lighting, no details. My Porsche is flat slabs on smooth cylinder wheels, with a plank on two sticks for the spoiler. The driver is a sphere on boxes. Bushes are geometric balls, trees are cones on sticks, and the tunnel is just ribs with glowing tubes.

It looks terrible, and that's the whole point. The video model doesn't need pretty 3D. It only reads position, motion and cuts from these blocks.

### Connect Claude to Blender

It takes two minutes.

- Download the free Blender MCP add-on, open Blender, go to Edit → Preferences → Add-ons and install it.
- Connect it inside Claude Desktop, either through the Blender connector or by pasting the MCP config into your settings, then restart Claude.
- Back in Blender, press N to open the right sidebar, open the BlenderMCP tab and hit Start MCP Server.

The add-on is the free, open-source MCP for Blender (formerly BlenderMCP). If you would rather connect it by hand than through the Blender connector, open Claude Desktop, go to Settings → Developer → Edit Config, and paste this:

<https://github.com/ahujasid/mcp-for-blender>

{
  "mcpServers": {
    "blender": {
      "command": "uvx",
      "args": ["mcp-for-blender"]
    }
  }
}

Done. Claude now controls Blender directly. From here, you never touch the animation timeline. You type what you want in Claude, and it writes and runs Python scripts straight inside Blender.

### Direct the scene in chat

What it does: Builds the whole previz in Blender: the environments, a blocked-out car driving through them, and a separate camera for every shot.

~~~text
Build my three environments: a desert highway, a forest road, and a tunnel. Block out a simple car driving through them, and place a separate camera for every shot, switching on the exact frame of each cut.
~~~

<https://claude.ai/new?q=Build%20my%20three%20environments%3A%20a%20desert%20highway%2C%20a%20forest%20road%2C%20and%20a%20tunnel.%20Block%20out%20a%20simple%20car%20driving%20through%20them%2C%20and%20place%20a%20separate%20camera%20for%20every%20shot%2C%20switching%20on%20the%20exact%20frame%20of%20each%20cut.&model=claude-fable-5-2>

Hit enter, and Claude builds the entire scene in front of you. For my 45-second commercial, that gave me 64 shots and 65 cameras cutting on the exact frame.

Don't like an angle? Shot feels too slow? Tell Claude in chat. It updates in seconds, and it costs $0.

Tip: if you want to match the pacing of a reference ad, feed Claude the cut timestamps and camera motion data, and it dials in every camera automatically.

### Five settings to lock before you render

Almost every AI glitch later comes from a sloppy previz, so lock these in first.

- Fix the spacing for high speed. Space guardrail posts 12 meters apart and tunnel lamps 15 meters apart, and keep the wheels as smooth cylinders. Any closer at high speed, and a strobe effect makes the car look like it's driving backward.
- Add landmarks on close-ups. Never park the camera half a meter from a plain grey box, or the model invents a random angle. Pull back slightly and add clear cues: a glowing red taillight bar, a license plate rectangle and exhaust pipes.
- Never build 3D fog. Skip grey or white blobs for fog or smoke. The model literally turns them into giant treetops. Leave the weather for the text prompt.
- Export in 720p with motion blur on. Export either one full 45-second file, or split it into 30 seconds and 15 seconds, depending on the model's max clip length. Even with 2 to 5 cuts packed into a few seconds, a good model hits them within a frame or two.
- Blur the tricky shots. On tight interiors, macros or top-down shots, where the AI tries to copy the grey boxes literally, blur those clips slightly. The model keeps the motion but pulls all the real detail from your sheets and your prompt.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/02685d46-d699-46b1-a475-2e44e4efa15f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/4bb3d0dd-dd4d-4f48-af1e-65f8a6f1dd72.mp4>)

Right now the entire commercial, every camera move, every speed ramp, every single cut, is 100% locked in. Total credits spent on Step 2: zero.

## Step 3: Generate the video

This is where you stop throwing money at the screen. Because the previz is locked, the AI has only one job left: make it look real.

### Let the skill write the prompt

I don't write the video prompt by hand. I drop the Blender previz into Claude, turn on the prompt skill and type one line.

Download the skill below, then in Claude open Customize → Skills and upload previz-to-prompt.skill.

previz-to-prompt.skill
SKIL

What it does: Turns the grey previz into a finished video prompt, with the exact timestamp of every cut.

~~~text
Turn this previz into the finished commercial.
~~~

<https://claude.ai/new?q=Turn%20this%20previz%20into%20the%20finished%20commercial.&model=claude-fable-5-2>

The skill handles the most important rule: it tells the model that the grey blocks are pure placeholders. Follow their position, path and timing, and ignore their shapes. Then it maps every block to our sheets (the slabs on cylinders are the Porsche, the sphere on boxes is the driver) and lists the exact timestamp of every cut.

The previz is 45 seconds and Seedance 2.5 tops out at 30 seconds per clip, so it goes in as two generations: the first 30 seconds, then the last 15.

What it does: Splits the job into one prompt per clip.

~~~text
Give me two prompts, one for each part: the first 30 seconds and the last 15 seconds.
~~~

<https://claude.ai/new?q=Give%20me%20two%20prompts%2C%20one%20for%20each%20part%3A%20the%20first%2030%20seconds%20and%20the%20last%2015%20seconds.&model=claude-fable-5-2>

Here is what comes back. These are the two prompts the skill wrote for this previz, exactly as they went into Seedance 2.5. Every grey block is mapped to a sheet, and every cut has its timestamp.

What it does: Renders the first 30 seconds from part one of the previz plus the three reference sheets.

~~~text
Turn the previz <<<video_1>>> into the finished photoreal car commercial. Keep its length, every cut, every camera move and all motion exactly.

REFERENCES
<<<video_1>>>: grey-block Blender previz. The blocks are pure placeholders. Follow their position in frame, their path, their speed and the timing of every cut. Ignore their shapes, grey colour and flat light. Nothing grey, blocky, flat white or untextured may stay in the final picture.
<<<image_1>>>: the car. Flat slabs on four smooth cylinders with a plank on two sticks = this exact silver Porsche 911 GT3 with the black centre stripe and rear wing, the same from every angle. The stripe carries one word, PORSCHE, in white capitals, exactly as on the sheet. Glowing red bar = its tail light strip, two front bars = its headlights, two pipes = its centre exhausts.
<<<image_2>>>: the driver. Sphere on boxes = this exact man in the matte black racing suit with silver piping and black gloves. Bigger sphere with a dark block = his matte black full-face helmet, visor down. Smaller sphere with a nose block = his bare head.
<<<image_3>>>: the location. Cones on sticks = tall pines, balls = bushes, boxes = rocks, rail on posts = steel guardrail: this forest road and its tunnel portal. Flat ground with block hills = empty desert highway. Plain shell with glowing tubes = concrete road tunnel with real amber lamps in steel housings, never plain white bars or rectangles.

CAMERA
Follow the previz camera exactly, its handheld energy and shake included, only dialled down a little: about two thirds of the previz amplitude. The shake is the tight, fast vibration of a camera rigged to a speeding car, never a big sloppy wobble, and the car stays readable in every frame.

LOOK
1970s racing-film look on vintage anamorphic glass, printed like aged Eastmancolor: a warm amber, ochre and olive palette, creamy highlights, slightly lifted warm blacks, oval bokeh, soft blooming flares, heavy visible grain. The car, the driver and the locations stay modern; only the photography is vintage.
Aggressive supercar film, not a pretty postcard: heavy directional motion blur, camera vibration, heat haze over the asphalt, dust, grit and rubber thrown by the tyres, heat shimmer and short flame pops from the centre exhausts.

REAL, NOT RENDERED
Real photography of a real car on a real road, never CGI, a game engine or a studio render. The paint is real metallic lacquer: fine metal flake, slight orange peel in the clearcoat, true mirror reflections of sky, road and trees sliding over the body, a film of road dust low on the sills, brake dust on the wheels, heat-blued exhaust tips. Glass has depth and reflections. Tyres are matte worn rubber. The road is worn asphalt with patches, cracks, tar seams and loose grit. Skin has pores, stubble, sweat and uneven tone, fabric has weave and stitching, the helmet has fine scratches. Highlights roll off softly and never clip to flat white, shadows hold detail. Real lens character: gentle vignette, slight edge softness, natural flare and veiling glare when the sun hits the glass. No waxy or airbrushed surfaces, no plastic sheen, no over-sharpening, no HDR glow, no neon oversaturation.
The car's shape, wheels and proportions stay perfect and identical in every shot. The only lettering on the car: the word PORSCHE on the black stripe, PORSCHE across the tail light strip and the GT3 badge on the tail. Whenever it is readable it is spelled exactly P-O-R-S-C-H-E, seven clean white capitals, never scrambled or invented letters. No other letters, numbers or decals anywhere on the car. No captions, no added logos, no on-screen text except the speed readout at 3.92s.

CUTS: hard cuts at exactly these times, 30.0s total
0.00 Macro of skin in hard side light, every pore sharp: a sweat bead swells on the driver's chin and drops.
1.68 The drop falls through darkness, a red glow blooms to white.
2.32 Extreme macro: his eye snaps open, the pupil tightens, a hot highlight in the iris.
2.80 Footwell: his racing boot lifts and stamps the throttle pedal to the floor.
3.32 A red spark ignites into a burst of electric light.
3.92 Digital speed readout: white digits spin up from 3 and slam to 104 KM/H, the final 104 holds sharp, crash push-in.
4.44 Desert road, behind the parked car, exhausts shimmering: slow push-in, then it launches with wheelspin, tyre smoke and dust, leaving a red light trail.
6.84 Low front three-quarter: the car rushes the lens with a dust wake and wipes the frame.
7.04 Jittery side whip-track of the car.
7.32 The driver hurtles at the lens, hands reaching forward, strobing, on the forest road.
7.56 Same hands-at-lens strobe in the dark tunnel.
8.04 Same strobe in the open desert, helmet on and bare head alternating.
8.44 Radial warp-zoom: he snaps into the cockpit.
8.64 Cockpit crash push-in to an extreme close-up, helmet and bare face flickering.
8.96 Helmet visor macro holds, then a G-force head snap, the visor flares sky blue.
10.36 Body panel macro sliding rearward past the rear wheel, off the tail onto the road.
10.56 High aerial pull-out above the speeding car, dust wake behind it.
10.80 Nose sweep: front-left three-quarter, hood crest close-up, front-right three-quarter.
11.68 Front-left wheel macro: the centre-lock wheel a spinning blur, grit flying off the tyre, clean silver paint around it.
12.48 Cockpit: helmeted driver in profile, hard handheld shake, sun and shadows strobing across him.
13.00 Road surface rushing under the lens, sun glare, dashed lane line.
13.64 Low rear chase on the desert road, heat haze off the exhausts, a flame pop on the upshift: camera drifts back, then pushes in to the tail.
15.44 Desert aerial: FPV drone dives at the oncoming car, the car passes under the lens.
17.24 Three-frame whip blur at ground level.
17.36 Low roadside pan: the car surges past left to right, grit flying at the lens.
17.68 Road-level chase: tilt up from the centre line to the car racing into a tunnel in the cliff.
18.44 Black hold inside the tunnel.
19.40 The tunnel wall streaks past as thin horizontal amber light trails over dark concrete, abstract side whip, no lamp fixtures in frame.
19.84 Tunnel hero move: from the rear side, whip along the body to a low front view, lamp reflections racing over the paint, headlights blazing.
21.68 Rear-quarter close-up from the left side, tail light strip burning red, strobing toward the tunnel exit.
22.40 Roof POV: tunnel ceiling lamps strobe overhead, ending in the exit white-out.
23.00 Forest canopy POV looking straight up, fading down from white, sun flare.
25.28 Zenith POV: canopy streaks overhead, sun strobing through.
25.80 Six-frame macro whip along the black hood stripe: the white word PORSCHE slides through frame, sharp and correctly spelled, flash stutter.
26.04 Low car-to-car tracking: road, front bumper corner, front wheel and headlight macro.
26.88 Side-on telephoto travelling shot from the left roadside, the car large in frame: camera overtakes the car, brakes, the car blasts through frame, tree trunks strobing past.
28.00 High head-on crash-zoom: the car rushes under the camera, the hood fills frame.
28.24 Dark strobing elevated telephoto track of the car through dappled forest shade.
29.40 On-car rig: door vent, front fender and spinning front wheel, road rushing ahead.

SOUND
Naturally aspirated flat-six screaming to 9,000 rpm, hard upshift cracks and overrun pops, tyre howl, wind roar, tight whooshes on the whip cuts, sub-bass hits on the strobes, dead silence on the black hold. No voice.
~~~

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ed74bcdd-504a-4204-876d-3d2a5eed9fd6.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ed74bcdd-504a-4204-876d-3d2a5eed9fd6.mp4>)

What it does: Renders the last 15 seconds from part two of the previz, with two stills from part one added for continuity.

~~~text
Turn the previz <<<video_1>>> into the finished photoreal car commercial. This is the last 15 seconds of the same film: keep its length, every cut, every camera move and all motion exactly.

REFERENCES
<<<video_1>>>: grey-block Blender previz. The blocks are pure placeholders. Follow their position in frame, their path, their speed and the timing of every cut. Ignore their shapes, grey colour and flat light. Nothing grey, blocky, flat white or untextured may stay in the final picture.
<<<image_1>>>: the car. Flat slabs on four smooth cylinders with a plank on two sticks = this exact silver Porsche 911 GT3 with the black centre stripe and rear wing, the same from every angle. The stripe carries one word, PORSCHE, in white capitals, exactly as on the sheet. Glowing red bar = its tail light strip, two front bars = its headlights, two pipes = its centre exhausts.
<<<image_2>>>: the driver. Sphere on boxes = this exact man in the matte black racing suit with silver piping and black gloves. Bigger sphere with a dark block = his matte black full-face helmet, visor down. Smaller sphere with a nose block = his bare head.
<<<image_3>>>: the location. Cones on sticks = tall pines, balls = bushes, boxes = rocks, rail on posts = steel guardrail: this forest road.
<<<image_4>>>: two frames from the first part of this same film, for continuity only, never copy their framing. Left: the car's wheel, a satin silver centre-lock wheel with a red brake caliper. Right: the driver's helmet, matte black with a blue iridescent mirrored visor. Wheels, calipers and visor look exactly like this in every shot.

CAMERA
Follow the previz camera exactly, its handheld energy and shake included, only dialled down a little: about two thirds of the previz amplitude. The shake is the tight, fast vibration of a camera rigged to a speeding car, never a big sloppy wobble, and the car stays readable in every frame.

LOOK
1970s racing-film look on vintage anamorphic glass, printed like aged Eastmancolor: a warm amber, ochre and olive palette, creamy highlights, slightly lifted warm blacks, oval bokeh, soft blooming flares, heavy visible grain. The car, the driver and the locations stay modern; only the photography is vintage.
Aggressive supercar film, not a pretty postcard: heavy directional motion blur, camera vibration, heat haze over the asphalt, dust, grit and rubber thrown by the tyres, heat shimmer and short flame pops from the centre exhausts.

REAL, NOT RENDERED
Real photography of a real car on a real road, never CGI, a game engine or a studio render. The paint is real metallic lacquer: fine metal flake, slight orange peel in the clearcoat, true mirror reflections of sky, road and trees sliding over the body, a film of road dust low on the sills, brake dust on the wheels, heat-blued exhaust tips. Glass has depth and reflections. Tyres are matte worn rubber. The road is worn asphalt with patches, cracks, tar seams and loose grit. Skin has pores, stubble, sweat and uneven tone, fabric has weave and stitching, the helmet has fine scratches. Highlights roll off softly and never clip to flat white, shadows hold detail. Real lens character: gentle vignette, slight edge softness, natural flare and veiling glare when the sun hits the glass. No waxy or airbrushed surfaces, no plastic sheen, no over-sharpening, no HDR glow, no neon oversaturation.
The car's shape, wheels and proportions stay perfect and identical in every shot. The wheels are satin silver centre-lock wheels with red brake calipers, never black wheels, never yellow calipers. The helmet visor is a blue iridescent mirror, never plain black or gold. The only lettering on the car: the word PORSCHE on the black stripe, PORSCHE across the tail light strip and the GT3 badge on the tail. Whenever it is readable it is spelled exactly P-O-R-S-C-H-E, seven clean white capitals, never scrambled or invented letters. No other letters, numbers or decals anywhere on the car. No captions, no added logos, no on-screen text.

CUTS: hard cuts at exactly these times, 15.0s total
0.00 Head-on low pursuit, headlights blazing warm white: the car closes in, the camera sweeps up over the hood and into the windscreen.
1.16 Inside the cockpit, warm low sun through the side glass so the driver is clearly lit and readable, never a black silhouette: orbit around the helmeted driver, front three-quarter, profile, over the shoulder, pulling back.
1.92 Pull out through the rear glass: roof silhouette, tree corridor, the tail rises into a sun flare.
2.24 ONE unbroken shot with no cut at all until 6.64, the camera stays outside the car the whole time: a low rear chase directly behind the car for the first two seconds, then the camera climbs straight up through the canopy, keeps rising while tilting down, and ends as a high top-down aerial of the car on the forest road. No cockpit and no other angle inside this shot.
6.64 Strobe: helmet close-up.
6.88 Strobe: the driver's bare face, close-up, eyes open and locked ahead, sweat on his skin.
7.24 Strobe: his plain black gloved hand, no logos on the glove, snaps the steering wheel paddle, macro.
8.44 Strobe: his face, tighter, eyes wide open, a flash, then black.
8.76 Strobe: visor extreme close-up, final flashes.
9.12 Tail macro: the letters PORSCHE across the burning red tail light strip, the GT3 badge and the rear plate.
9.84 Brake caliper macro through the spinning silver wheel: the caliper is red, the disc glowing orange.
10.64 Helmet in profile, hard cockpit shake, tree shadows strobing across the visor.
11.36 Low front three-quarter lead through the forest bend, the car chasing the lens, tyres loaded, grit flying.
12.16 Rear wing POV: the road streaming away behind the wing.
12.92 The driver through the windscreen, trees and sky sliding over the glass.
13.12 Punch-in: frontal helmet, the visor reflecting the road.
13.24 Punch-in: the blue mirrored visor fills the frame.
13.40 The blue mirrored visor still fills the frame: reflected in it, the car rushes head-on down the forest road.
14.56 Strobe crash-zoom into the crest on the hood.
14.76 One white flash frame.
14.80 Flank whip-by macro: silver front wheel with its red caliper, door, rear arch, rear tyre.
14.96 The driver's bare face, extreme close-up, eyes wide open and locked on the lens, one last light strobe. His eyes stay open to the very last frame. End.

SOUND
Naturally aspirated flat-six screaming to 9,000 rpm, hard upshift cracks and overrun pops, tyre howl, wind roar, tight whooshes on the whip cuts, sub-bass hits on the strobes. No voice.
~~~

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ed74bcdd-504a-4204-876d-3d2a5eed9fd6.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ed74bcdd-504a-4204-876d-3d2a5eed9fd6.mp4>)

### Draft first, then finalize at 1080p

In Higgsfield, pick Seedance 2.5, attach part one of the previz plus the reference sheets from Step 1, and paste the prompt.

Before hitting 1080p, there's one more move that saves a lot of credits. Seedance 2.5 has a Draft mode. Turn it on: it runs at 480p and drops the price from 16 credits a second down to 3. So a 30-second draft costs 90 credits instead of 480.

A draft isn't your final video. It's a cheap check before you commit. Play it right next to the grey previz and check four things:

- Did it hit every cut?
- Did it keep the camera move?
- Is it still the Porsche from our sheet?
- Did any grey blocks leak into the frame?

If something's off, fix it in Blender for $0 and run another draft. A miss costs 90 credits instead of 480.

Once the draft is right, don't start from scratch. Open that same draft and finalize it at 1080p. You have seven days to do that. Then do the exact same thing for part two: a 45-credit draft first, then the 1080p final.

Part

	

Length

	

Draft, 480p

	

Final, 1080p




Part one

	

30 seconds

	

90 credits

	

480 credits




Part two

	

15 seconds

	

45 credits

	

240 credits




Total

	

45 seconds

	

135 credits

	

720 credits

Both drafts together cost 135 credits, under six dollars.

Tip: the drafts are optional, which is why I keep them off the main counter. Once you trust your previz, you can skip straight to 1080p.

### If you generate without Blender

Draft mode helps you even more. Instead of paying full price for 10 or 15 takes just to find one keeper, run them as drafts, more than five times cheaper, pick the one that works and only turn that one into 1080p.

15 full 1080p takes: 15 × 720 = 10,800 credits
15 drafts + 1 final: 15 × 135 + 720 = 2,745 credits

That's still almost four times what I paid with a locked previz, but it's way better than guessing at full price.

## The model test: five models, one previz

Seedance 2.5 isn't the only model that can read a Blender previz, and there's a brand-new model that can run all 45 seconds in one single generation. So instead of just telling you which one to use, I ran the exact same previz, the exact same reference sheets and the same prompt skill through five different models.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/0218ae02-b8f6-410f-bcea-1df216afbca6.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/0cbd170d-fc57-41cf-bbae-ab9f9f85b6b3.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/952c2478-5eaa-4eb6-b773-fb61d972d1c8.mp4>)

Forget the brand names and the price tags for a second and just trust your eyes. Five models: A, B, C, D and E. Watch them side by side and pick your favorite before you get to the reveal.

I broke them down across four tests:

- The cuts. Compare each one directly to the grey previz. Did it hit every cut on the exact frame?
- The camera. This is where most models fall apart. They love to smooth out aggressive camera moves and kill the energy.
- The car. Close-up, then wide. Does it stay the exact Porsche from our sheet, or does the AI start reinventing the body mid-shot?
- The previz test. Freeze the frame and zoom in. Did any of those ugly grey blocks leak into the final shot: a flat slab, a plastic bush, or a cone that was supposed to be a pine tree?

Model

	

Cuts

	

Camera

	

Car

	

Grey leaks




A

	

Starts to drift

	

Softened

	

Redesigns the rear

	

Flat grey surface




B

	

A frame or two behind on the fastest cuts

	

Softened

	

Keeps the shape, loses small details

	

One slightly plastic bush




C

	

Lands every cut

	

Keeps the full punch

	

Exact car

	

Clean




D

	

Starts to drift

	

Turns into a slow glide

	

Redesigns the rear

	

Flat grey surface




E

	

Lands every cut

	

Follows the path, but smooths it out

	

Exact car

	

Clean

### The reveal

Letter

	

Model




A

	

Seedance 2.0




B

	

MAGI-2




C

	

HappyWan




D

	

Kling 4.0




E

	

Seedance 2.5

### The catch with HappyWan

I know what you're thinking: HappyWan just won every test. Here's the catch: what you just saw was take four.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ef0894fc-a3d1-492d-ab8a-015ed442ffc9.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/935cd37a-0d65-4f75-ae65-4624297cdfcb.mp4>)

HappyWan looks spotless on a freeze-frame and incredible when it lands, but it has one huge problem: morphing. On my first three rolls, pause almost anywhere and you'll see details melting from frame to frame. At full speed you can't always point to it, you just feel that AI-slop vibe.

The only fix is rerolling until you get a clean take, and without a Draft mode, every retry is full price. It took me four takes to get a clean one. Seedance 2.5 barely morphs at all, and with Draft mode you catch any issue for 90 credits instead of burning a full render.

So Seedance 2.5 takes the crown:

- Seedance 2.5. Barely any morphing, Draft mode, and a price that actually stays the price.
- HappyWan. The best-looking on a clean take, just unreliable.
- MAGI-2. Punched way above its weight.
- Seedance 2.0. Shows its age.
- Kling 4.0. Falls apart on this previz.

## What each model really costs

Look how that flips the pricing. On paper, HappyWan looks like a steal: all 45 seconds in one generation for 281 credits, versus 720 across two clips on Seedance 2.5. Over two and a half times cheaper.

Except 281 buys one roll, not a usable ad.

HappyWan: 4 takes × 281 = 1,124 credits, about $48
Seedance 2.5: 1 take = 720 credits, about $31
Seedance 2.5 with both drafts: 855 credits, about $37

So the "cheaper" model actually cost me over 30% more.

Here's the real 45-second 1080p lineup on Ultra:

Model

	

Credits

	

Cost

	

Verdict




MAGI-2

	

112.5

	

About $5

	

The budget king for simpler projects




Kling 4.0

	

169

	

$7

	

Cheap, but the quality drops too hard




Seedance 2.0

	

540 across three clips

	

$23

	

Too much for last-gen quality




Seedance 2.5

	

720 across two clips

	

$31

	

Paid once




HappyWan

	

281 a roll, about 1,124 for a usable take

	

$12 a roll, about $48 in practice

	

The most expensive model on the list in practice

That's why Seedance 2.5 wins for me: barely any morphing, Draft mode, and a price that actually stays the price.

## The results

Let's add it all up.

Step

	

What it locks

	

Credits




Step 1: reference sheets

	

The look

	

Under 3




Step 2: Blender previz

	

The camera and every cut

	

0




Step 3: video on Seedance 2.5

	

Nothing left to guess

	

720




Total

	

The whole commercial

	

About 722, around $31 on Ultra

Compare that to the usual way: guessing prompts and averaging 15 takes per shot. That same 45-second commercial burns 10,800 credits. That's $464, more than three months of the Ultra plan gone on one single video.

And if you switch the final render to MAGI-2, the same 45 seconds drop to under $5.

Notice where the real saving came from. Even on Seedance 2.5, I didn't downgrade quality. I just made every creative decision before pressing generate. The sheets lock the look. Blender locks the camera. So by the time I hit generate, there's nothing left to guess, and I only pay for each shot once.

## The whole workflow on one screen

Screenshot this table; it is the entire playbook.

Part

	

What to do




Plan

	

Plus or Ultra. Skip Starter: no Seedance 2.5 and the highest price per credit




Sheets

	

Car, driver and location. Claude writes the prompts. About 2.4 credits




Previz

	

Claude plus Blender MCP. Grey blocks, one camera per shot, cuts on the exact frame. $0




Prompt

	

The skill turns the previz into a prompt with every cut timestamped




Video

	

Seedance 2.5. A 480p draft first, then finalize the same draft at 1080p




Result

	

45 seconds at 1080p for about 722 credits, around $31

Before you hit generate next time, ask yourself one question: am I paying the AI to guess, or am I paying it to execute? Every guess is a retake, and every retake is credits out of your pocket.

MAKE YOUR OWN AI COMMERCIAL ON HIGGSFIELD
Start creating

<https://higgsfield.ai/ab/ugrkre>
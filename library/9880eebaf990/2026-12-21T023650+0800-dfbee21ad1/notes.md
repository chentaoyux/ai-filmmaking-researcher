# I Made a 45-Second AI Commercial for $31 Instead of $460 (Full Workflow)

[在线原文](https://higgsfield.ai/@sanjii/blogs/i-made-a-45-second-ai-commercial-for-31-instead-of-460-full-workflow) · [归档正文](article.md) · [结构化数据](cases.json)

以下时间轴、动作和运镜来自提示词。标签由关键词辅助提取，未做逐帧鉴定。参数来自 Recreate 链接，未提供的参考图或种子均为未知。

[采集核对记录、展示版本与正文候选](check.md)

中文研读待补充。

## 01 · Step 1: Build the reference sheets / The car sheet

[提示词](prompts/01.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Turns one reference photo into a prompt for a clean four-angle sheet. The car is the first and most important sheet: it needs multiple angles so it stays recognizable in every cut. I'm using a Porsche, so I drop a reference photo of the car into Claude with this request.

## 02 · Step 1: Build the reference sheets / The driver

[提示词](prompts/02.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Writes the prompt for the main character: our race car driver, uniform and all. For this one I use Higgsfield Soul 2.0, and it's the same move every time: ask Claude for the prompt, paste it in and hit generate.

## 03 · Step 1: Build the reference sheets / The location

[提示词](prompts/03.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Writes a few location prompts to run as one batch through Soul Location, right there in Cinema Studio.

## 04 · Step 2: The $0 step (Blender previz) / Direct the scene in chat

[提示词](prompts/04.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Builds the whole previz in Blender: the environments, a blocked-out car driving through them, and a separate camera for every shot.

## 05 · Step 3: Generate the video / Let the skill write the prompt

[提示词](prompts/05.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I don't write the video prompt by hand. I drop the Blender previz into Claude, turn on the prompt skill and type one line.

Download the skill below, then in Claude open Customize → Skills and upload previz-to-prompt.skill.

What it does: Turns the grey previz into a finished video prompt, with the exact timestamp of every cut.

## 06 · Step 3: Generate the video / Let the skill write the prompt

[提示词](prompts/06.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I don't write the video prompt by hand. I drop the Blender previz into Claude, turn on the prompt skill and type one line.

Download the skill below, then in Claude open Customize → Skills and upload previz-to-prompt.skill.

What it does: Turns the grey previz into a finished video prompt, with the exact timestamp of every cut.

The skill handles the most important rule: it tells the model that the grey blocks are pure placeholders. Follow their position, path and timing, and ignore their shapes. Then it maps every block to our sheets (the slabs on cylinders are the Porsche, the sphere on boxes is the driver) and lists the exact timestamp of every cut.

The previz is 45 seconds and Seedance 2.5 tops out at 30 seconds per clip, so it goes in as two generations: the first 30 seconds, then the last 15.

What it does: Splits the job into one prompt per clip.

## 07 · Step 3: Generate the video / Let the skill write the prompt

[提示词](prompts/07.txt) · seedance_2_5 · 画幅未知 · 链接时长 30 秒 · 页面 Turn the previz <<<video_1>>> into the finished photoreal car commercial. Keep its length, every cut, every camera move and all motion exactly.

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
Naturally aspirated flat-six screaming to 9,000 rpm, hard upshift cracks and overrun pops, tyre howl, wind roar, tight whooshes on the whip cuts, sub-bass hits on the strobes, dead silence on the black hold. No voice. · 分辨率 未知

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ed74bcdd-504a-4204-876d-3d2a5eed9fd6.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ed74bcdd-504a-4204-876d-3d2a5eed9fd6.mp4>)

I don't write the video prompt by hand. I drop the Blender previz into Claude, turn on the prompt skill and type one line.

Download the skill below, then in Claude open Customize → Skills and upload previz-to-prompt.skill.

What it does: Turns the grey previz into a finished video prompt, with the exact timestamp of every cut.

The skill handles the most important rule: it tells the model that the grey blocks are pure placeholders. Follow their position, path and timing, and ignore their shapes. Then it maps every block to our sheets (the slabs on cylinders are the Porsche, the sphere on boxes is the driver) and lists the exact timestamp of every cut.

The previz is 45 seconds and Seedance 2.5 tops out at 30 seconds per clip, so it goes in as two generations: the first 30 seconds, then the last 15.

What it does: Splits the job into one prompt per clip.

Here is what comes back. These are the two prompts the skill wrote for this previz, exactly as they went into Seedance 2.5. Every grey block is mapped to a sheet, and every cut has its timestamp.

What it does: Renders the first 30 seconds from part one of the previz plus the three reference sheets.

## 08 · Step 3: Generate the video / Let the skill write the prompt

[提示词](prompts/08.txt) · seedance_2_5 · 画幅未知 · 链接时长 15 秒 · 页面 Turn the previz <<<video_1>>> into the finished photoreal car commercial. This is the last 15 seconds of the same film: keep its length, every cut, every camera move and all motion exactly.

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
Naturally aspirated flat-six screaming to 9,000 rpm, hard upshift cracks and overrun pops, tyre howl, wind roar, tight whooshes on the whip cuts, sub-bass hits on the strobes. No voice. · 分辨率 未知

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ed74bcdd-504a-4204-876d-3d2a5eed9fd6.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ed74bcdd-504a-4204-876d-3d2a5eed9fd6.mp4>)

I don't write the video prompt by hand. I drop the Blender previz into Claude, turn on the prompt skill and type one line.

Download the skill below, then in Claude open Customize → Skills and upload previz-to-prompt.skill.

What it does: Turns the grey previz into a finished video prompt, with the exact timestamp of every cut.

The skill handles the most important rule: it tells the model that the grey blocks are pure placeholders. Follow their position, path and timing, and ignore their shapes. Then it maps every block to our sheets (the slabs on cylinders are the Porsche, the sphere on boxes is the driver) and lists the exact timestamp of every cut.

The previz is 45 seconds and Seedance 2.5 tops out at 30 seconds per clip, so it goes in as two generations: the first 30 seconds, then the last 15.

What it does: Splits the job into one prompt per clip.

Here is what comes back. These are the two prompts the skill wrote for this previz, exactly as they went into Seedance 2.5. Every grey block is mapped to a sheet, and every cut has its timestamp.

What it does: Renders the first 30 seconds from part one of the previz plus the three reference sheets.

What it does: Renders the last 15 seconds from part two of the previz, with two stills from part one added for continuity.
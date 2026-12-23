# Kling 4.5 is insane with animations

https://higgsfield.ai/@tudormorari/blogs/kling-4-5-is-insane-with-animations

## How I made a fire vs ice anime fight from one prompt with Kling 4.5

Day 8 of becoming an AI animator

This whole fight came out of one prompt, without a single image. Two fighters, an abandoned swimming hall, burning fists against freezing kicks, and a camera that moves like it's inside the fight. I made it with Kling 4.5, which is crazy good at anime. The secret is that you prompt it in anime language, and Claude writes that prompt for you.

Here's exactly how I did it, with the full prompt at the end.

### What you need

- Kling 4.5: go to higgsfield.ai, select Video and pick Kling 4.5. It's text to video, so you don't upload anything.
- Claude: it writes the prompt for you.

### Step 1: describe the characters and the place, down to the hair and the clothes

Kling keeps a character the same from shot to shot only if you describe them like a model sheet. "A fire guy and an ice girl" gives you a different person every cut. So give each one a name, an age, a hairstyle, an outfit and one signature detail:

KAGA: man about 25, tanned, short dark hair with one orange streak, black sleeveless training top with a burnt-orange sash, forearms that glow like coals.

SHIMO: woman about 24, pale, long ice-blue braid, cropped white jacket, wide dark-blue trousers, bare feet rimed with frost.

Do the same for the place. Write a short location map, so every shot happens in the same room:

An abandoned indoor swimming hall. An empty tiled pool basin 25 m long, a concrete diving tower, tall dirty windows along one wall, rusty pipes on the ceiling.

### Step 2: split the fight into short timed shots and tell the camera how to move

Anime fights feel fast because they cut a lot, so don't write one long action. Write a shot list with timecodes, two to four seconds each, and give the camera one clear move per shot:

0:02-0:06 Camera bursts out of the steam and circles them, shaking.
0:06-0:10 Camera races low beside SHIMO as she skates up the wall of the basin.
0:10-0:13 Camera on the diving tower looking down, crash zoom.

Add a CAMERA LIFE line too. Mine says the camera is "a living operator inside the fight": handheld shake, a jolt on every hit, whip pans, crash zooms. That one line is why it doesn't feel like a slideshow.

### Step 3: lock the anime style, the lighting and the sound

Kling decides how the whole thing looks from three short blocks:

- Style: hand-drawn 2D anime, clean line art, two-tone cel shading, animated on twos.
- Lighting: two moving light sources, orange from his fists and blue-white from her ice, with the steam glowing between them.
- Sound: a taiko drum with a hissing cymbal, a roll building up, total silence for three seconds, then one huge hit on the collision.

The silence before the big hit is the best trick in the whole prompt.

### Let Claude write it

You don't have to write all of this yourself. Open Claude and paste this, with your own idea in the first line:

Write me an anime prompt for Kling 4.5 (text to video, 30 seconds): a fire vs ice fight in an abandoned swimming hall.
Structure it in blocks: SCENE CONTEXT, CHARACTERS, LOCATION MAP, FIRST FRAME, CAMERA LIFE, SHOTS, PHYSICS, LIGHTING, AUDIO, STYLE, QUALITY.
Describe each character down to the hair and the clothes so they stay the same in every shot.
Split the fight into timed shots of 2 to 4 seconds and give the camera one clear move per shot.
Lock a hand-drawn 2D anime style with cel shading, two coloured light sources, and a sound design with a silence before the biggest hit.
Write everything as what should be there, never as what to avoid.

Then copy what Claude writes, go to Higgsfield, pick Kling 4.5, paste it in, and here you go.

### The full prompt






~~~text
SCENE CONTEXT
30-second hand-drawn 2D anime fight that mixes martial arts with elemental magic: burning fists against freezing kicks in an abandoned swimming hall, with steam as the third fighter. Exactly two characters: KAGA and SHIMO. Tone: fierce, hissing, spectacular.
CHARACTERS
KAGA: man about 25, tanned, short dark hair with one orange streak, black sleeveless training top with a burnt-orange sash, forearms that glow like coals; his fists burn with orange flame. SHIMO: woman about 24, pale, long ice-blue braid, cropped white jacket, wide dark-blue trousers, bare feet rimed with frost; her kicks trail white ice.
LOCATION MAP
An abandoned indoor swimming hall. An empty tiled pool basin 25 m long, a concrete diving tower, tall dirty windows along one wall, rusty pipes on the ceiling, puddles on the tiles.
FIRST FRAME
COMPOSITION: the message is that two opposites touch. Camera on the pool-floor tiles at 0.1 m, 107° FOV, tilted 15°. A burning fist enters from the left and a frost-white shin from the right; they meet on the right third a hand-width from the lens, and a white burst of steam is already swelling as the big mass; orange light paints the left of the frame and blue the right; the tile lines run on a diagonal. Lit pocket: the point of contact. Contrast pair: angular vs curved.
OPTICS
Ground and wall-run shots at 100° to 107°. Tower shot crash-zooms from 84° to 47°. Inside the steam: 63° with almost zero depth.
CAMERA LIFE
The camera is a living operator inside the fight: handheld shake in every shot, a hard jolt of the frame on every impact, whip pans that overshoot and snap back, crash zooms on reactions, late focus pulls, the lens getting splashed, dusted and knocked sideways. It runs, falls and flies with the fighters. Impact frames are the one moment it holds perfectly still.
SHOTS
0:00-0:02 Camera on the pool-floor tiles, handheld. A burning fist and a frost-white shin collide a hand-width from the lens and a white blast of steam swallows the frame.
0:02-0:06 Camera bursts out of the steam and circles them, shaking. KAGA throws a three-punch combination that leaves orange arcs hanging in the air; SHIMO turns each punch aside with a shin or a knee, and each block leaves a plate of ice that shatters.
0:06-0:10 Camera races low beside SHIMO. She skates on a ribbon of ice that she lays with every step, up the wall of the basin and along it, while fire blasts burst the tiles behind her heels and shards rattle against the lens.
0:10-0:13 Camera on the diving tower looking down, crash zoom. She leaps off the wall into a downward heel strike, a 3 m blade of ice growing from her heel; KAGA crosses his forearms and the flames flare.
0:13-0:16 Camera static at basin level. Three impact frames: blue screen with black silhouettes, orange screen with black silhouettes, white negative. The ice blade bursts into a thousand shards that flash into steam.
0:16-0:20 Camera inside the steam cloud, handheld, two glowing silhouettes, orange on the left and blue on the right. Fast macro glimpses: frost creeping over his wrist; a burning handprint on her sleeve; his fist charging, the knuckles glowing red, then orange, then white.
0:20-0:23 Camera at chest height, held still, total silence. The steam parts in a ring: both are in mid-lunge, face to face.
0:23-0:27 Camera tracks sideways with the blow, shaking hard. His white-hot punch meets her ice-armoured knee: every window of the hall blows outward in a row, the basin floor cracks from end to end and a ceiling pipe bursts.
0:27-0:30 Camera low and wide in the rain from the burst pipe, a broken tile blurred in the foreground. Half the hall is iced white, half is scorched black; they stand back to back on opposite thirds. They trade one line each in Japanese.
PHYSICS
Wherever fire and ice meet, steam bursts and hangs. Tiles glow under his feet and frost over under hers. Ice shatters in clean plates; flame leaves short-lived arcs. Water hisses on hot surfaces.
LIGHTING
Lock: a grey hall lit by two moving sources, orange from his fists and blue-white from her ice, with steam glowing between them; daylight breaks in when the windows blow out.
AUDIO
The only music is a taiko drum with a hissing cymbal: single hits at first, a roll building through the steam, total silence at 0:20-0:23, one huge hit on the collision. Roaring flame, cracking ice, violent hiss of steam, shattering glass, rushing water.
STYLE
Hand-drawn 2D anime action with clean confident line art, cel shading in two tones and painted backgrounds with real depth. Fight animation with bold smears, after-images, hand-drawn debris, dust and effects, strong poses and clear silhouettes. Animated on twos at 12 drawings per second with snappy timing. Every action is fast and decisive.
QUALITY
4K, crisp lines, stable faces, hair and outfits from the first frame to the last, well-drawn hands and feet, consistent colours, consistent screen direction, every hit readable.
POSITIVE CONSTRAINTS
Every frame is asymmetric: the subject sits on a third, the action line runs on a diagonal, and a blurred foreground object gives depth in every shot outside macro range. Each character keeps exactly the described look in every shot. All blood is glossy ink-black liquid with a thin white highlight. All signs, screens and labels show abstract colour blocks and simple pictograms. Every spoken line is in Japanese. Shots are joined by hard cuts unless a move is described as continuous.
~~~




### If something comes out wrong

- Faces or outfits change between shots: add more detail to CHARACTERS and repeat the signature detail (the orange streak, the ice-blue braid) inside the shots where they appear.
- The fight feels slow or floaty: make the shots shorter and give each one a single action and a single camera move.
- It looks 3D instead of drawn: strengthen the STYLE block with hand-drawn line art, cel shading and "animated on twos".
- The hits don't land: add impact frames and a moment of silence right before the biggest hit.

Swap the characters, the place and the two elements, keep the same structure, and you can make any anime fight you want.

Comment MANGA and I'll send you my prompts.
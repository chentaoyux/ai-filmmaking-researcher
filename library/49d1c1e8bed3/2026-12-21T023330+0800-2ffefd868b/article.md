# AI Animation Tutorial: Full Scene Breakdown

https://higgsfield.ai/@higgsfield.studio/blogs/ai-animation-tutorial-full-scene-breakdown

Wide action shots are the hardest test for AI video. A small character against a huge world, several layers of depth and a moving camera expose every weakness: fine textures blur, small figures morph, and fog and smoke break into bands.

This guide builds one such scene in HappyWan at native 4K with 10-bit color: Santa with an axe against a giant sea monster in a city covered in fog. It shows how the assets were designed, how the scene was generated in passes, and what the higher resolution and color depth change in the result.

The finished scene, 44 seconds, assembled from HappyWan 4K takes

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/6651d9ae-7a10-45a1-b8ca-20524ff73ba0.mp4>)

Here's what we'll cover:

- What 4K and 10-bit color change in a generated shot
- How to design characters and locations for wide shots
- How to build the scene in passes: opening, camera, main action and ending
- When 4K is worth using

## What 4K and 10-bit color change

- 4K is about detail. The frame has four times more pixels than 1080p, so fine textures stay sharp, and a shot can be cropped or punched in during the edit without going soft.
- 10-bit is about color. It stores over a billion colors instead of 16 million, so gradients stay smooth instead of breaking into visible bands, and there is more room in the color grade.

The scene is designed to test both. Each asset below has one thing to check in the 4K output: textures that should stay separate, small details that usually morph in motion, and light that should fade smoothly into shadow.

## The workflow

The scene is made in three stages:

- Claude turns a short request into a full prompt.
- Soul 2.0 generates the characters and locations. Every request gives four options, and one is selected.
- HappyWan generates the video in 4K from the prompt, with the selected images as references.

Each step below shows the request to Claude, the Soul 2.0 prompt it produced, the selected result and the reason for the choice.

## Step 1. Design the characters

### Santa

Santa has to feel heavy and calm: everyone else runs away, and he walks towards the monster. The request sets a broad, compact build, about six heads tall with shoulders three heads wide. It asks for front and back views and a portrait, so the silhouette, costume and face can be checked together. The sack, sleigh and helmet are left out to keep the design away from a greeting-card Santa or a Viking.

Request to Claude:

Write a SOUL 2.0 prompt for a battle-hardened Santa with a heavy build and a calm expression: roughly six heads tall, with shoulders three heads wide.

Give him a red wool coat, white fur trim and beard, and an axe as tall as he is. Use stylized 3D forms with painted textures.

Show front and back three-quarter views and a portrait on one sheet. No sack, sleigh, reindeer, glasses, armor or horned helmet.

Soul 2.0 prompt:

~~~text
Character model sheet on a neutral mid-grey seamless background, three non-overlapping views of the same character: on the left a full-body standing view in 3/4 front and a full-body standing view in 3/4 back, both head to toe with both feet visible; on the right a large head-and-shoulders close-up in 3/4 filling about a third of the sheet; identical original character on all views, original stylized 3D Santa Claus as a battle-hardened hero, about 6 heads tall, massive barrel chest and round strong belly, shoulders three heads wide, thick forearms, big hands, short powerful legs, square head, rosy cheeks, big rounded nose, deep-set steel-blue eyes with bright catchlights, bushy angular white eyebrows, a thin scar through the left eyebrow, thick white mustache, full white beard to mid-chest ending in one short braid tied with a small brass sleigh bell, red wool hat with a white fur band and a long drooping tail ending in a white pompom, heavy crimson wool coat to the knees with cream-white fur trim on the collar, cuffs and hem, wide black leather belt with a big square gold buckle, black leather gloves, dark red trousers tucked into heavy black boots with fur cuffs, a huge two-handed battle axe as tall as he is: dark wooden haft with a red leather grip, gold collar rings, broad crescent steel blade with a frost-white edge, palette: 60% crimson red, 30% cream white, 10% warm gold, standing with his weight on one leg, in the front view the axe head resting on the ground beside his boot with both hands on the haft, in the back view the axe resting on his shoulder, calm confident expression with half-closed eyes and a slight smirk under the mustache, face not perfectly symmetrical, high-end stylized 3D cinematic character render, sculpted slightly exaggerated forms, hand-crafted painterly textures on wool, fur, leather and steel, clean graphic silhouette, shadows as simple clean shapes, soft even studio light with a gentle rim light, the same light and grading on all views, pre-rendered cinematic trailer quality, no text, no watermark, no logos, no labels, no arrows, no frame borders, no extra limbs, every figure is the same character, no second character, no other people, not photorealistic, no babyface, no sack, no sleigh, no reindeer, no glasses, no horned helmet, no armor
~~~

Santa: the selected character sheet

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/0413c19c-d9a0-485c-953b-ed659f4d6b0c.png>)

Why this option:

- The face and costume have volume. The other options looked flat and illustrated.
- The moustache, heavy brow and weathered face give him a tougher character.
- The red coat and white beard keep him recognizable.

What to check in 4K: the design mixes rough wool, soft fur, leather and worn metal. At lower resolution these textures can blur into one soft surface when the character moves.

### The monster

The monster combines recognizable sea-creature parts (claws, shell plates and tentacles) into an asymmetrical mass with no clear head. Every piece is familiar, but together they do not form a known animal.

Request to Claude:

Write a prompt for a colossal sea-creature chimera with an irregular, asymmetrical body and no clear head.

Combine crab claws, armored shell plates, pale flesh, eyes and mouths, and different kinds of tentacles, including thick arms with rows of suckers.

Use wet surfaces, dark blue and violet tones, turquoise light and a low camera angle that makes it feel enormous.

Soul 2.0 prompt:

~~~text
A colossal chimera creature of unreadable form: a heaving, asymmetrical mass of mismatched animal parts fused together as if they grew into each other by accident. It has no clear front, back or head; its silhouette reads differently from every side, and the eye keeps failing to find where the body ends.

Body: a bulging, lopsided core, half armored and half soft. Patches of thick, overlapping crustacean shell plates, ridged and crusted with barnacles, are broken by stretches of bare, swollen, pale flesh with folds and creases, as if the armor had split open. Translucent membranes stretch between some plates, showing faint dark shapes moving underneath. Ragged gill frills open and close along the flanks. Several mouths sit in random places on the body: a vertical slit lined with small needle teeth, a round sucker mouth ringed with hooks, a wide lipless gash with rows of uneven teeth.

Tentacles: dozens of tentacles of three different kinds grow out of the mass at odd angles. Thick, muscular, octopus-like arms with rows of pale suckers on the underside. Long, smooth, eel-like whips that taper to thread-thin tips. Segmented, jointed tendrils covered in small armor rings. Some coil around each other, some hang limp, some reach and probe.

Claws: crab claws of very different sizes sprout from the body without any pattern. One enormous serrated claw with a jagged pincer grows from one side, a cluster of small snapping claws grows from the other, and several tentacles end in claws instead of tips, with hard shell suddenly replacing soft flesh mid-length. Jointed crustacean legs stick out of the underside, too many and uneven in length.

Eyes: eyes of different sizes scattered over the body: a single huge black glossy eye half sunk into the flesh, a cluster of small round eyes clumped together like eggs, and a few pale milky eyes on the tentacles themselves. Small spots of turquoise bioluminescence glow along the seams between plates and around the eye cluster.

Colors: dark wet slate-blue and deep bruised violet shell plates; pale pinkish-grey soft flesh; deep red-brown claws with ivory tips; ivory teeth and suckers; glossy black eyes; vivid turquoise glowing spots.

Composition: the single message of the frame is a thing too big and too wrong to understand. The camera is low, below the creature's lowest tentacles, looking up at it in three-quarter view with a wide lens, close enough that the nearest tentacle looms large. The main body mass is the big mass, filling the right two-thirds and running past the top edge of the frame. The giant claw is the medium mass on the left third, raised. The cluster of small eyes is the small detail, sitting on the upper-right thirds intersection. A thick suckered tentacle curls in from the lower-left foreground as a dark framing shape, and its S-curve leads the eye up through the frame to the eye cluster. The repeated suckers along the tentacles and the overlapping shell plates create the rhythm. The empty dark space in the upper left is negative space, with one thin tentacle reaching into it. Contrast pair: hard angular claws and shell plates against soft curved tentacles and flesh. The lit pocket that carries the eye is the turquoise-glowing eye cluster.

Lighting lock: a dark, empty environment with a thin layer of low mist at the bottom of the frame. One cool rim light from above and behind outlines the edges of the shell plates and tentacles. The turquoise bioluminescence is the only other light, glowing brightest around the eye cluster. Wet surfaces catch small highlights along the rim. Everything else falls into deep shadow.
~~~

The monster: the selected design

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/07ce24ea-3896-4aa5-b5d6-277650cf3eb9.png>)

Why this option:

- The limbs bend and coil like real tentacles, and the whole mass is balanced.
- The hard, angular shell contrasts with the soft, curling arms.
- There is no single face to look at, only scattered eyes.

What to check in 4K: characters with this many small details usually morph as they move. The test is how much fine texture holds in motion and whether it stays consistent from frame to frame.

### The reindeer

The reindeer follow the same idea as Santa: keep enough of the familiar design to stay recognizable and change one thing. The harness and bells connect them to Santa, and the mouth becomes a predator's jaw. The sheet includes a close-up with the mouth wide open. It establishes how far the jaw opens and where the teeth sit before a snarl is requested in motion.

Request to Claude:

Write a prompt for Santa’s reindeer reimagined as a powerful dark creature.

Give it shaggy black fur, long legs, large antlers and a huge mouth full of sharp teeth. Keep the Christmas details: a leather harness, white fur collar and brass bells.

Show front and back three-quarter views and a large head close-up with the mouth open. Keep one consistent design across the sheet.

Soul 2.0 prompt:

~~~text
16:9 wide horizontal character design sheet on a pure flat white background (#FFFFFF). One creature design shown in three views: Santa Claus's reindeer reimagined as a monstrous dark creature with a huge toothy maw. No environment, no ground plane, no snow, no text, no labels: only the creature and small soft contact shadows under the hooves.

MESSAGE: a familiar Christmas animal turned into a predator, yet still instantly read as Santa's reindeer through its harness. Feeling: festive and wrong at the same time.

CREATURE DESIGN: a tall, gaunt yet powerful reindeer with shaggy matte coal-black winter fur, crisp white frost crusted on the mane and shoulders, long sinewy legs ending in oversized split hooves. Its elongated skull splits open into a huge maw that tears back to the jaw hinge: several rows of long needle-sharp ivory teeth, dark slate-blue gums and lips peeled back, a dark tongue. Small deep-set eyes glowing pale ice-blue. Massive jagged antlers with many sharp tines, hung with thin icicles.

HARNESS: deep crimson leather straps across the chest, back and belly, a thick cream-white fur collar around the neck, rows of round polished brass sleigh bells along the straps, short loose leather traces hanging from the sides.

VIEWS, left to right:

1. LEFT: full body, front three-quarter view, standing four-square, head slightly lowered, antlers thrust forward, maw half open showing the teeth.
2. CENTER: large head-and-neck close-up, front three-quarter view, maw torn fully open to the jaw hinge, all rows of teeth and the gums visible, ice-blue eyes staring at the viewer, full antlers inside the frame.
3. RIGHT: full body, back three-quarter view, the harness straps and bell rows across the back, short tail, antlers seen from behind, head turned slightly over the shoulder.

COMPOSITION:

- camera height: eye level with the chest for the full body views, eye level with the eyes for the close-up; neutral and readable.
- lens: long ~29° FOV, camera far, flat true proportions like a model sheet.
- placement: three figures on vertical axes at x≈20%, x≈50%, x≈80%; both full body views share one baseline under the hooves at y≈90%; the open maw of the center head at y≈45%. Generous white space between the views, no overlaps, no tangents between neighbouring antlers.
- masses: BIG = the center head close-up; MEDIUM = the two full body views; SMALL = the bells, teeth and icicle details.
- leading lines: the antler tines and the line of the split jaw point toward the open maw in the center view.
- rhythm: the repeated beat of brass bells along the harness straps and the repeated rows of teeth.
- contrast pair: soft vs sharp. Shaggy matte black fur masses against needle teeth, jagged antlers and icicles.

LIGHTING LOCK: even soft studio key light from the upper left, gentle fill from the right, thin cool rim light on antler edges and fur tips to cut the black silhouette cleanly from the white background. The brightest, highest-contrast pocket is the open maw of the center head: ivory teeth and slate-blue gums against coal-black fur. Small soft grey contact shadows under the hooves only.

PALETTE: clean saturated colors on pure white: coal-black fur, ivory teeth, slate-blue gums and lips, glowing pale ice-blue eyes, deep crimson leather, cream-white fur collar, polished brass gold bells, crisp white frost. Pure, clear color separation, no muddy, greyish or washed-out tones, no background tint.

STYLE: dark fantasy creature design sheet, strong readable silhouettes, one consistent design across all three views.
~~~

The reindeer: the selected character sheet

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/7729f9b2-0ca0-45fb-a07d-784c866728b1.png>)

Why this option:

- The jaw is well constructed and the proportions work.
- The antlers and long legs give a clear silhouette, even against black fur.

What to check in 4K: the reindeer appear at two distances, close enough to read teeth and fur, and as a whole herd over the rooftops. The silhouette has to read from far away, and the texture has to hold in the close-up.

### The crowd and the police

Background characters do not need the same level of design as Santa, but they should not look like copies of one person. The crowd is a lineup of eight residents with different ages, builds and expressions. The police are made the same way: four officers in matching winter uniforms with different builds.

Request to Claude for the crowd:

Write a prompt for a lineup of eight different adult city residents in winter clothing.

Vary their ages, builds, faces and frightened expressions. Use a mostly muted winter palette with a few warm accents.

Show each person full length, without overlaps, in the same stylized, painted look as our characters.

Soul 2.0 prompt:

~~~text
Cast lineup sheet on a neutral mid-grey seamless background, eight different original adult city people standing in one row, evenly spaced, full body head to toe with both feet visible, non-overlapping, all in 3/4 front view, each with a frightened expression: wide eyes with bright catchlights, raised brows, lips parted, breath clouding in the cold; from left to right: an elderly man in a long grey overcoat and a flat cap, leaning on a cane; a heavyset middle-aged man in a dark navy puffer jacket and a knitted beanie; a young man in a khaki parka with a fur-trimmed hood; a young woman in a long white puffer coat with earmuffs; a courier in a bright orange jacket with a big insulated delivery backpack; an older woman in a long dark red coat and a fur hat, clutching a handbag; a businessman in a black wool overcoat over a suit with a grey scarf; a young woman in a mustard knitted hat and a navy duffel coat; mixed ages, body types and ethnicities, believable winter clothes with simple folds, a muted winter palette of grey, navy, brown and black with a few warm accents of orange, red and mustard, faces not perfectly symmetrical, high-end stylized 3D cinematic character render in the same render style as the reference, sculpted slightly exaggerated forms, hand-crafted painterly textures on wool, nylon and leather, soft even studio light with a gentle rim light, the same light on every figure, no text, no labels, no arrows, no frame borders, every figure is a different person, no duplicates, adults only, no weapons, not photorealistic, do not copy the character from the reference
~~~

The crowd: the selected lineup

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/86c005e1-e7cb-4d9f-9481-bee822994f98.png>)

Request to Claude for the police:

Write a prompt for four police officers in matching winter uniforms, with different ages and builds: an older sergeant, a young officer, a tall woman and a stocky one.

Show full-body three-quarter views in one row on grey, each holding a pistol pointed down. Match the reference's painted 3D style without copying its character. No overlaps, duplicates, text or insignia.

Soul 2.0 prompt:

~~~text
Cast lineup sheet on a neutral mid-grey seamless background, four different original adult police officers standing in one row, evenly spaced, full body head to toe with both feet visible, non-overlapping, in 3/4 front view: a broad older sergeant with a grey mustache, a young officer, a tall woman officer with her hair in a low bun, a stocky officer; all in the same generic winter police uniform: dark navy insulated jackets with silver reflective stripes on the arms and chest, dark navy peaked caps or knitted hats, black duty belts with holsters, dark trousers, black boots and gloves, each holding a black pistol pointed down in both hands; grim, tense expressions, eyes with bright catchlights, faces not perfectly symmetrical, high-end stylized 3D cinematic character render in the same render style as the reference, sculpted slightly exaggerated forms, hand-crafted painterly textures, soft even studio light with a gentle rim light, the same light on every figure, no text, no lettering, no badges with writing, no flags or national insignia, every figure is a different person, no duplicates, not photorealistic, do not copy the character from the reference
~~~

The police: the selected lineup

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/5c3e8a51-44bf-4526-ab3f-d244a140501b.png>)

Why these options:

- Crowd: the faces vary. Some people look shocked, some worried, and some are still working out what is happening.
- Police: each officer has a distinct silhouette, and the uniforms hold them together as a group.

## Step 2. Design the locations

All locations share one lighting idea: cold teal fog, deep blue shadows and small pockets of warm light. This keeps the scene continuous as it moves between the apartment, the street and the rooftops. The fog is also a color test: warm light should fall off smoothly into the blue shadows.

### The city from above

The widest view shows the city after the battle, so it also shows how big the fight was. Layers of rooftops disappear into the fog, and a line of warm lights leads the eye through the frame.

Request to Claude:

Write a prompt for a high aerial view of the city at night, after the battle.

Show rooftops rising out of still teal fog, with the main avenue running through the middle of the frame as a line of orange lights. Add the broken stump of the TV tower with thin smoke rising from it, and a small fire still burning on the avenue.

Use only deep navy, teal and dim orange, in the same stylized, painted look as our characters. No people or creatures.

Soul 2.0 prompt:

~~~text
Cinematic still, 16:9. A big city at night after the battle, seen from high above, utterly still. Stylized 3D in the look of a high-end cinematic trailer: sculpted, slightly exaggerated forms, hand-crafted painterly textures, clean graphic silhouettes, volumetric fog. Camera very high, looking down at a steep angle, wide lens, the main avenue running through the middle of the frame as a line of orange sodium lights glowing through the fog. A sea of still teal fog up to the middle floors, skyscraper tops and rooftops rising out of it in a repeating rhythm, the broken stump of a concrete TV tower on the upper right third with thin smoke rising from it, a small smouldering fire on the avenue, scattered orange glows under the fog. Only near-black navy, teal and dim orange. Lit pocket: the faint glow of the avenue in the middle of the city. No people, no creatures, no text.
~~~

The city from above: the selected view

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/b2fbcc39-9ec1-4f6e-9e59-7cdc27ba381f.png>)

Why this option:

- The orange line of the avenue runs from the foreground to the broken tower without breaking into patches.
- The rooftops fade towards the horizon, which gives a clear sense of scale.

What to check in 4K: how much rooftop detail holds through the fog and smoke.

### The avenue

The avenue is shown in the quiet moment before the attack: an empty street, fog swallowing the distance and orange light reflected on wet asphalt.

Request to Claude:

Write a prompt for an empty winter-night avenue in our painted 3D style, 16:9.

Look down the street from the right sidewalk, with a bus shelter in the foreground. Add parked cars, teal fog, orange streetlights reflected on wet asphalt and deep navy shadows with visible detail. No people, creatures or text.

Soul 2.0 prompt:

~~~text
Cinematic still, 16:9. A wide city avenue on a winter night, empty, the calm before the attack. Stylized 3D in the look of a high-end cinematic trailer: sculpted, slightly exaggerated forms, hand-crafted painterly textures, clean graphic silhouettes, dramatic lighting, volumetric fog. Camera at chest height on the right sidewalk, angled 3/4 down the avenue, short wide lens, the avenue running to a vanishing point on the left third. A bus shelter in the right foreground as the anchor; parked cars along both curbs and tall sodium streetlights repeating into the distance; wet asphalt mirroring their orange light; mid-rise apartment blocks with scattered yellow windows. Deep saturated teal-cyan fog fills the street up to the second floor and thickens into a dense wall far down the avenue, soft halos around every lamp. Near-black navy shadows with readable detail, no crushed blacks, warm orange pools of light, clean saturated color in the darkness. Lit pocket: the pool of light under the nearest streetlight. No people, no creatures, no text on any sign.
~~~

The avenue: the selected view

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/7bad2ee2-0c55-41d8-b323-bf5e87add8e5.png>)

Why this option:

- The street has depth and disappears into the fog.
- Red taillights add a small warm accent.
- There is clear space to introduce Santa.

### The TV tower and the apartment

The last two locations keep the same palette and painted look and change the camera and the staging.

Soul 2.0 prompt for the TV tower:

~~~text
Cinematic still, 16:9. A tall concrete TV tower at night rising out of a sea of teal fog. Stylized 3D in the look of a high-end cinematic trailer: sculpted, slightly exaggerated forms, hand-crafted painterly textures, clean graphic silhouettes, dramatic lighting, volumetric fog. Camera low on a nearby rooftop looking up, short wide lens, the tower rising diagonally from the lower right toward the upper left third, black starless sky as negative space on the right. A slender concrete shaft with an observation pod near the top and a thin antenna mast crowned with red beacons repeating up the mast; dark rooftop edges and water tanks as heavy masses in the foreground; deep saturated teal-cyan fog rolling around the lower half of the tower, glowing from the city lights beneath. Near-black navy shadows with readable detail, red beacons, an orange glow under the fog. Lit pocket: the red beacons. No people, no creatures, no text.
~~~

Soul 2.0 prompt for the apartment:

~~~text
Cinematic still, 16:9. A cozy empty apartment living room at night on a high floor, the calm before it happens. Stylized 3D in the look of a high-end cinematic trailer: sculpted, slightly exaggerated forms, hand-crafted painterly textures, clean graphic silhouettes. Camera at eye level in a corner, short wide lens, angled 3/4 toward a large window filling the right two-thirds of the frame. A soft sofa and a rug in the left foreground, a warm ceiling lamp as the only light, deep saturated teal-cyan fog pressed flat against the outside of the glass, glowing faintly. Warm amber inside against cold teal outside. Lit pocket: the lamp's pool of light on the rug. No people, no phone, no text.
~~~



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/f1d76ec9-b4c9-415d-b161-819e579d539d.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/f0ecfbcc-dc3b-4bdc-a347-6898e98c1a04.png>)

- TV tower: the tilted frame and dark foreground shapes place the camera under the building, and the tower keeps a clear silhouette.
- Apartment: the room still feels warm and sheltered. The fog is mostly outside, and a building seen through the window adds depth.

Each location gives the creature a different scale: a room it can reach into, a street it can cross, a tower it can bring down and a whole city it leaves behind.

## Step 3. Generate the scene in passes

The scene is not generated in one take. Each pass solves one task, and only the strongest sections go into the edit. For every pass, Claude receives the story beats and the references and writes the HappyWan prompt.

### Pass 1. The opening

The scene starts inside the apartment, so the viewer can read the room before the window breaks. Then the tentacles and fog come at the camera and carry it down to the street. The fog does two jobs: it gives the creature a place to emerge from, and it connects the locations.

The first batch was generated at 1080p alongside 4K to compare the two. All later passes were generated in 4K only.

Request to Claude:

Write a HappyWan prompt for a 45-second sequence using our character, axe and location references

Tentacles break into an apartment, sweep through the police and crowd, and bring down the TV tower beside Santa. He fights with his axe, gets thrown into a car, then runs along the tentacles, cutting through them.

The creature pulls him into the fog. A white-gold magical flash turns the monster into Christmas decorations across the city.

Use the fog to connect the apartment and street. Keep our painted, stylized 3D look, teal fog and warm firelight. Include sound effects, with no music or subtitles.

The request describes the full 45-second sequence. The 4K take used in the edit is a 12-second version of the opening alone; its prompt is below.

The opening, generated in 4K, 12 seconds. The first 5 seconds went into the final edit

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/61d0a8dc-04b5-4d4c-8a5e-115db3844621.mp4>)

HappyWan prompt:

~~~text
The living teal fog and its tentacles break into an empty apartment high above the city, the camera escapes ahead of the flood through the fog down to the avenue, where a tentacle sweeps away a police barricade and the fog closes over everything. One continuous take in the style of a AAA game cinematic trailer.

PLATE. Stylized 3D in the look of a AAA game cinematic trailer: sculpted, slightly exaggerated forms, hand-crafted painterly textures, clean graphic silhouettes, dramatic lighting with strong rim light, volumetric fog and light shafts, flying sparks, glass shards and debris. Two places joined by the fog: an empty apartment on a high floor, and the avenue of parked cars, sodium streetlights and wet asphalt <<<image_1>>>, rebuilt as stylized 3D from its painterly design. A very dark winter night. Deep saturated teal-cyan fog fills the city. The fog is alive: it drifts and breathes in slow layers, creeps along the ground, swirls around everything that moves and blooms into halos around every light. Near-black navy shadows, the warm amber of the ceiling lamp, orange sodium streetlights, the turquoise glow of the suckers, red and blue police strobes. The colors stay clean and saturated inside the darkness.

CHARACTERS. THE POLICE: officers in dark winter uniforms and caps behind a barricade of police cars with red and blue light bars. THE PEOPLE: people in winter coats, hats and scarves flee along the sidewalks behind the barricade toward frame left, breath clouding in the cold. THE TENTACLES: colossal tentacles reaching down out of the fog. Each is as thick as a bus near the tip, with wet grey-violet skin crusted with rounded barnacles, a pale underside lined with rows of suckers that glow faint turquoise, and armored segmented rings near the end, finishing in a jointed crab claw with serrated pincers. They move slowly and heavily, coiling and sliding like a giant octopus, and strike suddenly. Where they fill a space, the flesh swells and buds into a formless glistening mass that swallows everything in it. The fog and the tentacles always travel from frame right to frame left.

Shot 1 · 0:00–0:04 · BREACH · medium · eye level · inside an empty apartment on a high floor · the window in the right two-thirds.
Message: it comes into your home. The room is empty: a sofa, a rug and a warm ceiling lamp, teal fog pressing on the glass. The window bursts inward, and the fog and the tentacles flood in like water through a broken dam, overgrowing into a glistening mass that races over the floor, the walls and the ceiling. The fog surges ahead of the mass, rolls across the room and swallows the lens. Camera: pulls back fast across the room ahead of the flood, drifting left, until the fog closes over the lens. Contrast: cozy room against formless mass. Light: the swinging lamp as key; lit pocket, the turquoise suckers.

FOG PASSAGE · 0:04–0:06 · the frame filled edge to edge with teal fog.
Message: the fog carries us down into the street. The camera keeps travelling inside the fog: dense teal layers stream past the lens from right to left, the warm glow of the lamp sinks away behind, and red and blue strobe light starts pulsing inside the fog ahead, brighter with every pulse. The fog thins and parts, and the avenue opens up. Camera: the backward pull turns into a smooth sideways glide to the left as it sinks to street level. Light: the strobes pulsing inside the fog as key.

Shot 2 · 0:06–0:10 · POLICE · wide · eye level, side-on to the avenue <<<image_1>>> · the barricade across the middle of the frame.
Message: guns change nothing. Side-on, a barricade of police cars blocks the avenue, red and blue strobes flashing, officers firing toward frame right, sparks bouncing off the armored rings of a tentacle sliding in from frame right. It sweeps through the barricade from right to left, flinging cars and officers into the air like toys, and its swelling flesh rolls over the rest and swallows them, strobes still flashing inside it. Camera: tracks sideways to the left along the barricade with the tentacle, jolting with each impact. Contrast: small muzzle flashes against the huge slow mass. Light: the strobes as key; lit pocket, the strobes flashing inside the flesh.

FOG OUT · 0:10–0:12 · the frame filled edge to edge with teal fog.
Message: the fog takes the street. Behind the tentacle a wall of teal fog rolls in from frame right, flows over the swallowed barricade and over the lens, and fills the whole frame. The red and blue pulse inside the flesh dims under the fog, and the frame holds on clean drifting teal fog. Camera: keeps gliding slowly left inside the fog. Light: the fog glowing softly from within.

CAMERA AND EDIT LAW. 16:9. A AAA game cinematic trailer camera: one continuous take from the first frame to the last, the camera keeps moving the whole time, its travel always flows toward frame left, jolting on hits. The passage from the room to the avenue happens in camera, physically through the fog in front of the lens. Every action reads clearly: strong diagonals, key subjects on a third, heavy masses weighing frame right.

GRADE AND AUDIO. Low-key contrast with deep navy blacks, saturated teal-cyan fog, warm amber and orange practicals, red and blue strobes. Diegetic sound only, dialogue-free and score-free. From the first frame to the last the city's air-raid sirens wail over everything. Glass bursting, the wet roar of overgrowing flesh; inside the fog every sound turns muffled and the sirens echo; then gunfire and ricochets ringing off the armored rings, cars crashing and crumpling, the wet roll of the flesh; at the end the fog muffles everything down to the sirens.

CONSTRAINTS. Count of cuts: zero; one continuous take. Count of people in the apartment: zero; it holds only a sofa, a rug and a ceiling lamp. Creature visibility: only tentacles, claws and their overgrown mass; their source stays hidden in the fog above. Screen direction: the fog, the tentacles and the camera move from frame right to frame left throughout. Officers stay intact as they are flung and swallowed. Every sign and screen is blank. Deep night in every frame. Continuity: the window stays broken; cars and officers flung by the tentacle stay where they land; the swallowed part of the barricade stays inside the flesh with its strobes flashing. The last frame is pure drifting teal fog.
~~~

What 4K and 10-bit show:

- The room is readable before the window breaks, and the move through the fog to the street feels continuous.
- The fog and smoke fade smoothly across the city instead of turning into stripes.

### Pass 2. Move the camera into the fight

With the opening in place, the second pass puts the camera closer to the action. Three angles are tested: from the axe head as it swings, from inside the car when Santa hits it, and along the tentacles as he runs across them.

Request to Claude:

Write a prompt for another 45-second version of the same sequence.

Keep the story, characters, painted look, lighting and sound treatment.

Make the camera more involved in the action: use low, tilted angles, a view from the axe head during the swing, and a camera inside the car looking through the windshield when Santa hits it.

Track along the tentacles as Santa jumps between them and cuts through them. Keep his movements and the axe contacts clear.

The camera pass, generated in 4K, 45 seconds. Seconds 17–26 went into the final edit

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/30542b7b-8589-46e7-9656-d7cd24ddfa2d.mp4>)

HappyWan prompt:

~~~text
Countless colossal tentacles tipped with crab claws pour into a crowded city drowned in living teal fog on a winter night while the air-raid sirens wail. They burst into homes, sweep away the police, snatch people from the streets and cut down the TV tower, whose burning top crashes down one step from Santa Claus, and he does not even flinch. Then he fights the monster with a huge battle axe: he is thrown, runs along the tentacles hacking through them, is grabbed and dissolves into the fog, and there a magical light awakens and bursts over the city in a blinding flash, and the whole monster turns into New Year decorations that dress the city. Eleven shots in the style of a AAA game cinematic trailer.

PLATE. Stylized 3D in the look of a AAA game cinematic trailer: sculpted, slightly exaggerated forms, hand-crafted painterly textures, clean graphic silhouettes, dramatic lighting with strong rim light, volumetric fog and light shafts, flying sparks, debris and slime spray. The places are rebuilt as stylized 3D from painterly designs: the avenue of parked cars, sodium streetlights and wet asphalt <<<image_1>>>; the TV tower above the fog crowned with red beacons <<<image_2>>>. A very dark winter night. Deep saturated teal-cyan fog fills every street. The fog is alive: it drifts and breathes in slow layers, creeps along the ground, swirls around everything that moves, blooms into halos around every light and glows orange over fires. Near-black navy shadows, warm orange sodium lamps, yellow windows, red beacons, the turquoise glow of the suckers, red and blue police strobes, orange fire, and from 0:34 a white-gold magical light. The colors stay clean and saturated inside the darkness.

CHARACTERS. THE PEOPLE: the city is crowded. People in winter coats, hats and scarves fill every street and flee in panic: wide eyes, screaming mouths, breath clouding in the cold, hands clawing and reaching. SANTA CLAUS, the hero: huge and broad-shouldered, powerful as a warrior, with a full white beard, rosy cheeks and fierce eyes, in a red coat with white fur trim, a wide black belt with a gold buckle, black boots and a red hat with a white pompom. He wields a huge two-handed battle axe with a long dark haft and a broad crescent steel blade with a frost-white edge. THE TENTACLES: countless colossal tentacles reaching down out of the fog and the sky. Each is as thick as a bus near the tip and thicker than a building higher up, with wet grey-violet skin crusted with rounded barnacles, a pale underside lined with rows of suckers that glow faint turquoise, and armored segmented rings near the end, finishing in a jointed crab claw with serrated pincers. They move slowly and heavily, coiling, wrapping and constricting like a giant octopus, and strike suddenly, faster than the eye can follow. Where they fill a space, the flesh swells and buds into a formless glistening mass that swallows everything in it. A cut tentacle sprays thick grey-violet slime, and the severed part thrashes and goes still. The fog and the tentacles sweep in from frame right; up close they strike from any side.

Shot 1 · 0:00–0:03 · BREACH · wide · worm's-eye from the floor, tilted 30 degrees · the window small in the upper right corner, a sofa leg as a huge dark mass on the left edge, the floor stretching toward the lens.
Message: it comes into your home. The room is empty: no one is in it, only a sofa, a rug and a warm ceiling lamp, teal fog pressing on the glass. The window bursts inward, and the fog and the tentacles flood in like water through a broken dam and overgrow into a glistening mass that races across the floor straight at the lens. Camera: lies on the floor in the far corner and skids backward along the floorboards ahead of the flood until the mass swallows the lens. Contrast: cozy room against formless mass. Light: the swinging lamp as key; lit pocket, the turquoise suckers.

CUT ON BLACK: out of the black red and blue strobes flash on and open the next shot.

Shot 2 · 0:03–0:06 · POLICE · wide · side-on, lens just above the asphalt, steep Dutch tilt · the police cars as dark masses cut by the top edge of the frame, the tentacle entering from the right edge.
Message: guns change nothing. Side-on at road level beside a barricade of police cars blocking the avenue <<<image_1>>>, red and blue strobes flashing, officers firing toward frame right, sparks bouncing off the armored rings of a tentacle sliding in. It sweeps through the barricade, flinging cars and officers into the air like toys, one car tumbling right over the lens, and its swelling flesh rolls over the rest and swallows them, strobes still flashing inside it. Camera: skids sideways along the asphalt between the tires, tilted hard, jolting with each impact. Contrast: small muzzle flashes against the huge slow mass. Light: the strobes as key; lit pocket, the strobes flashing inside the flesh.

SMASH CUT: from the gunfire straight into the screams of the crowd.

Shot 3 · 0:06–0:09 · PEOPLE · close-up · a camera rig strapped to a running woman's chest, facing her · her face locked on the left third, the crowd and the fog shaking behind her on the right.
Message: they hunt people. A woman runs with the fleeing crowd, her face locked in the frame while the world shakes behind her: wide eyes, screaming mouth, breath clouding in the cold, screaming faces streaming past around her, tentacles whipping out of the fog behind and snatching people one after another. A claw catches her by the coat and yanks her straight up, and the camera goes up with her: the crowd and the street fall away below, and the fog swallows the frame. Camera: fixed to her body the whole time, her face steady while the world lurches, then flung upward with her. Contrast: one face held still against the shaking crowd. Light: sodium streetlights as key; lit pocket, her face.

MATCH CUT on upward motion: the rush upward carries into the next shot.

Shot 4 · 0:09–0:12 · SHEAR · wide · from the very top of the TV tower <<<image_2>>>, looking straight down the shaft · the shaft running from the lower left corner down into the fog, a red beacon huge in the right foreground.
Message: the tallest thing in the city falls. From the top of the tower beside a red beacon, the shaft drops away into the fog. Tentacles coil up the shaft toward the lens and squeeze: the concrete cracks, the shaft buckles, and far below a giant claw closes its pincers around it and shears through it in one snap, sparks pouring from the cut. The top tips over with the camera on it, the beacon swinging through the frame, catches fire and falls; the city spins up toward the lens. Camera: rides the top of the tower through the fall, tumbling. Contrast: straight shaft against curved coils. Light: the red beacon as key; lit pocket, the sparks at the cut.

HARD CUT on the fall: the next shot opens as the burning top plunges into the frame from above.

Shot 5 · 0:12–0:17 · NEAR MISS · wide, then medium · worm's-eye from the asphalt, tilted · Santa towering on the left third, the falling top in the upper right corner.
Message: the falling sky does not move him. Seen from the asphalt at his boots, Santa strides toward the fog with the battle axe on his shoulder, the last fleeing people leaping over the lens. The burning top of the TV tower plunges out of the sky in the upper right corner and slams into the asphalt one step beside him, filling the right half of the frame with fire, red beacons still blinking, and a blast of fire, dust and debris rolls over him. He does not flinch. He stands still in the blast, coat and beard whipping in the hot wind, embers swirling around him like an aura, his eyes calm and half-closed, a slight smirk under the beard, a slow breath of steam. As the dust clears, he rolls his shoulders and walks on past the burning wreck, stepping right over the lens. Camera: lies on the asphalt and, in slow motion, slowly rolls a quarter turn as he stands in the blast; speed snaps back as his boot steps over it. Contrast: the colossal wreck against the man who does not move. Light: the fire of the wreck as rim light; lit pocket, his calm face.

HARD CUT on his boot.

Shot 6 · 0:17–0:20 · FIRST BLOW · medium · a camera fixed to the axe head, looking back along the haft · his hands and face locked on the lower left third, the city whirling behind him.
Message: he strikes first. A tentacle rears out of the fog and strikes down at him; he swings the axe in one huge arc, the world whirling behind his locked face and hands, and the claw rushes into the frame and is cleaved clean off; in slow motion it spins away trailing slime, then speed snaps back and it crashes into a parked car. Camera: fixed to the axe head through the whole swing, ramping into slow motion on the blow. Contrast: his steady face against the whirling world. Light: fire as rim light; lit pocket, his face and the edge of the blade.

HARD CUT on the crash.

Shot 7 · 0:20–0:23 · THROWN · wide · from inside a parked car, looking up through the windshield at a steep angle · the roof edge and the A-pillar as a black frame across the top and the left.
Message: the monster hits back. Through the windshield of a parked car, a tentacle swings in like a battering ram and slams into him; he flies across the avenue straight at the car and slams back-first into the windshield. The intact glass instantly fractures into a spiderweb of cracks radiating from the point of impact, directly in front of the lens. The windshield holds together as he rolls off over the hood, lands in a crouch with the axe still in his hands and charges back. Camera: locked inside the car, shaking with the impact. Contrast: the web of cracks in the foreground against the small figure charging back into the fight. Light: streetlights as key; lit pocket, the cracked windshield.

CUT ON ACTION: his charge carries into the next shot.

Shot 8 · 0:23–0:28 · RUN · wide to medium · skimming the back of a tentacle just ahead of him, the horizon tilting · Santa on the right third, the street far below at the left edge.
Message: he takes the fight to them. He leaps onto a tentacle lying across the avenue and runs up along it toward the lens as it rises, chopping through it under his boots; at the top he cleaves through the claw and jumps to the next tentacle in midair, hacks through it on the way down and lands on a third, sliding down its back in a spray of slime as severed pieces fall into the fog. Camera: skims backward over the barnacles just ahead of him, the city tilting through the frame, and rolls upside down with him through the jump, the street hanging overhead. Contrast: the small running figure against the colossal tentacles. Light: fire and the turquoise suckers as key; lit pocket, the axe flashing at each blow.

HARD CUT on the landing.

Shot 9 · 0:28–0:31 · TAKEN · medium · from inside the fog wall, looking out · Santa on the left third, the burning avenue behind him on the right.
Message: he lets the fog take him. Claws close on his arm and his leg, and coils wrap his chest. He stops fighting: he lowers the axe, his face goes calm, eyes half-closed, a slow breath of steam, and the coils draw him forward into the fog toward the lens. As the fog closes around him, his figure softens and dissolves into the mist, the red of his coat fading last, until only drifting fog is left where he was. At that moment every siren in the city stops. Camera: sits still inside the fog wall, looking out as he is drawn into the haze right in front of the lens. Contrast: the solid red figure against the dissolving mist. Light: the turquoise suckers as key; lit pocket, the last trace of red in the fog.

MATCH CUT on the fog: the empty drifting fog where he vanished becomes the fog lying over the whole city in the next shot.

Shot 10 · 0:31–0:37 · BREATHER · extreme wide · straight down from far above the city, like a map · the avenue running diagonally from the lower left corner to the upper right, the light on the lower right third.
Message: the city is lost, and then a light wakes. From straight above, the city lies still under the fog. The tentacles slowly sink back into it and go still, coils settling over the rooftops, the burning top of the TV tower smouldering on the avenue, embers drifting up. No sirens, no screams: for a long beat nothing moves. Then, deep in the fog where Santa dissolved, a faint white-gold light kindles and pulses, brighter with every pulse; beams of light pierce up out of the fog toward the lens, sparkles swirl in slow spirals, a small silhouette with a raised axe shines in the heart of the light, and the tentacles around it writhe and recoil. Camera: locked and still through the silence, then a slow drop toward the light as it grows. Contrast: the dead still city against the waking light. Light: the dim glow of fires under the fog, then the white-gold light as key; lit pocket, the light on the lower right third.

FLASH CUT: the light bursts to white.

Shot 11 · 0:37–0:45 · TRANSFORMATION · extreme wide, diving into a corkscrew flight, rising at the end · one continuous shot, the horizon rolling.
Message: the monster becomes the holiday. Out of the white, high above the city, the blinding flash fades into a soft ring of white-gold light rolling outward over the rooftops from where Santa vanished. The camera dives down into the city and corkscrews along a colossal tentacle just behind the wave of light, skimming its surface, and as the light passes over it, the tentacle transforms smoothly and organically, like growth, completely, from the claw to where it rises out of sight: its barnacles swell into shining glass baubles, its suckers warm into strings of glowing lights, its armored rings turn to gold tinsel, its grey-violet skin softens into a thick garland of fir branches, and the claw at its tip unfolds into a giant glowing star. The camera flies on from tentacle to tentacle between the buildings and through loops of garland as every one of them turns entirely into decorations draped around the buildings, the overgrown masses in the streets turn into drifts of tinsel and fir branches, the teal fog turns into gently falling snow, and people in the streets stop and look up. Nothing of the monster is left anywhere: no grey-violet skin, no suckers, no claws, no slime, only decorations. At the end the camera rises over the whole city glowing with New Year decorations under the black sky, fireworks blooming, the horizon still tilted, Santa standing small in the snow on the lower left third, and holds. Camera: one continuous flight: dive, corkscrew along the tentacles, rise and hold. Contrast: the cold monster against the warm festive light. Light: the wave of magical light as key, then the decorations themselves; lit pocket, the star where the first claw was, on the upper right third.

CAMERA AND EDIT LAW. 16:9. A AAA game cinematic trailer with a reckless camera. Nothing is centered: the key subject always sits on a third or near an edge, with a huge foreground mass or empty space opposite it. Every shot takes an unusual camera position, written after "Camera:": on the floor, at asphalt level, strapped to a body, riding a falling object, fixed to the axe, inside a car, skimming a tentacle, inside the fog, straight above, upside down; horizons are tilted unless a shot says otherwise. Speed ramps into slow motion on every big impact and back to full speed, the camera jolting on hits. Every action still reads clearly: one main action per shot. The first twelve seconds cut fast; from Santa's entrance the shots grow longer; after his capture comes one still, silent breather; the last eight seconds are one continuous flight. Each transition is exactly the one named between the shots. No cross-dissolves and no fades between shots.

GRADE AND AUDIO. Low-key contrast with deep navy blacks; from 0:37 the palette turns festive under the same black sky: warm gold, red, green and white lights, fireworks and snow. Diegetic sound only, dialogue-free and score-free. From the first frame the city's air-raid sirens wail over everything until every siren stops at once at 0:30. Under them: glass bursting, the wet roar of overgrowing flesh, gunfire and ricochets, the screams of the crowd, steel shrieking as the tower is sheared. At the near miss, a deafening impact, then in the slow motion all sound sinks to a low roar of fire and his slow breath, and snaps back as he walks on. Then the fight: Santa's heavy steps, the whoosh and chop of the axe, metal crumpling under him, wet thuds, slime splashing, his grunts. As the fog takes him, all sound drains away with him. Then the breather: silence, only wind, the crackle of the smouldering wreck and a distant car alarm; then a low magical hum swelling with each pulse of light, a deep resonant boom of the flash, then the soft rushing of the wave of light, glass chiming as baubles form, bells ringing all over the city, fireworks, the hush of snow.

CONSTRAINTS. Count of shots: eleven, in the stated time windows; each shot is one continuous shot, and the only cuts are the named ones. Creature visibility: only tentacles, claws and their overgrown mass appear; their source stays hidden in the fog above. The room in Shot 1 is empty: no people and no phone. Santa appears from Shot 5 on and looks the same in every shot, the axe always in his hands or on his shoulder; in Shot 9 he dissolves into the fog, and after that he appears only as a glowing silhouette in Shot 10 and small in the snow at the end of Shot 11. Every street is crowded with people. No gore: cut tentacles spray only grey-violet slime. The glow in the fog is a white-gold magical light, not colored garland lights. The transformation is smooth and continuous, like growth, with no explosions. No timestamps, overlays or text; every sign and screen is blank. It stays deep night to the last frame: no dawn comes. Continuity: whatever is broken or crushed stays that way; the TV tower is sheared at 0:11, and its burning top lies on the avenue beside Santa's path from 0:13; by 0:43 the monster is gone completely: every tentacle, claw and overgrown mass in the city has turned entirely into New Year decorations, and no grey-violet skin, sucker, claw or slime remains anywhere.
~~~

What was kept:

- The view from inside the car: the windshield cracks as Santa hits it.
- The fight on the tentacles: the monster's body becomes the ground he fights on.

What 4K shows: the rows of suckers on the tentacles morph less than at 1080p, although the morphing has not disappeared completely.

### Pass 3. The main take

The third pass is the base for the whole edit. The frame becomes a wider 21:9, and the ending changes: after the monster pulls Santa into the fog, he whistles and the reindeer fly in. The rescue and the final payoff are left for separate passes.

Request to Claude:

Write a prompt for a 45-second action sequence using our character, axe and location references.

Tentacles break into an apartment, attack the crowd and police, and bring down the TV tower. Santa walks towards the danger, fights with his axe, gets thrown into a car, then attacks from on top of the tentacles.

Change the ending: the monster pulls him into the fog. He whistles, and his fanged reindeer fly in over the city.

Keep our painted, stylized 3D look, teal fog and warm firelight. Use varied camera angles, clear action and sound effects, with no music or subtitles.

The main take, generated in 4K, 45 seconds

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/c55cd9c6-0510-443e-8cd9-48e71f2ab9ab.mp4>)

HappyWan prompt:

~~~text
Countless colossal tentacles tipped with crab claws pour into a crowded city drowned in living teal fog on a winter night while the air-raid sirens wail. They burst into homes, snatch people from the streets, sweep away the police and cut down the TV tower, whose burning top crashes down one step from Santa Claus, and he does not even flinch. He walks against the fleeing crowd into the fight with a huge battle axe: he is thrown, runs along the tentacles hacking through them, and is grabbed and dragged into the fog, fighting to the very last. From inside the fog he whistles, and his reindeer come flying to the city: a herd of fanged, furious beasts that dive into the tentacles. Fourteen shots in the style of a AAA game cinematic trailer.

PLATE. Stylized 3D in the look of a AAA game cinematic trailer: sculpted, slightly exaggerated forms, hand-crafted painterly textures, clean graphic silhouettes, dramatic lighting with strong rim light, volumetric fog and light shafts, flying sparks, debris and slime spray. The places are rebuilt as stylized 3D from painterly designs: the avenue of parked cars, sodium streetlights and wet asphalt <<<image_1>>>; the TV tower above the fog crowned with red beacons <<<image_2>>>. A very dark winter night. Deep saturated teal-cyan fog fills every street. The fog is alive: it drifts and breathes in slow layers, creeps along the ground, swirls around everything that moves, blooms into halos around every light and glows orange over fires. Near-black navy shadows, warm orange sodium lamps, yellow windows, red beacons, the turquoise glow of the suckers, red and blue police strobes, orange fire, and the icy-white glow of the reindeer's eyes. The colors stay clean and saturated inside the darkness.

CHARACTERS. THE PEOPLE: the city is crowded. People in winter coats, hats and scarves fill every street and flee in panic: wide eyes, screaming mouths, breath clouding in the cold, hands clawing and reaching. SANTA CLAUS, the hero: huge and broad-shouldered, powerful as a warrior, with a full white beard, rosy cheeks and fierce eyes, in a red coat with white fur trim, a wide black belt with a gold buckle, black boots and a red hat with a white pompom. He wields a huge two-handed battle axe with a long dark haft and a broad crescent steel blade with a frost-white edge. THE REINDEER: Santa's herd, dozens of powerful flying reindeer bigger than horses, dark brown fur frosted white at the tips, huge branching antlers, heavy hooves trailing frost as they gallop through the air, red leather harnesses with gold buckles and small brass bells; their faces are fierce: eyes narrowed and glowing icy white, lips pulled back over rows of sharp fangs, steam blasting from their nostrils. THE TENTACLES: countless colossal tentacles reaching down out of the fog and the sky. Each is as thick as a bus near the tip and thicker than a building higher up, with wet grey-violet skin crusted with rounded barnacles, a pale underside lined with rows of suckers that glow faint turquoise, and armored segmented rings near the end, finishing in a jointed crab claw with serrated pincers. They move slowly and heavily, coiling, wrapping and constricting like a giant octopus, and strike suddenly, faster than the eye can follow. Where they fill a space, the flesh swells and buds into a formless glistening mass that swallows everything in it. A cut tentacle sprays thick grey-violet slime, and the severed part thrashes and goes still. The fog and the tentacles sweep in from frame right; up close they strike from any side.

Shot 1 · 0:00–0:03 · BREACH · wide · worm's-eye from the floor, tilted 30 degrees · the window small in the upper right corner, a sofa leg as a huge dark mass on the left edge, the floor stretching toward the lens.
Message: it comes into your home. The room is empty: no one is in it, only a sofa, a rug and a warm ceiling lamp, teal fog pressing on the glass. The window bursts inward, and the fog and the tentacles flood in like water through a broken dam and overgrow into a glistening mass that races across the floor straight at the lens. Camera: lies on the floor in the far corner and skids backward along the floorboards ahead of the flood until the fog swallows the lens. Contrast: cozy room against formless mass. Light: the swinging lamp as key; lit pocket, the turquoise suckers.

THROUGH THE FOG: the fog fills the whole frame, and the camera pushes straight through it and bursts out of it onto the street in the next shot.

Shot 2 · 0:03–0:06 · PEOPLE · close-ups in motion · low, rushing out of the fog at the crowd's heels · the fleeing crowd filling the left two-thirds, the street running away toward the upper left.
Message: they hunt people. The camera bursts out of the fog onto the street and rushes after the fleeing crowd at their heels, as if it were the fog itself. People look back over their shoulders straight into the lens: wide eyes, screaming mouths, breath clouding in the cold. Tentacles shoot past the lens on both sides and snatch people from the crowd one after another, whisking them up out of frame. A woman in a long camel coat and a red scarf looks back right into the lens and is yanked straight up into the fog. Camera: rushes low behind the crowd, gaining on them. Contrast: warm frightened faces against the cold fog. Light: sodium streetlights as key; lit pocket, the faces looking back.

SMASH CUT: from the screams straight into gunfire.

Shot 3 · 0:06–0:09 · POLICE · wide · side-on, lens just above the asphalt, steep Dutch tilt · the police cars as dark masses cut by the top edge of the frame, the tentacle entering from the right edge.
Message: guns change nothing. Side-on at road level beside a barricade of police cars blocking the avenue <<<image_1>>>, red and blue strobes flashing, officers firing toward frame right, sparks bouncing off the armored rings of a tentacle sliding in. It sweeps through the barricade, flinging cars and officers into the air like toys, one car tumbling up over the lens, and its swelling flesh rolls over the rest and swallows them, strobes still flashing inside it. Camera: skids sideways along the asphalt between the tires, tilted hard, jolting with each impact. Contrast: small muzzle flashes against the huge slow mass. Light: the strobes as key; lit pocket, the strobes flashing inside the flesh.

MATCH CUT on upward motion: the car flung upward carries the eye up to the top of the TV tower in the next shot.

Shot 4 · 0:09–0:12 · SHEAR · wide · from the very top of the TV tower <<<image_2>>>, looking straight down the shaft · the shaft running from the lower left corner down into the fog, a red beacon huge in the right foreground.
Message: the tallest thing in the city falls. From the top of the tower beside a red beacon, the shaft drops away into the fog. Tentacles coil up the shaft toward the lens and squeeze: the concrete cracks, the shaft buckles, and far below a giant claw closes its pincers around it and shears through it in one snap, sparks pouring from the cut. The top tips over with the camera on it, the beacon swinging through the frame, catches fire and falls; the city spins up toward the lens. Camera: rides the top of the tower through the fall, tumbling. Contrast: straight shaft against curved coils. Light: the red beacon as key; lit pocket, the sparks at the cut.

HARD CUT on the fall: the next shot opens as the burning top plunges into the frame from above.

Shot 5 · 0:12–0:16 · AGAINST THE STREAM · wide · worm's-eye from the asphalt, tilted · Santa towering on the left third, the falling top in the upper right corner.
Message: everyone runs away; he walks toward it. Seen from the asphalt, Santa walks toward the fog with the battle axe on his shoulder, the only one going that way: the fleeing crowd streams past him in the opposite direction, people leaping over the lens. The burning top of the TV tower plunges out of the sky and slams into the asphalt one step beside him, filling the right half of the frame with fire, and a blast of fire, dust and debris rolls over him. He does not flinch: he stands still in the blast, coat and beard whipping in the hot wind, embers swirling around him like an aura, then walks on toward the fog, stepping right over the lens. Camera: lies on the asphalt; in slow motion it slowly rolls a quarter turn as he stands in the blast, and speed snaps back as his boot steps over it. Contrast: the running crowd against the one man walking the other way. Light: the fire of the wreck as rim light; lit pocket, his calm face.

HARD CUT on his boot.

Shot 6 · 0:16–0:18 · PORTRAIT · close-up · at his face height, moving backward ahead of him · his face on the right third, everything around it a soft blur.
Message: nothing scares him. A close portrait of Santa as he walks toward the fog: only his face is sharp, and everything around him is a soft blur: the fleeing people streaking past the other way, the fire of the wreck glowing behind him. His eyes are calm and fixed on the fog ahead, the fire flickering in them, a slight smirk under the beard, a slow breath of steam. Camera: moves backward ahead of him at his face height, holding the portrait. Contrast: the sharp calm face against the blurred chaos. Light: the fire behind him as rim light; lit pocket, his eyes.

HARD CUT on his first swing.

Shot 7 · 0:18–0:21 · FIRST BLOW · medium · a camera fixed to the axe head, looking back along the haft · his hands and face locked on the lower left third, the city whirling behind him.
Message: he strikes first. A tentacle rears out of the fog and strikes down at him; he swings the axe in one huge arc, the world whirling behind his locked face and hands, and the claw rushes into the frame and is cleaved clean off; in slow motion it spins away trailing slime, then speed snaps back and it crashes into a parked car. Camera: fixed to the axe head through the whole swing, ramping into slow motion on the blow. Contrast: his steady face against the whirling world. Light: fire as rim light; lit pocket, his face and the edge of the blade.

HARD CUT on the crash.

Shot 8 · 0:21–0:24 · THROWN · wide · from inside a parked car, looking up through the windshield at a steep angle · the roof edge and the A-pillar as a black frame across the top and the left.
Message: the monster hits back. Through the windshield of a parked car, a tentacle swings in like a battering ram and slams into him; he flies across the avenue straight at the car and crashes onto its roof: the roof caves in toward the lens, the windshield cracks into a web, he rolls off over the hood, lands in a crouch with the axe still in his hands and charges back. Camera: locked inside the car, shaking with the impact. Contrast: the caving roof against the small figure charging back. Light: streetlights as key; lit pocket, the cracked windshield.

CUT ON ACTION: his charge carries into the next shot.

Shot 9 · 0:24–0:27 · RUN · wide · skimming the back of a tentacle just ahead of him, the horizon tilting · Santa on the right third, the street far below at the left edge.
Message: he takes the fight to them. He leaps onto a tentacle lying across the avenue and runs up along it toward the lens as it rises, chopping through it under his boots, and at the top cleaves through its claw in a spray of slime. Camera: skims backward over the barnacles just ahead of him, the city tilting through the frame. Contrast: the small running figure against the colossal tentacle. Light: fire and the turquoise suckers as key; lit pocket, the axe flashing at each blow.

HARD CUT on the blow.

Shot 10 · 0:27–0:31 · TAKEN · medium · from inside the fog wall, looking out, tilted · Santa on the left third, the burning avenue behind him on the right.
Message: he fights to the very last. Claws clamp his arm and his leg, and coils wrap his chest and drag him toward the fog. He fights for every inch: teeth bared, eyes blazing, breath steaming, he roars, hacks at the coils, kicks, tears his arm free, then drives the axe blade into the asphalt to hold on and is dragged on anyway, the blade carving a long furrow of sparks, until the fog swallows him, the axe the last thing to vanish. At that moment every siren in the city stops. Camera: sits inside the fog wall, looking out as he is dragged toward the lens. Contrast: one straining man against the pull of the coils. Light: the sparks from the blade as key; lit pocket, his roaring face.

CUT INTO SILENCE: the next shot opens in total stillness.

Shot 11 · 0:31–0:34 · WHISTLE · wide · worm's-eye along the asphalt, tilted · the furrow carved by the axe running from the lower left corner into the fog wall on the right third.
Message: he is not done. The avenue lies empty and silent; the furrow his axe carved in the asphalt runs into the still wall of fog, embers drifting over it. For a beat nothing moves. Then from deep inside the fog a sharp, piercing whistle rings out, echoing between the buildings, and the fog shivers. Camera: lies still on the asphalt along the furrow. Contrast: the dead silent street against the piercing whistle. Light: the dying glow of fires as key; lit pocket, the end of the furrow at the fog.

SOUND BRIDGE: the whistle echoes on into the next shot, answered by the far-off jingle of many bells.

Shot 12 · 0:34–0:37 · HERD · extreme wide · flying with the herd from behind and above, horizon tilted · the herd in the left foreground, the fog-drowned city on the right two-thirds.
Message: they answer his call. Out of the black sky beyond the city, Santa's reindeer come flying toward the city at full gallop through the air, dozens of them in a long wedge, hooves churning, frost trailing behind them, harness bells glinting; ahead lies the city drowned in teal fog, tentacles rising out of it. Camera: flies with the herd from behind and above, tilted. Contrast: the dark charging herd against the glowing fog of the city. Light: the city's glow under the fog as key; lit pocket, the frost trails.

HARD CUT on the lead reindeer's snort.

Shot 13 · 0:37–0:39 · FANGS · extreme close-up · from below the jaw of the lead reindeer, flying alongside · its head on the right third, the city far below on the left.
Message: these are not gentle reindeer. The lead reindeer's face fills the frame: eyes narrowed and glowing icy white, lips pulled back in a snarl over rows of sharp fangs, steam blasting from its nostrils, frost in its fur, a scarred antler sweeping out of frame, harness bells shaking. It snarls down at the city. Camera: flies alongside its head, looking up from below its jaw, wind tearing past. Contrast: the little bells against the snarling fangs. Light: the icy eye glow as key; lit pocket, the fangs.

HARD CUT on the snarl.

Shot 14 · 0:39–0:45 · CHARGE · wide to medium · slow motion · inside the herd as it dives into the tentacles · reindeer in the left foreground, a giant claw rising on the right third.
Message: the herd hits the monster. In slow motion the herd dives into the forest of tentacles rising out of the fog. The tentacles lash up at them, claws snapping open: one reindeer twists past a claw by a hair, another smashes antlers-first into a coil, another sinks its fangs into a tentacle, frost and slime spraying, bells swinging slowly. The lead reindeer lowers its antlers and flies straight at a giant open claw rushing toward the lens, and at the moment of impact the frame cuts to black. Camera: flies in the middle of the herd in slow motion, tilted, the claws rushing up at the lens. Contrast: the furious herd against the colossal claws. Light: the city's glow under the fog as key; lit pocket, the clash of antlers and claw.

CUT TO BLACK: the film ends on the impact.

CAMERA AND EDIT LAW. 16:9. A AAA game cinematic trailer with a reckless camera. Nothing is centered: the key subject always sits on a third or near an edge, with a huge foreground mass or empty space opposite it. Every shot takes an unusual camera position, written after "Camera:": on the floor, rushing out of the fog, at asphalt level, riding a falling object, fixed to the axe, inside a car, skimming a tentacle, inside the fog, flying with the herd; horizons are tilted unless a shot says otherwise. Only the portrait in Shot 6 blurs everything around its subject. Speed ramps into slow motion on big impacts and back to full speed, the camera jolting on hits. Every action still reads clearly: one main action per shot. The first twelve seconds cut fast; from Santa's entrance the shots grow longer; after his capture comes one silent beat in the fog; the final charge plays in slow motion and ends on a cut to black. Each transition is exactly the one named between the shots. No cross-dissolves and no fades between shots.

GRADE AND AUDIO. Low-key contrast with deep navy blacks. Diegetic sound only, dialogue-free and score-free. From the first frame the city's air-raid sirens wail over everything until every siren stops at once at 0:30. Under them: glass bursting, the wet roar of overgrowing flesh, the screams of the crowd, gunfire and ricochets, steel shrieking as the tower is sheared. At the near miss, a deafening impact, then in the slow motion all sound sinks to a low roar of fire, and snaps back as he walks on. Then the fight: Santa's heavy steps, the whoosh and chop of the axe, metal crumpling under him, wet thuds, slime splashing, his grunts, his roar and the screech of the blade on asphalt as he is dragged away. Then silence, broken by his sharp, piercing whistle from the fog; then far away the jingle of many bells, growing, and hooves thundering through the air; a close snarl and the hiss of steam; in the slow-motion charge every sound stretches into a deep rumble with slowed bells; on the impact, black and silence.

CONSTRAINTS. Count of shots: fourteen, in the stated time windows; each shot is one continuous shot, and the only cuts are the named ones. Creature visibility: only tentacles, claws and their overgrown mass appear; their source stays hidden in the fog above. The room in Shot 1 is empty: no people and no phone. Santa appears from Shot 5 to Shot 10, looks the same in every shot, the axe always in his hands or on his shoulder; in Shot 5 and Shot 6 he walks toward the fog while the crowd flees the other way; after Shot 10 he is only heard. The reindeer appear only from Shot 12 on: they fly free, without a sleigh, and none of them has a red or glowing nose. Every street is crowded with people. No gore: cut and bitten tentacles spray only grey-violet slime. No timestamps, overlays or text; every sign and screen is blank. It stays deep night to the last frame: no dawn comes. Continuity: whatever is broken or crushed stays that way; the TV tower is sheared at 0:11, and its burning top lies on the avenue beside Santa's path from 0:13; the furrow carved by his axe stays in the asphalt from 0:30.
~~~

What was kept:

- The tower collapse. It pushes the creature's scale much further than the police cars did.
- Santa's entrance from a low angle. Fire and debris move while he stands still, which gives him presence.
- His first axe strike.
- The reindeer arriving over the city.

What 4K and 10-bit show:

- Falling debris stays as separate pieces instead of smearing into one gray cloud.
- Firelight on the coat and the smoke behind Santa fade smoothly, with no banding.
- In the wide shot each reindeer is tiny but still reads, and in the close-up the fur and teeth hold.

### Pass 4. The breakout

The reindeer should not solve everything at once. They have to get through the tentacles first, and the creature swallows the last one. Then Santa breaks out through the top of the monster, riding that reindeer.

Request to Claude:

Write a prompt for a 15-second continuation.

A herd of fanged reindeer flies between the monster’s tentacles. The creature catches them until only the lead reindeer remains, then swallows it.

Santa bursts out through the top of the monster riding that reindeer. He says “Merry Christmas,” drops a small gift into the creature, and a white-gold magical explosion spreads over the city.

Use the attached references and keep the same painted look, lighting and sound treatment.

The breakout pass, generated in 4K, 15 seconds. Seconds 6–8 went into the final edit

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/0b69dbdf-bdce-451a-9ce1-52a173f01cde.mp4>)

HappyWan prompt:

~~~text
Countless colossal tentacles tipped with crab claws rise out of living teal fog over a city on a winter night, heaped at its center into a mountain of coiled glistening flesh. The monster traps all nine flying reindeer from <<<image_7>>> inside its body. Santa Claus bursts through the top riding the lead reindeer, with the other eight right behind him. He says “Merry Christmas,” drops a small gift into the monster and destroys it in a white-gold magical blast. Five shots in the style of a AAA game cinematic trailer.

PLATE. Stylized 3D animation in the look of a AAA game cinematic trailer: sculpted, slightly exaggerated forms, hand-painted textures, clean graphic silhouettes, fur and beards sculpted into large soft painted clumps, dramatic lighting with strong rim light, volumetric fog and light shafts, flying sparks and slime spray. A very dark winter night over a crowded city: rooftops, yellow windows and orange sodium streetlights sunk in deep saturated teal-cyan fog. The fog is alive: it drifts and breathes in slow layers and blooms into halos around every light. Out of the city center rises THE HEAP, the monster's body: a colossal mound of coiled tentacles and swollen glistening flesh the size of a mountain, its crown rising above the fog into the black sky, hundreds of tentacles reaching up out of it and down out of the clouds like a forest of living columns. Near-black navy shadows, warm orange streetlights, yellow windows, the turquoise glow of the suckers, the white fur collars and ivory fangs of the reindeer with the brass glint of their bells, and from 0:09 a white-gold magical light. The colors stay clean and saturated inside the darkness.

CHARACTERS. THE REINDEER: a team of nine flying reindeer galloping through the air with no sleigh, all built exactly like the reference: dark monstrous reindeer with shaggy coal-black fur, long ragged fur hanging under the throat and chest, long slender black legs with shaggy fur tufts at the fetlocks over dark cloven hooves, and a fluffy white tail. The head is long and wolf-like, with pointed ears, bare dark slate-blue skin over the muzzle and around the eyes, and pale ice-blue eyes; the muzzle splits into a wide maw full of long curved ivory-white fangs, upper and lower, with a dark red-purple mouth inside. Huge branching dark grey antlers with many sharp tines. A thick white fur collar wraps the neck and shoulders. Each wears a black leather bridle with metal rings, a dark leather pad strapped across the back with a girth strap, and round brass bells hanging from the collar and the harness. Eight are alike. THE LEAD REINDEER is the largest, with the widest antlers. SANTA CLAUS: huge and broad-shouldered, powerful as a warrior, with a full white beard, rosy cheeks and fierce eyes, in a red coat with white fur trim, a wide black belt with a gold buckle, black boots and a red hat with a white pompom. He rides the lead reindeer seated on its dark leather back pad, one fist gripping its harness, and wields a huge battle axe with a long dark haft and a broad crescent steel blade with a frost-white edge. Inside his coat he carries one small gift: a red box tied with a gold ribbon. THE TENTACLES: each as thick as a bus near the tip and thicker than a building higher up, with wet grey-violet skin crusted with rounded barnacles, a pale underside lined with rows of suckers that glow faint turquoise, and armored segmented rings near the end, finishing in a jointed crab claw with serrated pincers. They move slowly and heavily, coiling and constricting like a giant octopus, and strike suddenly, faster than the eye can follow. Where they gather, the flesh swells and buds into a formless glistening mass that swallows everything in it. Torn flesh sprays thick grey-violet slime.

Shot 1 · 0:00–0:04 · GAUNTLET · wide · side-on, level with the herd in the air, horizon tilted, wide lens · the lead reindeer on the right third, the line of reindeer trailing behind it on a diagonal toward the lower left, the tentacles as dark vertical columns cutting the frame from top to bottom.
The nine reindeer gallop left to right in single file, weaving between the tentacles, bells jingling and breath steaming. Starting at the back of the line, the claws catch the reindeer one by one and pull them alive into the same mass of coils below. The eighth reindeer disappears beneath the surface. Only the leader is still in flight. Camera: flies alongside the herd at its speed, weaving between the tentacles, jolting each time a claw strikes. Contrast: the small black herd with its white collars and brass glints against the forest of cold tentacles. Light: the turquoise suckers as key against the glowing fog; lit pocket, the lead reindeer's white fur collar and bared ivory fangs.
HARD CUT on the last snatch.

Shot 2 · 0:04–0:06 · SWALLOWED · wide · high above, looking down on the reindeer, wide lens · the reindeer small on the lower left third, the tentacles closing in from every edge of the frame, their curves converging on it like the fingers of a closing fist.
The monster traps the last reindeer. Alone, the lead reindeer gallops left to right over the heaped flesh of the monster. The tentacles around it coil inward from every side and wrap its body and antlers, and the glistening flesh swells up around them and closes over it like a mouth; the brass bell on its collar glints once through the closing gap and is gone. Camera: hangs high above and sinks slowly toward the closing gap until the flesh closes over the lens. Contrast: the small fanged creature against the closing curves of the mass. Light: the turquoise suckers closing in as key; lit pocket, the reindeer's white fur collar vanishing into the flesh.
SMASH CUT out of the black.

Shot 3 · 0:06–0:09 · BURST · wide · worm's-eye, lying on the flesh of the monster's crown and looking straight up into the black sky, wide lens · the bulging flesh as a huge dark mass across the lower half, the tear opening on the right third, empty black sky above.
0:06–0:07. The crown bulges toward the lens. Turquoise light shines through a widening split. Keep the camera low and still.
0:07–0:08. Santa bursts through the top riding the lead reindeer. His left hand grips the harness as he swings the axe up in his right, splitting the crown open. Grey-violet slime stretches into fine strands and droplets. The other eight reindeer burst through the same opening right behind him, four on either side. Briefly slow the action so we clearly see Santa leading the whole herd against the sky. Keep his silhouette clear between the two groups.
0:08–0:09. Return to full speed. The other reindeer peel away to either side and clear the frame as Santa and his mount shoot straight up past the lens.
MATCH CUT on the upward motion: the rise carries into the overhead shot.

Shot 4 · 0:09–0:12 · GIFT · medium · straight down from high above Santa, wide lens · Santa and the reindeer large on the upper left third, the torn crown of the monster far below on the lower right third, the tentacles reaching up from it in a spiral whose curves lead up to him.
Message: a gift for the monster. Seen from straight above, Santa sits on the lead reindeer hovering in the black sky, the reindeer's legs paddling the air, the axe resting on his right shoulder, the torn crown gaping far below with tentacles groping up toward them. He looks up into the lens with a calm smirk and says, “Merry Christmas.” He pulls the small red gift box with its gold ribbon from his coat with his left hand and throws it straight down. The box falls away toward the open wound in the crown, shrinking, its ribbon beginning to glow white-gold. Camera: locked straight above him. Contrast: the tiny gift against the colossal monster. Light: the turquoise glow rising from the torn crown far below as key, rimming Santa, the antlers and the reindeer's white fur collar; lit pocket, the glowing gift falling.
HARD CUT as the gift drops into the wound.

Shot 5 · 0:12–0:15 · DETONATION · extreme wide · from far outside the city, low on a snowy hilltop, long lens · the city as a dark band along the lower third, horizon tilted, the heap of the monster on the right third, the small dark silhouette of Santa on the reindeer high on the upper left third.
Message: the gift ends it. From far away the heap of the monster towers over the fog-drowned city. A blinding white-gold flash bursts out of its crown and whites out the frame, then fades into a swelling fireball of white-gold light that swallows the heap and every tentacle; a shockwave ring races out across the city, blasting the teal fog flat in a widening circle and throwing snow off the hilltop, and a towering mushroom cloud of glowing white-gold light and swirling sparkles rises high into the black sky, its stem standing where the monster was. Santa and the reindeer hang small and dark against the cloud. Camera: locked on the hilltop, shaken hard as the shockwave hits it, then holds. Contrast: the tiny silhouette against the colossal cloud. Light: the blast as key, flooding the whole city; lit pocket, the dark silhouette of Santa and the reindeer, the one dark shape cut out against the white-gold.

CAMERA AND EDIT LAW. 21:9. Five continuous shots, 15 seconds total. Follow the cuts and timing above. Keep Santa and the lead reindeer clearly separated from the rest of the herd during the breakout. Only Santa and his mount remain in frame for the gift and explosion. No sleigh, duplicate riders, text or subtitles.
AUDIO. Wind, harness bells, snapping claws and muffled impacts. Brief silence as the last reindeer disappears. A wet tearing sound, a rush of air and a swell of bells as the herd bursts free. Keep Santa’s “Merry Christmas” clear above the effects. End on a deep blast and a rolling rumble. No music or other dialogue.
~~~

What 4K and 10-bit show:

- Slime from the tentacles stays as thin strands and separate droplets, where video generation usually smears.
- The reindeer's teeth, the bells on the harness and the strands of Santa's beard remain readable.
- It is a dark shot, and the dark tones stay separate instead of merging into one black shape.

Only the breakout shot was kept. The gift and the explosion get a pass of their own.

### Pass 5. The ending

The last pass is simplified to three shots: Santa comes out of the creature, the camera gets close enough to read his line and the gift, and then it cuts to an extreme wide for the explosion. The change in shot size gives the ending its impact: from one small present to a blast that fills the city.

Request to Claude:

Write a prompt for a 15-second ending in three shots.

Santa bursts out of the monster riding one reindeer, with his axe in his right hand and one small red-and-gold gift in his left.

He says “Merry Christmas” and tosses the gift towards the camera. It falls back into the monster.

Cut to an extreme wide of the city as a white-gold magical explosion consumes the creature. Hold for the expanding shockwave.

Keep the same references, painted look and sound treatment.

The ending pass, generated in 4K, 15 seconds. The gift shot and the wide explosion went into the final edit

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3LKHCJaoPcmFiJclYEJgRYXQwuI/dd442e92-ba5c-4b10-87b8-f69dea9fd8a2.mp4>)

HappyWan prompt:

~~~text
Countless colossal tentacles tipped with crab claws rise out of living teal fog over a city on a winter night, heaped at its center into a mountain of coiled glistening flesh. Santa Claus, riding a flying <<<image_7>>> reindeer, bursts up out of the crown of the monster and tears it open with a small gift already in his hand, says "Merry Christmas.", tosses the gift straight up at the camera, the gift falls back down into the monster, and the whole monster vanishes in a blast shaped like a nuclear explosion of white-gold magical light. Three shots over 15 seconds in the style of a AAA game cinematic trailer.
PLATE. Stylized 3D animation in the look of a AAA game cinematic trailer: sculpted, slightly exaggerated forms, hand-painted textures, clean graphic silhouettes, fur and beards sculpted into large soft painted clumps, dramatic lighting with strong rim light, volumetric fog and light shafts, flying sparks and slime spray. A very dark winter night over a crowded city: rooftops, yellow windows and orange sodium streetlights sunk in deep saturated teal-cyan fog. The fog is alive: it drifts and breathes in slow layers and blooms into halos around every light. Out of the city center rises THE HEAP, the monster's body: a colossal mound of coiled tentacles and swollen glistening flesh the size of a mountain, its crown rising above the fog into the black sky, hundreds of tentacles reaching up out of it and down out of the clouds like a forest of living columns. Near-black navy shadows, warm orange streetlights, yellow windows, the turquoise glow of the suckers, the white fur collar and ivory fangs of the reindeer with the brass glint of its bells, the red and gold of the gift, and from 0:04 a white-gold magical light. The colors stay clean and saturated inside the darkness.
CHARACTERS. THE REINDEER: a single flying reindeer with no sleigh, built exactly like the reference: a large dark monstrous reindeer with shaggy coal-black fur, long ragged fur hanging under the throat and chest, long slender black legs with shaggy fur tufts at the fetlocks over dark cloven hooves, and a fluffy white tail. The head is long and wolf-like, with pointed ears, bare dark slate-blue skin over the muzzle and around the eyes, and pale ice-blue eyes; the muzzle splits into a wide maw full of long curved ivory-white fangs, upper and lower, with a dark red-purple mouth inside. Huge, wide, branching dark grey antlers with many sharp tines. A thick white fur collar wraps the neck and shoulders. It wears a black leather bridle with metal rings, a dark leather pad strapped across the back with a girth strap, and round brass bells hanging from the collar and the harness. SANTA CLAUS: huge and broad-shouldered, powerful as a warrior, with a full white beard, rosy cheeks and fierce eyes, in a red coat with white fur trim, a wide black belt with a gold buckle, black boots and a red hat with a white pompom. He rides the reindeer seated on its dark leather back pad, gripping it with his knees. In his right hand he wields a huge battle axe with a long dark haft and a broad crescent steel blade with a frost-white edge; in his left hand he holds one small gift, a red box tied with a gold ribbon, from his first appearance until he tosses it. THE TENTACLES: each as thick as a bus near the tip and thicker than a building higher up, with wet grey-violet skin crusted with rounded barnacles, a pale underside lined with rows of suckers that glow faint turquoise, and armored segmented rings near the end, finishing in a jointed crab claw with serrated pincers. They move slowly and heavily, coiling and constricting like a giant octopus, and strike suddenly, faster than the eye can follow. Torn flesh sprays thick grey-violet slime.
Shot 1 · 0:00–0:03 · BURST · wide · worm's-eye, lying on the flesh of the monster's crown and looking straight up into the black sky, wide lens · the bulging flesh as a huge dark mass across the lower half, the tear opening on the right third, empty black sky above.
Message: he comes out through the top. First frame: the glistening flesh of the crown already fills the lower half of the frame, bulging up toward the lens and glowing turquoise from inside. It rips open: Santa riding the reindeer bursts up out of the monster, the red gift box clutched in his left hand, the axe swinging up in his right hand and cleaving the flesh apart, torn flaps peeling back like split petals, grey-violet slime fountaining around them. In slow motion they rise past the lens, the slime spray hanging in the air, his beard and coat whipping, the gold ribbon glinting; then speed snaps back and they shoot up into the black sky. Camera: lies still on the flesh, ramping into slow motion as they burst past and back to full speed as they shoot away. Contrast: the tearing chaos of flesh against the clean black sky. Light: the turquoise glow spilling out of the tear as key, the fog glow as rim; lit pocket, Santa's fierce face, the frost-white edge of the blade and the red-and-gold gift in his fist.
MATCH CUT on the upward motion: the rise carries into the overhead shot.
Shot 2 · 0:03–0:06.2 · GIFT · medium · straight down from high above Santa, wide lens · Santa and the reindeer large on the upper left third, the torn crown of the monster far below on the lower right third, the tentacles reaching up from it in a spiral whose curves lead up to him.
Message: a gift for the monster. Seen from straight above, Santa on the reindeer is still rising out of the torn crown with the momentum of the burst and slows to a hover in the black sky, the reindeer's legs paddling the air, the axe resting on his right shoulder, the gift in his left hand, the torn crown gaping far below with tentacles groping up toward them. He looks up into the lens, says with a calm smirk "Merry Christmas." and tosses the gift straight up at the camera. The box flies up toward the lens, growing until it fills the left third of the frame and hides Santa for an instant, its ribbon beginning to glow white-gold; it hangs for a split second at the top of its arc right in front of the lens, then drops back down past Santa's shoulder and falls away toward the open wound in the crown, shrinking to a glowing spark. Camera: locked straight above him; the box flies up into it, hangs, and falls away. Contrast: the tiny gift against the colossal monster. Light: the turquoise glow rising from the torn crown far below as key, rimming Santa, the antlers and the reindeer's white fur collar; lit pocket, the glowing gift, first huge at the top of its arc in front of the lens, then a falling spark whose path draws a diagonal from Santa down to the wound.
HARD CUT at 0:06.2 while the gift is still falling toward the wound.
Shot 3 · 0:06.2–0:15 · DETONATION · extreme wide · from far outside the city, low on a snowy hilltop, long lens · the city as a dark band along the lower third, horizon tilted, the heap of the monster on the right third, the small dark silhouette of Santa on the reindeer high on the upper left third.
Message: the gift ends it. From far away the heap of the monster towers over the fog-drowned city. The glowing gift continues falling toward the crown until it disappears into the opening. At about 0:07.7, a blinding white-gold flash bursts out of its crown and whites out the frame, then fades into a swelling fireball of white-gold light that swallows the heap and every tentacle; a shockwave ring races out across the city, blasting the teal fog flat in a widening circle and throwing snow off the hilltop, and a towering mushroom cloud of glowing white-gold light and swirling sparkles rises high into the black sky, its stem standing where the monster was. Santa and the reindeer hang small and dark against the cloud. Camera: locked on the hilltop, shaken hard as the shockwave hits it, then holds on the rising cloud and drifting sparks through 0:15. Contrast: the tiny silhouette against the colossal cloud. Light: the blast as key, flooding the whole city; lit pocket, the dark silhouette of Santa and the reindeer, the one dark shape cut out against the white-gold.
CAMERA AND EDIT LAW. 21:9. A AAA game cinematic trailer with a reckless camera. Nothing is centered: the key subject always sits on a third, with a huge mass or empty space opposite it. Each shot takes one unusual camera position, written after "Camera:": lying on the monster's crown, straight above Santa, far away on a hilltop; horizons are tilted wherever a horizon shows. One speed ramp into slow motion and back, at the burst in Shot 1; the camera jolts on hits. One main action per shot. The reindeer flies straight up in Shot 1 and hovers in Shot 2. Each transition is exactly the one named between the shots, and every cut is hard.
GRADE AND AUDIO. Low-key contrast with deep navy blacks, saturated teal fog, warm orange and yellow city lights, the brass glint of the bells, the red and gold of the gift, and from 0:04 white-gold magic that floods the whole frame at the blast. Diegetic sound only, no score. The wet tearing rip of the burst, slime splattering, the whoosh of the axe, the jingle of harness bells and the reindeer's snorting breath; Santa's deep calm voice saying "Merry Christmas." over the wind and the faint jingle of the bells; the soft whoosh of the gift tossed up past the lens, a beat of hush at the top of its arc, then the rising whistle of its fall; then a deep resonant boom, the long rolling roar of the shockwave, glass shattering across the city, and a high shimmering chime of sparkles as the cloud rises.
CONSTRAINTS. Count of shots: three, in the stated time windows; each shot is one continuous shot, and the only cuts are the named ones. Count of reindeer: one, from the moment it bursts out to the last frame. Santa always rides the reindeer and looks the same in every shot, the axe always in his right hand or on his shoulder. Count of gifts: one; it is in Santa's left hand from his first appearance until the toss in Shot 2. Count of spoken lines: one, "Merry Christmas.", spoken by Santa in Shot 2 before the toss. Torn flesh sprays only grey-violet slime. Of the monster, only the tentacles, claws, their overgrown mass and the heap appear; its source stays hidden in the clouds. The blast is white-gold magical light shaped like a nuclear explosion. Every sign and screen is blank, and the frame carries no text. It stays deep night to the last frame. Continuity: the reindeer keeps the reference look in every shot: coal-black fur, white fur collar, white tail, fanged maw, pale ice-blue eyes, branching dark grey antlers, black bridle, dark leather back pad and brass bells; the tear in the crown stays open from 0:01; the gift first flies up toward the lens, then falls back down into that same tear; by 0:09.5 the monster is gone, and only the mushroom cloud stands where it was.
~~~

What 4K and 10-bit show:

- The ribbon on the gift and the scratches on the axe are readable.
- The creature behind Santa is full of small details (rows of teeth, suckers, wet highlights), and none of them melt together.
- In the extreme wide, the antlers are still visible, every spark has its own trail and the city windows stay sharp.
- The glow fades from the white core through gold into the teal sky, with no rings around it.

## Step 4. Assemble the scene

The final edit combines the sections of the main take with the street opening, the two fight inserts from the camera pass and Santa being pulled into the fog. It finishes with the breakout and the ending. Each cut is checked for two things: the movement carries across the cut, and every hit has a moment to land.

## Summary

- 4K is worth using when a shot is built on scale: a small subject against a huge world, deep layers from foreground to background and a camera moving through them.
- 4K keeps small things separate: fur, debris, droplets, sparks and distant silhouettes.
- 10-bit color keeps gradients smooth: fog, smoke, firelight and explosion glow fade without banding, and dark shots keep their detail.
- Build the scene in passes, and give each asset one thing to check in the output.

CREATE YOUR OWN SCENE
Try HappyWan 4K

<https://higgsfield.ai/generate?videoModel=happy_wan>
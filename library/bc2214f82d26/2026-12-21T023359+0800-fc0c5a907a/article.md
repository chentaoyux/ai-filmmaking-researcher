# How to Save AI Credits on Animation

https://higgsfield.ai/@higgsfield.studio/blogs/how-to-save-ai-credits-on-animation

The real cost of AI animation is in the testing. Every weak take is paid for, and one scene can burn thousands of credits before a single shot is approved.

This guide shows where the credits go and how to reduce the cost, using a one-minute animated car chase made by the Higgsfield Animation team as the example. In the scene, a driver and a gunner escape from a monster through a city street. It cost 2,832 credits instead of 7,424. Every request and prompt is included.

The finished scene, generated in Seedance 2.5

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

## Here’s what we’ll cover:

- How to create character sheets
- Why block the action in Blender, and how it saves credits
- How Seedance 2.5 Draft Mode cuts the cost of testing takes
- How HappyWan handles the same scene

## How the workflow is set up

The scene needs five assets: two characters (a gunner and a driver), a monster, a city street and a car. All of them are generated as images in Soul 2.0. Claude writes each Soul 2.0 prompt from a short request, and each revision is sent as an update to the previous prompt, so only the named details change.

Each step below has the request to Claude, the Soul 2.0 prompt it produced and the resulting images. Prompt cards open on Higgsfield with the model and settings already selected.

## Character sheet 1: the gunner

The gunner is the character who shoots at the monster during the chase. The first request sets her palette and silhouette: an orange jacket over a white bodysuit, yellow goggles and blue mechanical arms. She holds two pistols pointed down, which makes her role clear from the silhouette alone.

Request to Claude:

Write a SOUL 2.0 prompt for a young adult cyborg gunner who looks calm and unfazed.

Give her curly black hair, yellow goggles, a fitted orange leather jacket, a white bodysuit, black fishnets, orange leg warmers and white sneakers. Add blue mechanical forearms and hands. Mix bold 2000s pop styling with futuristic details.

She stands relaxed, holding two pistols pointed down. Full-body front view on white, with painted shading and sharper highlights on the leather and metal.

Soul 2.0 prompt:

~~~text
Full-body character design of a young woman, slim athletic build, long legs, standing upright facing the camera in a calm, confident neutral stance, arms relaxed at her sides, one pistol held loosely pointing down in each hand. Isolated on a plain pure white background, no environment, no props besides her equipment.

CHARACTER:
- Fair light skin with a warm neutral undertone, neutral composed expression, small closed lips.
- Voluminous curly jet-black hair, tight springy curls forming a rounded chin-length bob with curly bangs falling over the forehead.
- Cybernetic headpiece: a smooth matte steel-grey plate covering the forehead and upper head under the curls, joined to round goggles with thick grey metal rims and glowing saturated yellow lenses that fully cover the eyes. Small grey metal implant plates on the cheekbones near the ears.
- Rectangular grey metal bar pendant earrings hanging from each ear.

OUTFIT:
- Fitted white long-sleeve bodysuit with a tall stand-up collar and a front zipper, shorts-length legs ending at the upper thigh, form-fitting through the torso. Bold black graphic stripe panels: vertical black bands running down the chest and sides, and black trim panels along the hips and leg openings.
- Glossy bright orange cropped jacket worn open over the bodysuit, oversized boxy shoulders, short body ending above the waist, wide sleeves ending at mid-forearm with black strap cuffs; small black strap tabs on the shoulders.
- Black fishnet tights covering both legs from the bodysuit hem down into the leg warmers.
- Glossy bright orange loose leg warmers from just below the knee down to the ankle, gathered at the top and bottom with black drawstring cords and small toggles, soft folds along the shin.
- Chunky white high-top sneakers with a black curved side stripe, black ankle strap, and thick light-grey soles with a cracked stone-like texture.
- Both forearms and hands are cybernetic prosthetics emerging from the orange sleeve cuffs: blue-steel mechanical gauntlets made of stacked ribbed rings, coiled cables and layered plating, small green glowing indicator details inside the mechanism, articulated metal fingers.
- Two large semi-automatic pistols, matte slate-grey with blue-grey highlights, long slides with ridged rear grip serrations, thin orange accent lines along the frame.

COLOR PALETTE: glossy bright orange jacket and leg warmers, clean white bodysuit and sneakers, black graphic stripes, fishnet and straps, steel-grey and blue-steel metal, glowing yellow goggle lenses, fair skin, black curly hair, small green glow accents. Clean, saturated colors, no muddy or desaturated tones.

COMPOSITION: Message — a cold, self-assured cyborg gunslinger with a sporty streetwear edge, readable at a glance. Camera at chest height, straight-on, normal 47° lens, full body in frame with even margins, figure vertically centered as a reference sheet, head near the top third line. Masses: big orange masses of the jacket on top and leg warmers below framing the white bodysuit in the middle, medium mass of the curly hair silhouette, small bright accents of the yellow goggles leading the eye to the face. Leading lines: the vertical black stripes of the bodysuit and the two pistols form straight parallels pointing up to the head. Contrast pair: angular hard metal and weapons against soft round curls and loose glossy fabric folds. Lit pocket: the glowing yellow goggles are the brightest point and the main focus.

LIGHTING: soft even neutral studio light from the front-top, gentle form shadows, no harsh cast shadows on the background, clear readable silhouette and material separation between glossy orange fabric, matte white bodysuit, fishnet, sneakers and metal.
~~~

First result: the orange-and-white design

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_142006_21eca8f4-29d4-4d05-8da8-16b43e35272d.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_142006_f6b6f039-723d-4102-a40a-c4a20a58a9ac.png>)

The first result is reviewed for what already works and what will cause problems in video:

- Works: the silhouette with pointed shoulders, the yellow goggles, the orange jacket on white.
- To fix: the mechanical arms are hidden by the sleeves.
- To fix: the background. A character sheet needs a plain white background, because background detail confuses the video model.

The second request makes the mechanical parts visible and asks for a full character sheet with a front view, a back view and a portrait. The extra views give the video model a reference for shots from behind and for close-ups.

Request to Claude:

Update the SOUL 2.0 prompt for the orange-and-white gunner. Keep her outfit, curly hair and slim proportions.

Give her dark brown skin and detailed blue mechanical arms, clearly visible below the sleeves.

Add a matte gray forehead plate beneath the curls, connected to glowing yellow goggles and a thin metal band around the back of her head. Include small cheek implants and rectangular metal bar earrings.

16:9 character sheet: front view, back view and portrait.

Soul 2.0 prompt:

~~~text
Character reference sheet of one young woman, three views arranged side by side in a single horizontal row on a plain pure white background: full-body FRONT view on the left, full-body BACK view in the center, and a head-and-shoulders PORTRAIT close-up on the right. Same character, same outfit, same colors and proportions in every view. Even spacing between views, no environment, no text, no labels, no props besides her equipment.

VIEWS:
- FRONT (left): standing upright facing the camera, calm confident neutral stance, arms relaxed at her sides, one pistol held loosely pointing down in each hand, feet slightly apart.
- BACK (center): same neutral stance turned exactly 180°, seen fully from behind, arms relaxed at her sides holding the pistols pointing down; showing the back of the curly hair, the rear strap of the headpiece, the back of the orange jacket, the back of the white bodysuit with its black stripe panels, the fishnet tights on the backs of the legs, the leg warmers and the sneaker heels.
- PORTRAIT (right): head and shoulders, front view, face centered, showing the goggles, headpiece, cheek implants, earrings, curls, the bodysuit collar and the jacket shoulders in clear detail; scaled up so the head fills most of the panel height.

CHARACTER:
- Slim athletic build, long legs.
- Dark brown skin, neutral composed expression, small closed lips.
- Voluminous curly jet-black hair, tight springy curls forming a rounded chin-length bob with curly bangs falling over the forehead; from behind the curls form a full rounded mass covering the nape.
- Cybernetic headpiece: a smooth matte steel-grey plate covering the forehead and upper head under the curls, joined to round goggles with thick grey metal rims and glowing saturated yellow lenses that fully cover the eyes; a thin grey metal band wraps around the back of the head. Small grey metal implant plates on the cheekbones near the ears.
- Rectangular grey metal bar pendant earrings hanging from each ear.

OUTFIT:
- Fitted white long-sleeve bodysuit with a tall stand-up collar and a front zipper, shorts-length legs ending at the upper thigh, form-fitting through the torso. Bold black graphic stripe panels: vertical black bands running down the chest, sides and back, and black trim panels along the hips and leg openings.
- Glossy bright orange cropped jacket worn open over the bodysuit, oversized boxy shoulders, short body ending above the waist with a plain smooth back, wide sleeves ending at mid-forearm with black strap cuffs; small black strap tabs on the shoulders.
- Black fishnet tights covering both legs from the bodysuit hem down into the leg warmers.
- Glossy bright orange loose leg warmers from just below the knee down to the ankle, gathered at the top and bottom with black drawstring cords and small toggles, soft folds along the shin.
- Chunky white high-top sneakers with a black curved side stripe, black ankle strap, and thick light-grey soles with a cracked stone-like texture.
- Both forearms and hands are cybernetic prosthetics emerging from the orange sleeve cuffs: blue-steel mechanical gauntlets made of stacked ribbed rings, coiled cables and layered plating, small green glowing indicator details inside the mechanism, articulated metal fingers.
- Two large semi-automatic pistols, matte slate-grey with blue-grey highlights, long slides with ridged rear grip serrations, thin orange accent lines along the frame.

COLOR PALETTE: glossy bright orange jacket and leg warmers, clean white bodysuit and sneakers, black graphic stripes, fishnet and straps, steel-grey and blue-steel metal, glowing yellow goggle lenses, dark brown skin, black curly hair, small green glow accents. Clean, saturated colors, no muddy or desaturated tones.

COMPOSITION: Message — one clear, consistent identity of a cold, self-assured cyborg gunslinger with a sporty streetwear edge, readable from every side. Wide horizontal 16:9 frame. Camera at chest height, straight-on, normal 47° lens with no perspective distortion, orthographic-like flat views. The front and back figures stand on the same baseline with heads aligned on the top third line; the portrait panel sits on the right third with the eyes on that same top third line, linking the three views in one horizontal reading line. Masses: two tall full-body figures as the big masses, the portrait as the medium mass, the glowing yellow goggles as small bright accents repeated across the row. Rhythm: repeating vertical figures with even gaps create a steady left-to-right beat. Contrast pair: angular hard metal and weapons against soft round curls and loose glossy fabric folds. Lit pocket: the glowing yellow goggles in the portrait are the brightest point and the main focus.

LIGHTING: soft even neutral studio light from the front-top, identical on all three views, gentle form shadows, no harsh cast shadows on the background, clear readable silhouettes and material separation between glossy orange fabric, matte white bodysuit, fishnet, sneakers and metal.
~~~

Second result: a character sheet with front, back and portrait views

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_142222_394ae1c8-96e4-4d48-8ee1-d560d69fab8d.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_142222_b5bd76da-3636-49ff-9e42-4451b94e88cb.png>)

- Works: the mechanical arms and face implants are clearly visible, and the sheet is clean.
- To fix: the art style differs between the two sheets.
- To fix: the leg warmers differ between the front and back views.

The third request changes only the body proportions and tells Claude to keep every other description unchanged. Changing one thing per revision protects the parts of the design that already work.

Request to Claude:

Update the SOUL 2.0 prompt for the combined design. Keep the descriptions of her face, hair, goggles, costume and mechanical arms unchanged. Only the proportions change.

Make her head smaller and her shoulders narrower, with a short torso and a thin waist set high on the body. Make the hips much wider and taper the legs down to tiny feet. Scale up the mechanical hands so they hang to the middle of her thighs.

Match the new proportions in the front and back views, and keep the painted finish.

Soul 2.0 prompt:

~~~text
Character reference sheet of one young woman, three views arranged side by side in a single horizontal row on a plain pure white background: full-body FRONT view on the left, full-body BACK view in the center, and a head-and-shoulders PORTRAIT close-up on the right. Same character, same outfit, same colors and proportions in every view. Even spacing between views, no environment, no text, no labels, no props besides her equipment.

BODY PROPORTIONS (strict, identical in every view):
- Stylized pear-shaped hourglass figure with exaggerated proportions.
- Small head relative to the body, short neck.
- Narrow sloping shoulders and a short compact torso with a small chest.
- Very narrow waist set high on the body.
- Very wide rounded hips and thick full thighs — the hips are clearly the widest point of the silhouette, much wider than the shoulders.
- Long legs that taper strongly from the thick thighs to slim knees, thin shins and narrow ankles, ending in small narrow pointed feet.
- Slender upper arms contrasted with oversized chunky cybernetic forearms and large mechanical hands that hang down to mid-thigh level.
- Overall silhouette: small top, heavy wide middle at the hips, long thin tapering bottom.

VIEWS:
- FRONT (left): standing upright facing the camera, calm confident neutral stance, arms relaxed at her sides, one pistol held loosely pointing down in each hand, feet slightly apart.
- BACK (center): same neutral stance turned exactly 180°, seen fully from behind, arms relaxed at her sides holding the pistols pointing down; showing the back of the curly hair, the rear strap of the headpiece, the back of the orange jacket, the back of the white bodysuit with its black stripe panels, the fishnet tights on the backs of the legs, the leg warmers and the sneaker heels.
- PORTRAIT (right): head and shoulders, front view, face centered, showing the goggles, headpiece, cheek implants, earrings, curls, the bodysuit collar and the jacket shoulders in clear detail; scaled up so the head fills most of the panel height.

CHARACTER:
- Dark brown skin, neutral composed expression, small closed lips.
- Voluminous curly jet-black hair, tight springy curls forming a rounded chin-length bob with curly bangs falling over the forehead; from behind the curls form a full rounded mass covering the nape.
- Cybernetic headpiece: a smooth matte steel-grey plate covering the forehead and upper head under the curls, joined to round goggles with thick grey metal rims and large glowing saturated yellow lenses that fully cover the eyes; a thin grey metal band wraps around the back of the head. Small grey metal implant plates on the cheekbones near the ears.
- Rectangular grey metal bar pendant earrings hanging from each ear.

OUTFIT:
- Fitted white long-sleeve bodysuit with a tall stand-up collar and a front zipper, shorts-length legs ending at the upper thigh, hugging the narrow waist and wide hips. Bold black graphic stripe panels: vertical black bands running down the chest, sides and back, and black trim panels along the hips and leg openings.
- Glossy bright orange cropped jacket worn open over the bodysuit, oversized boxy shoulders, short body ending above the waist with a plain smooth back, wide sleeves ending at mid-forearm with black strap cuffs; small black strap tabs on the shoulders.
- Black fishnet tights covering both legs from the bodysuit hem down into the leg warmers, stretched over the full thighs.
- Glossy bright orange loose leg warmers from just below the knee down to the ankle, gathered at the top and bottom with black drawstring cords and small toggles, soft folds along the thin shins.
- Compact white high-top sneakers with a black curved side stripe, black ankle strap, and light-grey soles with a cracked stone-like texture, kept small to match the narrow feet.
- Both forearms and hands are oversized cybernetic prosthetics emerging from the orange sleeve cuffs: blue-steel mechanical gauntlets made of stacked ribbed rings, coiled cables, round elbow joints and layered plating, small green glowing indicator details inside the mechanism, large articulated metal fingers.
- Two large semi-automatic pistols, matte slate-grey with blue-grey highlights, long slides with ridged rear grip serrations, thin orange accent lines along the frame; each pistol is about as long as her forearm.

COLOR PALETTE: glossy bright orange jacket and leg warmers, clean white bodysuit and sneakers, black graphic stripes, fishnet and straps, steel-grey and blue-steel metal, glowing yellow goggle lenses, dark brown skin, black curly hair, small green glow accents. Clean, saturated colors, no muddy or desaturated tones.

COMPOSITION: Message — one clear, consistent identity of a cold, self-assured cyborg gunslinger with a bold stylized silhouette, readable from every side. Wide horizontal 16:9 frame. Camera at chest height, straight-on, normal 47° lens with no perspective distortion, orthographic-like flat views. The front and back figures stand on the same baseline with heads aligned near the top edge of the upper third; the portrait panel sits on the right third with the eyes on the top third line, linking the three views in one horizontal reading line. Masses: big mass of the wide hips and thighs as the anchor of each full-body figure, medium masses of the chunky gauntlets and pistols at the sides, small masses of the head and feet; the portrait as the medium panel; the glowing yellow goggles as small bright accents repeated across the row. Rhythm: repeating vertical figures with even gaps create a steady left-to-right beat. Contrast pair: big vs small — heavy hips and mechanical hands against the small head, narrow waist and tiny feet. Lit pocket: the glowing yellow goggles in the portrait are the brightest point and the main focus.

LIGHTING: soft even neutral studio light from the front-top, identical on all three views, gentle form shadows, no harsh cast shadows on the background, clear readable silhouettes and material separation between glossy orange fabric, matte white bodysuit, fishnet, sneakers and metal.
~~~

Third result: proportion variant A

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_142433_7e609e5d-4d7f-451c-a096-c3e0bb366491.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_142433_f8a64fcd-06fd-40fc-93d2-0a9c3ade8b6e.png>)

The smaller head and narrower waist make the mechanical arms look larger and give the character a more distinctive silhouette. Variant B is selected as the final sheet.

## When finishing by hand costs less than regenerating

The selected sheet still has three errors: the leg band is on different legs in the front and back views, the back of the bodysuit is missing, and there are too many metal details on the face. Image models often mix up left and right when one sheet contains several views.

Details like these tend to come back from one generation to the next, so prompting them away can take several more paid attempts with no guarantee. In such cases a hand paintover is sometimes the faster and cheaper fix. On this project, generation usually stopped once a design was about 85–90% of the way there, and the rest was painted over by hand.

In this case the paintover keeps the band on the right leg in both views, fills in the back of the bodysuit and removes the extra metal from the face.

The gunner sheet after the hand paintover

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/640de33d-35ce-4c78-834f-7b0976f084f7.png>)

## Character sheet 2: the driver

The driver is the second character in the car. The first request describes a sporty 1980s look: a cropped blue jacket, mismatched red and yellow legwear, a beaded belt and a small music player.

Request to Claude:

Write a SOUL 2.0 prompt for a new character.

She’s a young adult driver in an animated chase: slim and athletic, with a short brown bob with bangs, a cropped blue sports jacket with a white collar, white shorts with a little overskirt and silver sneakers. Give her mismatched red and yellow legwear, a red beaded belt, a small music player at her hip and red wired earphones.

Use a hand-painted look with broad color planes, visible brushstrokes in the hair and clothes and softer shading on the face.

Show a full-body front view, a back view and a larger portrait on a white background.

First result: too many colors and small details

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_160455_af67ee33-f1bf-409d-818e-b590511c4483.png>)

The overall look works, but the design has too many colors and small details competing for attention. The second request limits the palette to red and white and removes some of the details.

Request to Claude:

Update the SOUL 2.0 prompt for the driver.

Give her a short bob, a red sports jacket with white stripes, a white polka-dot skirt, white knee-high socks and big red headphones. Add a small music player, a simple belt and fewer small details.

Keep the palette mostly red and white. Use a painted style, with front and back views and a larger portrait on white.

Soul 2.0 prompt:

~~~text
[STYLE]. Character reference sheet of one adult woman, three views in a single horizontal row on a plain pure white background: full-body FRONT view on the left, full-body BACK view in the center, head-and-shoulders PORTRAIT on the right. Same character, outfit, colors and proportions in every view. Even spacing, no environment, no text, no logos, no labels.

BODY: adult woman around 25–30, slim strong build, natural proportions, straight confident posture, squared shoulders, long thin legs.

VIEWS:
- FRONT (left): standing upright facing the camera in a bold, confident stance: feet planted wide, weight on one leg, hips slightly shifted, shoulders back, chin slightly raised; right hand firmly on the hip gripping the coiled cable, left arm hanging loose at the side; cold direct stare into the camera.
- BACK (center): same stance turned exactly 180°: back of the hair and headphone band, back of the red jacket with white sleeve stripes, coiled cable around the hips, back of the skirt, sheer shorts, leg warmers, sneaker heels.
- PORTRAIT (right): head and shoulders, front view with the head turned slightly to one side and the chin raised, eyes locked straight on the viewer; strict, cool, daring expression with a faint smirk at one corner of the mouth; showing hair, face, headphones, dangling earphones and the jacket collar.

CHARACTER:
- Fair skin; mature, sharp face: defined cheekbones, strong jawline, straight dark brows set low over the eyes, narrowed dark eyes with a heavy, steady gaze, firm closed lips with a slight smirk.
- Short dark brown hair, chin-length choppy cut with straight blunt bangs.
- Red over-ear headphones on the head; thin white wired earphones hanging loose from both sides of the headphones down to the shoulders.

OUTFIT:
- Red cropped zip-up track jacket ending at the waist: white stand-up collar, white center zipper, white stripes along the shoulders and outer sleeves, long sleeves with fitted cuffs.
- White ruffled mini skirt with a fitted waistband and a flared ruffle hem, speckled with small brown and grey paint splatters.
- Sheer white mesh shorts reaching to mid-thigh under the skirt.
- Asymmetric legwear: right leg — cream knee-high lace-up leg cover with rows of small silver studs from knee to ankle; left leg — cream knee sock with silver studs at the top and a chunky red ribbed knit leg warmer from below the knee to the ankle, slouched in thick folds.
- Metallic silver low-top sneakers.
- Accessory: a thick red coiled spiral cable wrapped around the hips like a belt, connected to a small black and chrome retro speaker device with two round speaker cones, hanging at the right hip.

COLOR PALETTE: bright red jacket, headphones, cable and leg warmer; white collar, stripes, skirt and mesh shorts; cream leg covers; silver studs and sneakers; black and chrome speaker; dark brown hair; fair skin. Clean, saturated colors, no muddy or desaturated tones.

COMPOSITION: Message — a strict, bold, defiant woman who owns the space, readable from every side. Wide horizontal 16:9 frame. Camera slightly below chest height, straight-on, normal 47° lens, near-orthographic views with a subtle upward angle that adds dominance. Front and back figures share one baseline with heads on the top third line; portrait on the right third with eyes on the same line. Masses: red jacket as the big color mass, white skirt as the medium mass, red headphones and leg warmer as small accents. Leading lines: the wide-planted legs form a strong triangle pointing up to the raised chin. Contrast pair: hard chrome speaker, studs and silver sneakers against soft knit and ruffles. Focus: the cold, direct stare in the portrait.

LIGHTING: even neutral studio light from the front-top, identical on all three views, slightly crisper shading on the face to sharpen the cheekbones and jaw, no cast shadows on the background, clear color separation between all garments.
~~~

Second result: the red-and-white palette

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_160623_a062b1fb-c0ff-4952-8a58-89c0922df913.png>)

The third request removes the remaining blue accents and the makeup, which made the face look older, and makes the music player bigger. A small prop is hard to see in a moving shot, while a larger cassette player with a handle stays visible.

Request to Claude:

Update the SOUL 2.0 prompt for the red-and-white concept.

Give her a softer face, no makeup and a slight sideways glance in the portrait. Give her a white collar zipped up to her neck, no blue accents, and a bigger cassette player with a top handle and a long red cord.

Use the same painted style and front, back and portrait layout.

The final driver sheet

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/403e2f4c-d596-4cc7-be1e-8be72e73dd1d.png>)

## The monster: silhouette first, color second

The monster has to look heavy enough to push a car aside, so the request asks for a low, crouched body, huge arms and a small head. The first version is kept gray, so the options can be compared by shape alone.

Request to Claude:

Write a SOUL 2.0 prompt for a monster in our chase.

Give it a heavy, crouched body, huge arms, short legs and a small head pressed down between the shoulders, with its weight low to the ground. Keep it mostly gray for now, so we can focus on the shape.

Use broad painted shadows for the big forms, with fine, slightly scratchy lines in the skin folds. Full body on a white background.

Soul 2.0 prompt:

~~~text
[STYLE]. Full-body creature design of a huge hulking monster, front three-quarter view, standing on all fours in a heavy grounded stance, isolated on a plain pure white background, no environment, no props.

ANATOMY:
- Enormous, top-heavy body: massive hunched shoulders and a thick muscular hump rising behind the head, broad barrel chest, large round heavy belly hanging low.
- Tiny head compared to the body, pushed up and forward on top of the hump: a short reptilian-toad skull with a bumpy, pitted rounded crown, a wide lipless mouth with rows of small sharp jagged teeth, two pairs of small glowing yellow-green eyes — one pair above the mouth, one smaller pair at the corners of the jaw.
- Two gigantic front arms used as legs: thick bulging upper arms with heavy layered muscles, long forearms widening into huge cylindrical elephant-like stump hands with no visible fingers, resting flat on the ground far apart.
- Thick heavy skin folds and deep horizontal wrinkles ringing the lower forearms and wrists, like elephant legs.
- A pair of small withered vestigial arms growing from the middle of the chest, bent at the elbows, hanging down in front of the belly with small clenched hands.
- Short thick hind legs hidden under the belly, ending in hoof-like rounded feet.
- A row of small blunt spikes running along the outer back of the shoulders and down the back.
- Skin: thick leathery hide, smooth over the muscles, deeply wrinkled at joints and wrists, rough pebbled scales on the head, neck hump and back.

COLOR PALETTE: pale ash-grey skin all over, slightly darker grey in the wrinkles and folds, glowing yellow-green eyes as the only bright accent. Clean colors, no muddy tones.

COMPOSITION: Message — an immovable, crushing brute with a tiny, alert head. Wide horizontal 16:9 frame. Camera low, just below the creature's chest, slightly looking up, normal lens, whole body in frame with even white margins. The huge arms form a wide triangle from the head down to the two stump hands at the lower thirds; the head sits on the top third line near the center. Masses: big mass of the arms and shoulders, medium mass of the belly, small mass of the head. Leading lines: the arms run diagonally from the stump hands up to the head. Contrast pair: big vs small — gigantic arms and belly against the tiny head and withered chest arms. Lit pocket: the glowing eyes are the brightest point and the main focus.

LIGHTING: soft even studio light from the front-top with a gentle rim light from behind, clear form shadows on the muscles and wrinkles, a soft contact shadow under the hands and feet, clean readable silhouette against the white background.
~~~

First result: gray options compared by shape

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_154446_f2e899da-50bc-45dc-a3a6-7d8ec8c09ec3.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_154446_a546e446-1e42-4b66-aa3d-4cc8a1a023f7.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_154451_8d3d4716-9d18-4f98-9201-e3e5bac8d608.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_154451_3236807a-85fd-46e4-bb05-cb08defce5d0.png>)

All the options look heavy, but none is distinctive: they resemble a cross between a gorilla and a toad. More gray variations would not fix that, so the second request changes the design in two ways:

- Asymmetry: one enormous arm with a claw and one thin, bony arm. An asymmetrical silhouette is easier to recognize, even when the monster is on screen for only a few frames.
- Color: an orange claw, blue legs and a pale skull. Distinct color areas make the monster easier to follow in fast motion.

Request to Claude:

Update the SOUL 2.0 prompt for the monster.

Keep the heavy, crouched posture, broad shoulders, short legs, small head and painted texture.

Break the symmetry: one enormous, fleshy orange arm with a big claw, and one thin, bony arm. Make the head a pale, skull-like shape and add glossy blue and teal growths with dark spikes across the back. Give it blue patterns on the legs.

Replace the gray with orange, blue, teal and bone-white, and keep the silhouette easy to read.

Soul 2.0 prompt:

~~~text
[STYLE]. Full-body creature design of a hulking mutated humanoid monster, front three-quarter view, standing upright on two legs in a heavy hunched stance, isolated on a plain pure white background, no environment, no props.

ANATOMY:
- Huge asymmetrical upper body: an enormous hump of clustered round bulbous growths of many sizes, like a pile of fused bubbles, covering the shoulders and back and rising far above the head; tiny bead-like nodules fill the seams between the large spheres.
- Small skull-like head sunk low into the front of the growth mass and tilted to one side: gaunt bony face, deep dark eye sockets, exposed teeth with no lips, thin stretched skin.
- Chest and upper torso made of torn layered flaps of ragged tissue, fanning out like shredded ribs around the head and neck.
- One gigantic arm on the creature's left: grossly elongated, thick and twisted like knotted tree roots, made of fibrous tendons and sinews with open gaps between the strands, hanging in a long arc from the hump down to the ground and ending in a massive gnarled hand with long knotted fingers resting on the floor.
- The other arm small, thin and withered, held close to the chest, ending in a bony hand with long hooked claws.
- Thick muscular human-like legs, slightly bent at the knees, with clearly defined thigh and calf muscles; large bare feet with long splayed toes planted wide apart.
- Skin: smooth and taut over the growths and leg muscles, stringy and fibrous along the giant arm, ragged and layered on the chest.

COLOR PALETTE: uniform warm grey-beige skin all over, slightly darker in the deep folds, gaps and eye sockets. Clean colors, no muddy tones.

COMPOSITION: Message — a crippled, overgrown giant crushed under its own monstrous growth. Wide horizontal 16:9 frame. Camera slightly above the creature's waist, looking a little down, normal lens, whole body in frame with even white margins. The growth hump fills the upper third, the small head sits on the left upper third intersection, the giant arm curves down along the right third to the ground. Masses: big mass of the bubble hump, medium masses of the giant arm and the legs, small mass of the skull head. Leading lines: the giant arm forms a long C-curve from the hump to the hand on the floor, leading the eye back up to the head. Contrast pair: big vs small — the enormous hump and giant arm against the tiny skull head and withered small arm. Lit pocket: the skull face, lit from the front-top against the shadowed underside of the hump, is the main focus.

LIGHTING: soft studio key light from the front-top with a gentle rim light from behind, clear form shadows between the growths and along the arm's sinews, a soft contact shadow under the feet and hand, clean readable silhouette against the white background.
~~~

Second result: asymmetry and color

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_154709_cefde7fc-fa28-49f8-94c0-fafdb4a377d9.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_154709_3d401200-cd22-49ad-ae40-1dbc3b46dfca.png>)

## The city: a background for the chase

The city is inspired by Tokyo: bright signs on white buildings, pink trees on the rooftops and balloons in the sky. The first request asks for a wide view from above, because in a chase the viewer needs to understand how the streets connect.

Request to Claude:

Write a SOUL 2.0 prompt for city concepts for our animated chase, in 16:9.

It’s a Tokyo-inspired street with white buildings covered in big, colorful signs, pink cherry trees on the rooftops, and balloons floating against a deep blue sky. Add crosswalks, small cars and tiny people for scale.

Use a hand-painted animation-background style, with broad color shapes, simple architecture and visible brush texture. Warm sunlight on the buildings, cool blue shadows.

Show a wide, high view looking down into the street, and try different layouts in the same style.

First result: layout options

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_160205_bd2cd4d4-ebd4-4aa7-add1-1090c26269b4.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_160205_cc6c284b-1942-45ff-963a-e270e422ceed.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_160147_d0266e19-74de-4627-8a36-9a49886419e9.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_155738_2a7061b7-3701-4cf5-ba4d-e87621c53853.png>)

The palette works: the white buildings balance the bright signs. The compositions have two problems:

- The wide-angle lens bends and tilts the buildings. In a moving shot, this distortion makes the whole city look unstable.
- There are too many signs of equal weight, so the image has no clear focal point.

The second request frames a single intersection between two corner buildings, reduces the lens distortion and groups the signs into larger color areas.

Request to Claude:

Update the SOUL 2.0 prompt for the city.

Keep the white buildings, the colorful signs, the rooftop trees, the balloons and the painted style.

Instead, frame an intersection with two corner buildings, with a clear view down the street between them.

Reduce the fisheye distortion so the buildings stand straighter, but keep the wide view and the depth. Group the signs into bigger color areas so they don’t all compete for attention.

Soul 2.0 prompt:

~~~text
Concept art of a vibrant futuristic city street, steep high-angle view from high above the middle of the street, looking down along the road as it runs into the distance toward the horizon, with an intensely saturated sky above the city.

SCENE:
- Dense rows of white and pale-grey mid-rise buildings line both sides of the street, their rooftops and upper floors closest to the camera, completely covered in huge billboards and vertical sign panels in saturated red, hot pink, orange, lemon yellow, teal and deep blue, decorated with bold abstract shapes, circles and stripes.
- The street runs straight from directly below the camera into the far distance, the buildings shrinking in rows toward the horizon.
- Above the distant rooftops: a deep, intensely saturated ultramarine-cobalt sky, pure and vivid, getting even deeper and richer toward the top of the frame, a few small bright white clouds.
- Mirror-chrome spheres, small orange and violet glossy balloons and tiny silver flying drones float in the air between the camera and the street.
- Pink cherry blossom trees grow on rooftop terraces and balconies, a tall white street lamp pole stands on the right sidewalk, its top pointing up toward the camera.
- On the street below: light grey asphalt with a wide intersection and bold white crosswalk stripes, crowds of tiny colorful people crossing, small cars and storefront awnings in red, yellow and teal.

COLOR PALETTE: maximally saturated deep ultramarine-cobalt sky, white buildings and rooftops, light grey asphalt with white crosswalks, saturated red, hot pink, orange, lemon yellow and teal signs, chrome spheres with colorful reflections, soft pink blossoms. Very clean, pure, saturated colors, no muddy, dull or desaturated tones.

COMPOSITION: Message — dizzying height over a loud, joyful city stretching to the horizon. Wide horizontal 16:9 frame. Camera high above the street, tilted steeply down, ultra-wide 100° lens, strong perspective distortion. The building walls with their billboards start large at the left and right edges of the frame and converge along the street toward a vanishing point on the horizon slightly right of center, on the top third line; the saturated sky fills the band above it. The crosswalk intersection sits on the lower-left third intersection. Masses: big masses of the leaning billboard walls on both sides, medium mass of the blue sky band, small people, cars and floating spheres scattered below. Leading lines: building edges, sign panels, the lamp pole and the street edges all run toward the vanishing point; the crosswalk stripes lead the eye into the street. Rhythm: repeating rectangular billboards along the walls create a fast beat into the depth; the white crosswalk stripes repeat on the street floor. Contrast pair: big vs small — towering billboard walls against the tiny crowds on the crosswalk. Lit pocket: the sunlit white crosswalk with the crowd is the brightest point and the main focus.

LIGHTING: bright midday sun from high above and slightly behind the camera, crisp short shadows on the street, strong highlights on the chrome spheres, saturated sunlit sign colors, crystal-clear air without haze so the sky stays deep and vivid all the way to the horizon.
~~~

The selected image: an intersection with a clear street for the car

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_160147_1452e60e-4d1f-4067-90fe-0f6372074913.png>)

## The car: a color that stands out

The car has to be easy to find in every shot. The characters, the monster and the city already use orange, red, blue and pink, so the car is lime green, a color that none of the other assets use. The 1970s coupe shape matches the retro styling of the characters.

Request to Claude:

Write a SOUL 2.0 prompt for a car concept for our chase, in 16:9.

It’s a lime-green 1970s two-door coupe with a long hood, a sloping fastback roof, chrome bumpers and window trim, silver wheels and a beige interior.

Use a painted automotive concept style, with solid volume, long painted reflections along the body and crisp highlights on the chrome.

Show the whole car in a front three-quarter view, in a simple white hall with soft daylight.

Soul 2.0 prompt:

~~~text
Vintage 1970s two-door fastback coupe, front three-quarter view from the driver's-left side, standing in an empty minimalist white hall.

CAR:
- Glossy lime-olive green paint, clean reflective surfaces.
- Long low hood with a raised central bulge and sculpted creases; two slim louvered vent strips at the base of the windshield.
- Front: quad round headlights in a dark horizontal grille band, a narrow twin vertical chrome split grille in the center, thin chrome bumper wrapping around the corners, small orange corner indicators, small lamps below the bumper.
- Sloping fastback roofline, chrome window trim, black wipers, slim chrome door handles, thin chrome sill strip.
- Tan-brown leather interior visible through the windshield.
- Silver multi-spoke alloy wheels, black tires.

SETTING: bright white hall with frosted glass wall panels and glass doors, white ceiling with exposed metal cable trays, pipes and spotlights, light grey glossy epoxy floor with soft reflections of the car.

COMPOSITION: wide horizontal 16:9. Camera slightly above the car's roofline, normal 47° lens. The car sits on the left-lower third intersection, nose pointing toward the lower-left corner, with empty floor as negative space on the right. Ceiling trays and the floor-wall line converge toward the car. Contrast pair: saturated green car against the white and grey room. Focus: the front end and grille.

LIGHTING: soft even diffused daylight from overhead and the frosted walls, gentle highlights along the hood and fenders, soft contact shadow under the car. Clean, saturated colors, no muddy or desaturated tones.
~~~

First result: an ordinary coupe in a white hall

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_143011_4dedf1ce-acfe-40ab-8f9d-f247d152db5a.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_143011_118444df-ba3a-4ef6-be87-0058752d9b00.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_143011_72297b56-206a-4d92-bb53-ebc016cd37fc.png>)

The color and the era are right, but the car looks like an ordinary coupe rather than a muscle car, and the blue-tinted windows make it look like a toy. The second request:

- makes the body lower and the front end more aggressive
- replaces the hall with a plain white background, where the shape is easier to judge
- adds a black hood stripe to one option only, to compare the car with and without it

Request to Claude:

Keep the lime green, the chrome, the fastback roof, the beige interior, the same angle and the painted style.

Make it lower and more muscular, with a raised center on the hood, a black grille and four round headlights. Make the windows clear instead of blue, and put the car on a plain white background.

Try a few different grille widths, and add a black hood stripe to just one option, so we can compare. Show me four options.

Soul 2.0 prompt:

~~~text
Vintage 1970s two-door fastback coupe, front three-quarter view from the driver's-left side, isolated on a plain pure white background.

CAR:
- Glossy lime-olive green paint, clean reflective surfaces.
- Long low hood with a raised central bulge and sculpted creases; two slim louvered vent strips at the base of the windshield.
- Front: quad round headlights in a dark horizontal grille band, a narrow twin vertical chrome split grille in the center, thin chrome bumper wrapping around the corners, small orange corner indicators, small lamps below the bumper.
- Sloping fastback roofline, chrome window trim, black wipers, slim chrome door handles, thin chrome sill strip.
- Tan-brown leather interior visible through the windshield.
- Silver multi-spoke alloy wheels, black tires.

BACKGROUND: seamless pure white, no environment, no floor texture, no props; only a soft grey contact shadow under the car.

COMPOSITION: wide horizontal 16:9. Camera slightly above the car's roofline, normal 47° lens. The car is centered with even margins, nose pointing toward the lower-left, the whole body fully in frame. Contrast pair: saturated green car against the pure white background. Focus: the front end and grille.

LIGHTING: soft even diffused studio light from above, gentle highlights along the hood and fenders, clean chrome reflections. Clean, saturated colors, no muddy or desaturated tones.
~~~

Second result: solid green, selected

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_143150_6caeb833-3018-4ed5-a10d-141c36f11cb1.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_143150_e330220c-6662-46f9-9ceb-96292a359a1b.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_143150_6de3b7a6-ca05-44c6-9c28-34080e3815c1.png>)

The hood stripe makes the design busier without improving it, so the solid green version is selected. This completes the set of five assets.

## Plan the scene in a Blender previs before generating video

A previs (previsualization) is a rough 3D version of the scene made from simple shapes. It is used here because a text prompt cannot reliably control spatial details, such as the path of a rocket that the monster throws back or the way the car avoids the explosion.

Claude builds the previs in Blender from a text description. The Blender file stays editable, so camera positions and angles can still be adjusted by hand. In the scene, the gunner uses a rocket launcher instead of the pistols from her character sheet.

Request to Claude:

Build an editable chase previs in Blender, about one minute long, with simple geometry and a rough city street.

Two girls are escaping in a car while a monster chases them. The driver sits on the left, and the passenger has a rocket launcher on the right. The passenger fires a rocket, the monster catches it and throws it back, and the car escapes the explosion. Then the monster leaps at the car and tears off the roof, and the passenger climbs out and fires into its open mouth.

Use simple colored placeholders: a red car with a separate roof, a yellow driver, a blue passenger, a purple monster and gray blocks for the buildings.

Animate the characters on twos, with strong poses, and keep the car moving smoothly. Give the camera a handheld feel, like an operator trying to keep up, and cut between shots of different lengths while keeping the direction of travel clear.

The Blender previs: 60 seconds, simple shapes

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/80a8d3e3-2131-47f0-bc96-6572239bb494.mp4>)

The previs defines three things before any video credits are spent:

- Staging and timing: where each character is and when each action happens.
- Camera: handheld-style movement, shot lengths and a consistent direction of travel.
- Color-coding: the car is red, the driver yellow, the gunner blue and the monster purple, so each shape can be matched to one reference image.

Without a previs, the first video generations are usually spent on finding the staging, camera and timing. With a previs, these are decided in advance at no credit cost. Seedance 2.5 generates up to 30 seconds per run, so the 60-second previs is split into two halves.

## Generate the first half in Seedance 2.5 Draft Mode

Draft Mode in Seedance 2.5 generates takes at 480p for a fraction of the cost of a 1080p generation. Drafts are used to compare staging, pacing and motion. Only the selected drafts are then rendered at 1080p, and the render keeps the same shot. Drafts also generate faster, which shortens each iteration.

Claude writes the Seedance 2.5 prompt from the previs and the five reference images.

Request to Claude:

Write a Seedance 2.5 prompt for the first half of our chase, using the attached Blender previs and five image references.

Use the images for the girls, car, monster and street, keeping their painted style. Follow the previs for the action, camera movement, timing and cuts.

The gunner fires a rocket, the monster catches it and throws it back, and the girls accelerate to escape the explosion.

The sequence is 30 seconds long. Add short English dialogue between the girls and sound effects, with no music or subtitles.

Assets:

- Image 1: the gunner sheet
- Image 2: the car
- Image 3: the city intersection
- Image 4: the monster
- Image 5: the driver sheet
- Video 1: the Blender previs

The settings are 30 seconds, 21:9, 480p, with audio on.

Seedance 2.5 prompt:

~~~text
ACTIVE REFERENCES
<<<image_1>>> is the gunner, the girl with the bazooka: her face, goggles, earrings, hair, body proportions, outfit and blue mechanical arms 100% match this sheet. She wears the orange cropped jacket over the white bodysuit in every shot and carries the bazooka instead of the pistol.
<<<image_2>>> is the car: the lime-green retro two-door muscle coupe with quad round headlights, chrome bumpers, hood scoop, tan interior and chrome wheels. 100% matches the reference.
<<<image_3>>> is the street: colorful billboard-covered white buildings, pink blossom trees on the rooftops, floating balloons, white crosswalks and a deep cobalt sky. It sets the street layout, buildings, colors and light.
<<<image_4>>> is the monster: the skull head, the bubble hump in blue, teal and rusty orange, the gigantic orange arm with the big claw, the thin orange arm and the blue patterned legs. 100% matches the reference.
<<<image_5>>> is the driver, the girl at the wheel: her face, hair, body and outfit 100% match this reference.
The bazooka: a thick sunflower-yellow launch tube with a black flared blast cone at the rear, a black rubber shoulder rest, a yellow pistol grip, a black charge cassette on its side with four rectangular indicator bars and three small red switches.
The rocket: a short stubby rocket with a pointed nose cone at the front and tail fins around a single exhaust nozzle at the back. Its flame and smoke come only out of that rear nozzle and stream backward, away from where it flies. The pointed nose always leads the flight and stays clean.

<<<video_1>>> is a coarse blockout reference. It provides only motion paths, subject blocking, camera position, camera movement, camera shake, focus changes and the cuts. All appearance, materials and scenery come from the references above.

The yellow cylinder with two black eye dots in <<<video_1>>> is the driver from <<<image_5>>>. The two yellow balls on the steering wheel are her hands; the yellow block on the grey plate is her foot on the gas pedal.
The blue cylinder with two black eye dots is the gunner from <<<image_1>>>.
The red box car is the car from <<<image_2>>>.
The dark green tube is the bazooka; its four green bars are the charge indicator, the three small red studs are its switches.
The purple blocks with two yellow eye marks are the monster from <<<image_4>>>. He keeps his full body in every shot; the blockout shows his arms only at the moments they act.
The small white dart with an orange tail is the rocket: the pointed white end is its nose, the orange end is its tail flame. The orange sphere is a fireball; the grey boxes are the buildings of the street from <<<image_3>>>.

Two girls flee a giant monster through a city street in a retro car at very high speed. Keep the blocking, the violent handheld camera with its jolts, snap re-framing and small punch-ins, and the cuts from <<<video_1>>>. The cuts follow a steady 130 BPM pulse. Every shot opens slightly soft and snaps sharp within a few frames. The characters move with snappy pose-to-pose timing: a pose holds, then snaps to the next; the car, the camera and all travel stay smooth.
Each segment is one continuous shot; the only cuts are the 28 hard cuts of <<<video_1>>>, at 1.8, 3.3, 4.6, 6.0, 7.4, 8.8, 9.9, 11.3, 12.3, 12.9, 14.1, 15.3, 16.2, 16.6, 17.2, 17.7, 18.3, 18.9, 20.1, 20.8, 21.5, 22.4, 22.8, 23.3, 23.8, 24.5, 25.6 and 27.0 seconds.

Dialogue language: American English. Both girls speak fast, natural American English in every line.

Shot 1, 0-1.8s. Camera stands on the sidewalk, low, a flat side view of the street. At 0.4s the car flashes through the frame from left to right. At 1.5s the monster thunders through after it, so big he fills the frame; the camera whips right after him.
Shot 2, 1.8-3.3s. Camera in front of the driver, slightly above her: the steering wheel and her two hands in the bottom of the frame, her face above it, the gunner soft on the left, already busy with the bazooka. The driver starts the shot looking back over her shoulder; the focus jumps from the monster in the rear window to her face as she snaps back to the road. She turns to the gunner and snaps in American English: {Come on, faster!} Mid-line her eyes flick to the road and back to the gunner. Her hands keep working the wheel the whole time.
Shot 3, 3.3-4.6s. High in the front corner of the cabin, looking down on the gunner. Bazooka across her lap; she pushes a glowing charge cell into the breech, brows knitted, lips pressed. Focus moves from the bazooka to her face.
Shot 4, 4.6-6.0s. Close on the bazooka's switches. Her fingers flip three of them one after another. Her voice starts over the shot, tense, in American English: {I'm already trying...}
Shot 5, 6.0-7.4s. From the hood through the windshield, close on the gunner. She shoots one glare at the driver and finishes in American English: {...as hard as I can!} The camera punches in.
Shot 6, 7.4-8.8s. Close on the side panel of the bazooka. Four green bars light up one by one; the last one pulses.
Shot 7, 8.8-9.9s. From the hood through the windshield: the gunner on the left, the monster now small in the rear window behind her. She leans back, breathes out, half a grin, and says in American English: {Hell yeah.} Focus jumps past her to the monster in the rear window and back. She turns and starts climbing toward the right window.
Shot 8, 9.9-11.3s. From the sidewalk, zoomed in. The car tears toward camera with the monster looming far behind it; the gunner is squeezing out of the right window.
Shot 9, 11.3-12.3s. Camera travels behind the car on its right. The gunner sits on the window sill, half out of the car, torso twisted back, bazooka on her shoulder pointing straight at the lens, one eye shut, hair whipping. Focus jumps from the muzzle to her face.
Shot 10, 12.3-12.9s. Camera looks along the top of the bazooka barrel, the lit green bars sharp in the foreground, the monster soft at the far end of the street. At 12.5s she fires: flash, the focus snaps to the monster, the rocket streaks away nose-first, its tail flame facing the camera.
Shot 11, 12.9-14.1s. From the sidewalk again. The camera widens and swings back up the street after the rocket: its nose points at the monster, its flame trails behind it toward the car.
Shot 12, 14.1-15.3s. Camera rides on the rocket, looking forward along it: the rocket body and its pointed nose in the lower frame, aimed at the charging monster, flying up the street. The flame is behind the camera, out of frame.
Shot 13, 15.3-16.2s. From the sidewalk, low, looking up. The running monster whips one arm up and at 15.9s snatches the rocket out of the air by its body; the flame keeps burning at its tail end.
Shot 14, 16.2-16.6s. Camera rides on the rocket in his fist, looking forward past its nose. He yanks it up to his face, eyes close to the lens, jaws snapping open. The flame stays at the tail, behind the camera.
Shot 15, 16.6-17.2s. Camera travels beside him on the sidewalk, side-on, his whole body in frame. He leans far back and twists, the arm with the rocket cocked behind him. He has turned the rocket around: its nose points down the street toward the car, the flame burns at its tail behind his fist.
Shot 16, 17.2-17.7s. Camera on the asphalt in front of him, looking up. At 17.3s he hurls the rocket like a javelin over the camera, nose first, his whole body whipping forward after it.
Shot 17, 17.7-18.3s. Side-on from the sidewalk again. The throw carries him too far: his body folds forward, he pitches toward the road and catches himself with both hands on the asphalt, almost falling.
Shot 18, 18.3-18.9s. Camera rides on the rocket, looking forward along it: the pointed nose in the lower frame, aimed at the distant car, racing down the street. The flame is behind the camera, out of frame.
Shot 19, 18.9-20.1s. Outside the car at the front right. The gunner, still hanging out, sees it coming: eyes wide, mouth open, she slaps the door and yells in American English: {No-no-no-no!}
Shot 20, 20.1-20.8s. Camera flies backward down the street just in front of the rocket, facing it. The rocket flies straight at the lens, nose toward the camera: its pointed nose cone is dead centre and the nearest thing to the lens, filling the frame, the body foreshortened behind it. The flame is at the far end, behind the body, seen only as a ring of fire and smoke flaring out around its edges; the monster small and soft far behind it up the street.
Shot 21, 20.8-21.5s. Tight on the gunner outside the window, hair whipping, screaming at the driver in American English: {FLOOR IT!}
Shot 22, 21.5-22.4s. Through the steering wheel on the driver. She whips her head back over her shoulder, eyes huge, and shouts in American English: {YOU MISSED?!}
Shot 23, 22.4-22.8s. Inside, looking out through the rear window. The rocket comes nose-first; the glow of the tail flame behind it grows fast.
Shot 24, 22.8-23.3s. From the high cabin corner. The gunner drops back into her seat and yells into the driver's ear in American English: {GAAAS!}
Shot 25, 23.3-23.8s. Close in the footwell. At 23.5s the driver's foot stamps the gas pedal flat.
Shot 26, 23.8-24.5s. Close on the steering wheel. Both hands clamp the rim harder. At 24.0s the blast lights the cabin and the wheel shudders.
Shot 27, 24.5-25.6s. Low on the road ahead of the car, looking back. A fireball bursts behind the right rear wheel; the car jolts and swerves left.
Shot 28, 25.6-27.0s. Camera at the front left wheel, looking back along the side of the car. The spinning wheel is sharp in the foreground; the focus then jumps to the monster sprinting after them down the bending street.
Shot 29, 27.0-30.0s. Street level on the opposite sidewalk, looking up. The monster skids sideways out of the bend, hits the building shoulder-first at 28.2s, plants a hand on the wall, shoves off hard and at 30.0s launches into a leap. End on the launch.

Keep both girls, the monster, the car and the bazooka identical in every shot. The driver stays at the wheel on the left; the gunner is always on the right side of the car. The car keeps its roof for this whole part. The charge bars are lit only from 7.5s to 12.5s; after the shot they stay dark for the rest of the video. The monster is right behind the car in shots 1 and 2 and far behind it from shot 7 on. The rocket always flies nose-first with its flame at the tail, in both directions: toward the monster and back toward the car. In shot 20 the rocket is seen from the front, its nose pointing into the lens.

<engine roar> <tyre squeal> <bazooka shot> <rocket whoosh> <explosion> <monster roar> Dialogue and sound effects only, every line spoken in American English; the soundtrack stays clean of music and the frame stays clean of subtitles.
~~~

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/50ac7203-4b8b-4a29-9733-2bdee4458f94.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

The prompt is generated eight times, in two batches of four drafts. Common problems in the rejected drafts:

- a character disappears and reappears in the middle of a shot
- the camera movement is too static for a chase
- the car slides sideways during the explosion, which makes the action look weightless

At 1080p prices, the usual approach would be to accept the best of the first results and fix the problems in editing. At draft prices, it costs less to generate another batch with the same references and settings.

Two drafts are selected and rendered at 1080p: one for most of the first half and one for its ending.

Main take: Draft Mode, 480p

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_173014_ed9e8ff6-24bb-4af7-b6ef-2d674bec6908.mp4>)

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_182140_504bb2fa-5190-46e2-8e00-06b1c129c5b5.mp4>)

In the edit, the main take is used up to a weak shot of the steering wheel, and the explosion comes from 00:24–00:30 of the second take. The second take was generated with a slightly revised version of the same prompt.

Ending take: Draft Mode, 480p

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_174428_4555547a-55f1-4720-9e2b-fc4c0a5afceb.mp4>)

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_182136_eeb874a5-4491-404f-90b5-4d7b4b4076c8.mp4>)

## Generate the second half in Draft Mode

In the second half of the scene, the monster runs along the buildings, jumps across the street and tears the roof off the car. The gunner climbs onto the hood and fires into its open mouth.

Request to Claude:

Write a 29-second Seedance 2.5 prompt using the Blender previs and the same five images. Preserve the painted designs and follow the previs for action, camera, timing and cuts.

Keep the roof off after the monster tears it away. The driver stays left and says, "I’ve got a plan. One shot." The gunner climbs from the right seat onto the hood and jumps as the car brakes.

Only the final side shot is slow motion: the airborne gunner fires into the monster’s open mouth. No earlier rocket fire.

English dialogue and sound effects, no music or subtitles.

The references and settings stay the same. The duration is 29 seconds.

Seedance 2.5 prompt:

~~~text
ACTIVE REFERENCES
<<<image_1>>> is the gunner, the girl with the bazooka: her face, goggles, earrings, hair, body proportions, outfit and blue mechanical arms 100% match this sheet. She wears the orange cropped jacket over the white bodysuit in every shot and carries the bazooka instead of the pistol.
<<<image_2>>> is the car: the lime-green retro two-door muscle coupe with quad round headlights, chrome bumpers, hood scoop, tan interior and chrome wheels. The reference shows the car with its roof on: that is its state only until 6.3s. From 6.3s to the end take everything from this reference except the roof.
<<<image_3>>> is the street: colorful billboard-covered white buildings, pink blossom trees on the rooftops, floating balloons, white crosswalks and a deep cobalt sky. It sets the street layout, buildings, colors and light.
<<<image_4>>> is the monster: the skull head, the bubble hump in blue, teal and rusty orange, the gigantic orange arm with the big claw, the thin orange arm and the blue patterned legs. 100% matches the reference.
<<<image_5>>> is the driver, the girl at the wheel: her face, hair, body and outfit 100% match this reference.
The bazooka: a thick sunflower-yellow launch tube with a black flared blast cone at the rear, a black rubber shoulder rest, a yellow pistol grip, a black charge cassette on its side with four rectangular indicator bars and three small red switches.
The rocket: a short stubby rocket with a pointed nose cone at the front and tail fins around a single exhaust nozzle at the back. Its flame and smoke come only out of that rear nozzle and stream backward. It flies nose-first.

<<<video_1>>> is a coarse blockout reference. It provides only motion paths, subject blocking, camera position, camera movement, camera shake, focus changes, the cuts and the slow motion of its last shot. All appearance, materials and scenery come from the references above. From its 21.0-23.2s section take only the camera, the braking car and the gunner's jump off the hood; do not take the monster's arm sweep, the gunner's tuck and roll, or the slowdown of that section.

The yellow cylinder with two black eye dots in <<<video_1>>> is the driver from <<<image_5>>>.
The blue cylinder with two black eye dots is the gunner from <<<image_1>>>.
The red box car is the car from <<<image_2>>>; the red slab that flies off it is its roof, gone for the rest of the video.
The dark green tube is the bazooka; its four green bars are the charge indicator.
The purple blocks with two yellow eye marks are the monster from <<<image_4>>>. He keeps his full body in every shot; the blockout shows his arms only at the moments they act.
The small white dart is the rocket, its pointed end is the nose; the orange sphere is a fireball; the grey boxes are the buildings of the street from <<<image_3>>>.

SEATING (fixed for the whole video)
The car is left-hand drive. The driver from <<<image_5>>> sits in the left front seat behind the steering wheel in every shot and always has a hand on the wheel; only she drives. The gunner from <<<image_1>>> sits in the right front passenger seat until 18.9s, then climbs out over the right side onto the hood. When the camera looks into the cabin from the front, the driver and the wheel appear on screen-right and the gunner on screen-left.

CAR STATE (one change, no way back)
0-6.3s: the car has its roof, as in <<<image_2>>>.
6.3s to the end: the same car is an open-top car. The roof panel, the rear window and the side-window frames are torn away; the windshield in its frame stays; short jagged pillar stubs stand behind the doors. From every angle, near or far, the tan seats and the heads and shoulders of both girls show above the doors against the street and the sky, their hair whipping in the wind. The torn-off roof stays behind on the road and is out of the video for good.

SPEED
Full speed until the cut at 23.2s. Shot 10, from 23.2s to the last frame, is entirely in slow motion: the gunner, the monster, the rocket, hair, smoke and fire all move at the same slow speed, and the picture stays slow to the end.

The monster catches up with the speeding car by running along the building walls and leaping from one side of the street to the other, then tears the roof off the car; the girls turn the car around and charge him, the gunner leaps off the car at him, and in the last shot, in slow motion, she shoots him in the mouth. Keep the blocking, the handheld camera with its jolts and small punch-ins and the cuts from <<<video_1>>>. The cuts follow a steady 130 BPM pulse. Every shot opens slightly soft and snaps sharp within a few frames. Until 23.2s the characters move with snappy pose-to-pose timing: a pose holds, then snaps to the next; the car, the camera and all travel stay smooth. In the slow-motion shot all motion is continuous and floating.
Each segment is one continuous shot; the only cuts are the 9 hard cuts of <<<video_1>>>, at 3.7, 6.1, 6.9, 7.6, 10.4, 15.0, 18.9, 20.5 and 23.2 seconds.

Dialogue language: American English.

Shot 1, 0-3.7s. Camera high above the rooftops, travelling with the car and looking back down the winding street. The car weaves at the bottom of the frame. The monster chases it along the building walls, zigzagging from one side of the street to the other. At 0.9s he lands on the right-hand wall and sprints along the facade, body sideways to the ground, feet and claws pounding the wall. He pushes off, sails across the street, lands on the left-hand wall at 3.2s, runs on along it and pushes off again back toward the right. With every crossing he is closer to the car.
Shot 2, 3.7-6.1s. Camera on the trunk of the car, looking back and up. The monster drops out of the sky at the lens and at 6.0s slams onto the road right behind the bumper, arms spread, jaws open in a roar, too big for the frame.
Shot 3, 6.1-6.9s. Camera travels beside the left side of the car, the driver's side. At 6.3s his arm rakes across the car and tears the roof off in one piece; the roof spins away over his shoulder and out of frame, leaving the cabin open to the sky. Both girls duck down in their seats, eyes screwed shut, mouths open in a scream: the gunner with both arms over her head, the driver with one arm over her head and the other hand locked on the wheel.
Shot 4, 6.9-7.6s. Camera looks straight down into the roofless cabin, nothing between the lens and the girls, the car's hood at the top of the frame: the driver in the left seat at the wheel, the gunner in the right seat. The two girls uncurl and stare up, hair blown flat, chests heaving, the gunner clutching the bazooka to her chest.
Shot 5, 7.6-10.4s. Camera on the dashboard, close on the driver behind the wheel, the gunner soft beside her on screen-left. No roof above them: open sky and passing rooftops behind their heads, wind tearing at the driver's hair. Her panting stops. Her eyes leave the mirror and lock forward, brows drop, jaw sets, nostrils flare; she speaks low and flat in American English: {I've got a plan. One shot.} The camera punches in on the last two words.
Shot 6, 10.4-15.0s. Camera high over the avenue, looking back at the corner. The roofless car slides hard left through the corner and tears up the avenue toward camera; from above, the open cabin, the tan seats and both girls' heads are in plain view. At 12.3s the monster overshoots and crashes into the corner building behind it. The car passes under the camera, which whips round to follow it away.
Shot 7, 15.0-18.9s. Hard cut at 15.0s to a new camera on the asphalt, very low. The roofless car charges at the camera, at 16.6s spins half a turn around it with smoking tyres, and accelerates back the way it came, toward the monster at the far end of the avenue; both girls' heads and whipping hair show above the doors the whole time. The car is still driving away toward the monster when the shot ends: hard cut at 18.9s.
Shot 8, 18.9-20.5s. After the hard cut, a new camera low at the front right fender, looking up. The gunner has climbed out of the open cabin onto the hood, while the driver stays at the wheel behind the windshield, her head and shoulders against the open sky. The gunner stands up into the wind, bazooka on her left shoulder, chin down, eyes narrowed to slits, lips pressed in a thin line, one slow breath out. At 19.7s the four charge bars light up green. At 20.3s the camera snaps forward and the focus jumps to the monster filling the street.
Shot 9, 20.5-23.2s. Camera low and side-on. Full speed for the whole shot. The roofless car brakes hard, nose dipping, tyres smoking, the driver still gripping the wheel. The gunner crouches on the hood, springs off it and flies up and forward at the monster in one clean straight arc, rising to the height of his head, the bazooka on her shoulder levelling at his mouth. The monster keeps charging at her, jaws opening in a roar, his arms low at his sides. The shot ends with her in mid-air in front of his face: hard cut at 23.2s.
Shot 10, 23.2-29.0s. Hard cut into slow motion. Flat side profile from a distance, the camera almost still. The whole shot is in slow motion, to the last frame. The monster on the left, jaws opening wide in a slow roar. The gunner hangs in the air on the right, face perfectly calm, one eye shut, hair floating, the barrel a straight line into his mouth, the green charge bars glowing. At 25.8s her finger squeezes the trigger: the muzzle flash swells slowly, the rocket slides out of the barrel nose-first with the flame at its tail and glides across the gap into his open mouth, while his jaws and arms keep moving at the same slow speed. Fire blooms slowly inside his mouth, his head tips back, the recoil drifts her backwards. End on that frame, fully lit, still in slow motion.

CONTINUITY
Keep both girls, the monster, the car and the bazooka identical in every shot. The right rear fender of the car is scorched black from the earlier blast for the whole video. The car has its roof only until 6.3s; from 6.3s to the last frame it is the open, roofless car in every shot and from every angle, and the roof never comes back. The driver stays behind the wheel in the left seat for the whole video. The gunner is inside the car in the right seat until 18.9s. The charge bars on the bazooka are dark until 19.7s and lit from 19.7s until the shot at 25.8s. Full speed until the cut at 23.2s; slow motion from 23.2s to the last frame for the gunner, the monster and the rocket alike.

<engine roar> <concrete impacts> <metal tearing> <tyre squeal> <bazooka shot> <explosion> <monster roar> Dialogue and sound effects only, the line spoken in American English; the soundtrack stays clean of music and the frame stays clean of subtitles.
~~~

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/50ac7203-4b8b-4a29-9733-2bdee4458f94.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

The second half also takes eight drafts. Because the previs already defines the action, the drafts are reviewed mainly for spatial consistency: in every shot it has to be clear where the monster is in relation to the car. If its position changes between cuts, the viewer can no longer follow the chase.

One draft has the most convincing monster jumps and camera angles. It is the only one of the eight rendered at 1080p.

Second half: Draft Mode, 480p

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_172519_9d4d6551-ed85-4a3b-ab0d-f52644dc0049.mp4>)

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_182015_ed207ec9-3b7c-478a-a456-8dc05e3ec51d.mp4>)

## Credit cost of the scene

- 16 drafts at 480p and 3 renders at 1080p: 2,832 credits
- The same 16 takes generated at 1080p: 7,424 credits

With Draft Mode, 19 generations cost less than 16 generations at 1080p. The number of generations matters less than the resolution they are made at.

## The same scene in HappyWan

For comparison, the same previs, prompts and references were used in HappyWan. HappyWan has no Draft Mode, so the takes were generated at 480p and then upscaled to 1080p.

The first half took eight takes at 480p. The results had more errors than expected, most likely because the scene combines saturated colors, fast action and a painted style, which tends to cause morphing.

HappyWan has no built-in upscale. As a workaround, the selected 480p take is attached as a video reference with a prompt that asks for an upscale.

HappyWan prompt:

~~~text
upscale
~~~

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_204308_5c4be1d5-aec2-408c-a8d4-d5514239f3c3.mp4>)

With a one-word prompt, the result differs from the source video and contains new details. The second prompt states what has to stay the same.

HappyWan prompt:

~~~text
Upscale <<<video_1>>> one to one. Every frame keeps exactly the same content, timing and motion
~~~

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_204308_5c4be1d5-aec2-408c-a8d4-d5514239f3c3.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

With the second prompt, the first seconds match the source, but then the video changes again. Generating directly at 1080p gives good style and color but poor spatial consistency: in some shots the two characters are not in the same car.

First half: the selected 480p take

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_204308_5c4be1d5-aec2-408c-a8d4-d5514239f3c3.mp4>)

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_222024_f8740909-961d-48f5-ba4b-5132df32d1c1.mp4>)

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_224840_13537dbe-f6f0-4437-be12-9ccd45b93a49.mp4>)

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_170027_f342cb7a-4158-493f-a294-9e836701cf2e.mp4>)

The second half gave similar results over six takes at 480p. Both upscaled versions have heavier linework and lose the painted look, and the direct 1080p version has changing proportions and morphing.

Second half: the selected 480p take

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_220718_471420df-2a90-4d4f-970f-65dd28f4d65c.mp4>)

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_221919_569341e0-59cb-449b-9617-dd96fcdec782.mp4>)

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_224858_713b369f-90a0-40a0-9ecf-49354f28d30b.mp4>)

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_183829_22d443f0-cbaf-4245-801f-27916140de85.mp4>)

HappyWan took 22 generations in total. The final scene uses the Seedance 2.5 takes, which keep the painted style and follow the previs and the reference images more closely.

## Summary

- When small details keep coming back wrong, a hand paintover can cost less than more generations.
- Change one thing per revision and tell the model what to keep.
- Plan staging, camera and timing in a Blender previs before generating video.
- Test takes in Seedance 2.5 Draft Mode at 480p and render only the selected ones at 1080p.
- Compare costs in credits, not in the number of generations: 19 generations with drafts cost 2,832 credits, while 16 takes at 1080p would cost 7,424.

CONNECT HIGGSFIELD MCP IN CLAUDE

Then recreate the workflow

Connect MCP

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/be2c4.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/54ec6.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/39792.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/07bf8.svg>)

70% OFF UNLIMITED DRAFT MODE
Try Seedance 2.5

<https://higgsfield.ai/generate?videoModel=seedance_2_5>
# Muse Video 2 first look: my short film KAAMOS, every prompt

https://higgsfield.ai/@thomas_lundstrom/blogs/muse-video-2-first-look-my-short-film-kaamos-every-prompt

This is the full breakdown of my first test of Muse Video 2, Meta's new video model, on Higgsfield. I made a short film with it called KAAMOS, the Finnish word for polar night:



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_2yLzar9qEBwWtKro0bFax4owvTR/ea4d1e5e-fa43-4e54-a30d-d3f5b5c4dc9e.mp4>)

## What you need

Higgsfield

Nano Banana Pro for the reference images, Muse Video 2 for the video. You find it in Cinema Studio.

Claude desktop app

I described my idea to Claude, and it made the assets and wrote the prompts. Paid plan needed.

Download: https://claude.ai/download

<https://claude.ai/download>

Higgsfield MCP

The connection that lets Claude generate on your Higgsfield account.

https://higgsfield.ai/mcp

<https://higgsfield.ai/mcp>

The prompting skill and workflow from Higgsfield

The Film Bible setup I used comes from Higgsfield's guide: How to make a short film with an AI agent in 7 steps, using Muse Video 2.0 on Higgsfield. The film bible and the prompt rules are attached there as downloads.

https://higgsfield.ai/guides/muse-video-film

<https://higgsfield.ai/guides/muse-video-film>

## The prompt structure

You have to prompt Muse Video 2 in a very specific way to get the best results. I used the Film Bible setup from the guide above, and every video prompt below follows the same structure:

- The scene and how many shots it has.
- The look, the references, the light, the colour, the camera and the acting.
- Every shot with its time code.
- The sounds in order.
- A list of rules at the end.

It is quite similar to how I usually prompt my videos, but I got the absolute best results with this exact structure.

Tip: Keep your reference images at around 2K. Muse Video 2 rejected my 5504 x 3072 px images a few times. When I scaled them down to 2560 px wide, they went through every time.

## The assets

### The characters

Me as the radio host (Nano Banana Pro, 16:9, 2K, 2 credits, input: my character sheet)



~~~text
A three-panel character reference sheet composed as one horizontal frame, divided into three equal vertical panels side by side with thin clean separation, the same man and the same outfit rendered identically across all three. No text, no labels, no numbering anywhere in the image.

The man is the same man as in the attached reference sheet. Everything about him other than his clothes is identical to the attached reference and unchanged: the same head shape, the same bone structure, the same jaw and chin, the same cheekbones, the same eye shape and spacing and tilt, the same grey-blue iris color, the same brow shape, the same nose, the same lips and mouth width, the same ears, the same short brown hair swept up and back from the forehead, the same light stubble, the same skin tone and finish, the same build and proportions. Only the wardrobe is different.

Wardrobe, a northern winter at the end of the 1980s, worn and lived in: a hip-length tobacco-brown corduroy work jacket with a cream sheepskin collar, worn open, the corduroy rubbed pale at the cuffs and pocket edges; under it a thick charcoal-grey wool roll-neck sweater, slightly pilled at the chest; straight dark indigo jeans faded at the knees; heavy black leather lace-up winter boots with pale salt marks at the toes. No hat, no gloves, no jewelry, no logos, no lettering.

LEFT PANEL: tight chest-up face lock. Framed from just above the crown down to the collarbones with the face filling the panel. The head is dead-on to camera, squared and level, both ears equally visible, the nose centered between the eyes, eyes directly into the lens, neutral tired expression, lips closed and relaxed, no smile. This is a flat frontal view: no three-quarter turn, no head rotation, no chin lifted or dropped, no tilt to either side. The grey roll-neck and the sheepskin collar enter at the bottom of the frame. Every facial plane, the eyes, brows, nose, lips, and hairline read at maximum detail.

CENTER PANEL: full body front view, no head, no neck, and no hair. The body faces the camera dead-on from the shoulders down to the boots: shoulders and hips both square to the lens and level, both sides of the figure equally visible, arms relaxed at the sides, hands open and loose, feet planted parallel and pointing straight at camera, weight even across both feet. This is a flat frontal view regardless of how the figure stands in the reference: no three-quarter turn, no rotation of the torso or hips away from the lens, no twist at the waist, no contrapposto, no weight shifted onto one hip, no shoulder dropped or pushed forward, no foot turned out. There is no head, no neck, and no hair at all: nothing rises above the shoulder line. The grey wool roll-neck collar holds its own three-dimensional shape at the top of the garment and its opening is an empty dark hollow looking down into the inside of the garment, with the inner back of the fabric faintly visible inside the opening. The garment reads as worn by an invisible body: full volume, natural drape, real fabric tension across the chest and shoulders, but nothing emerging from the neckline. No stump, no skin, no cut edge, no anatomy, no blood, not blurred, not faded, not dissolving, no wisps, no smoke, no ghosting, no transparency in the body. The panel keeps full headroom, generous empty field above the shoulders where the head would be, so the figure sits at the same scale and position in the frame as a normal full-body portrait.

RIGHT PANEL: full body rear, head attached. The complete figure from above the crown down to the boots, seen dead-on from directly behind: shoulders and hips square to the lens and level, the spine centered in the panel, arms relaxed at the sides, feet parallel, weight even. This is a flat rear view: no three-quarter turn, no rotation, no twist at the waist, no weight shifted onto one hip, no glance back over the shoulder. The short neat back of his hair, the sheepskin collar standing against the neck, the corduroy back panel with its yoke seam, the jacket hem at the hip, the jeans and the boot heels.

Skin renders at its true natural tone, identical in value and hue across the face, hands and neck in every panel, never darkened, never pale or cool-shifted.

The following applies uniformly across all three panels. The background is a single flat 18% neutral gray field, one uniform value at every pixel corner to corner, identical directly beside the subject and in the far corners, with no seam line, no gradient, no hotspot, no vignette, and no falloff to lighter or darker anywhere in the frame. It is a flat color field, not a photographed backdrop: no surface, no floor, no wall, no corner, no horizon, and no plane the figure stands on or in front of.

Relight from scratch overriding any reference lighting: completely flat shadowless illumination, one enormous soft frontal source at camera position wrapping the subject evenly, matched equal fill from camera-left and camera-right at identical intensity, matched fill from above and below, so both sides of the face read at exactly the same brightness. No key-and-fill ratio, no modelling, no shadow side, no cheek triangle, no nose shadow, no under-chin shadow, no rim light, no hair light, no kicker, no specular hotspot. Extremely low contrast, even, milky, catalogue-flat. Form is described by bone structure, hair strands, and fabric folds alone, not by light and shadow.

Absolutely zero shadow anywhere outside the subject. No cast shadow, no contact shadow, no floor shadow, no drop shadow, no ambient occlusion where the body meets the background, no soft darkening behind the shoulders or beneath the hem, no halo, no edge darkening, and no rim separating the figure from the field. Shading exists only on the subject and stops cleanly at the silhouette. Absolutely zero light bleed outside the subject: no spill, no glow, no bounce, no reflected color cast thrown from the skin or the wardrobe onto the background, and no brightening anywhere behind the figure.

Skin reads matte and velvety, zero shine on forehead, nose bridge, cheekbones, temples, and chin, no oily T-zone. Skin renders at its true natural skin tone and wardrobe at its true natural color, warmth preserved and natural against the neutral gray, never pale or washed-out or cool-shifted by the background. Real peach fuzz at the jaw and hairline, real soft fine even pore texture, subsurface scattering reading as semi-translucent biology, real hair rendered strand by strand with fine flyaways at the hairline, real fabric weave and drape, never plastic, never waxy, never glass-skin, never harsh.

Even sharpness edge to edge across the entire frame. No depth-of-field falloff, no bokeh, no background blur, no lens vignette, no lens distortion, no flare, no bloom, no chromatic aberration, no atmosphere, no air between the subject and the background. Photographed on a 50mm prime, soft natural film grain. Photographed not generated.
~~~

The caller, (Nano Banana Pro, 16:9, 2K, 2 credits, text only)



~~~text
A three-panel character reference sheet composed as one horizontal frame, divided into three equal vertical panels side by side with thin clean separation, the same woman and the same outfit rendered identically across all three. No text, no labels, no numbering anywhere in the image.

A slight Nordic woman with narrow shoulders who stands with her arms held a little too close to her body, as if always cold. Pale winter skin, the tip of the nose and the cheeks pink from frost. A long oval face with a high forehead, a narrow chin and a slightly long nose with a small bump on the bridge. Grey-green eyes set a touch close together under straight pale brows, pale sparse lashes, faint shadows of tiredness under the eyes. A thin wide mouth with chapped lips, the left corner sitting a little lower than the right. Ash-blonde shoulder-length hair, fine and flat, lifted by static at the crown as if a wool hat has just come off, with a fringe she cut herself: too short, ending a finger's width above the brows and slightly crooked, higher on her left. No makeup. A real, particular, unglamorous face.

Wardrobe, a northern winter at the end of the 1980s, well worn: a long bottle-green wool duffel coat to mid-calf, closed with three pale wooden toggles and one mismatched black button where the fourth toggle is missing, its hood lying flat on the back; a cream hand-knitted scarf wrapped twice around the neck; bright red hand-knitted wool mittens, thick and slightly too big, the single saturated color in the outfit; a grey wool skirt showing a hand's width below the coat; thick dark wool tights; short grey felt winter boots with black rubber soles. No jewelry, no logos, no lettering.

LEFT PANEL: tight chest-up face lock. Framed from just above the crown down to the collarbones with the face filling the panel. The head is dead-on to camera, squared and level, both ears equally visible, the nose centered between the eyes, eyes directly into the lens, neutral guarded expression, lips closed and relaxed. This is a flat frontal view: no three-quarter turn, no head rotation, no chin lifted or dropped, no tilt to either side. The cream scarf and the green coat collar enter at the bottom of the frame. Every facial plane, the eyes, brows, nose, lips, and hairline read at maximum detail.

CENTER PANEL: full body front view, no head, no neck, and no hair. The body faces the camera dead-on from the shoulders down to the boots: shoulders and hips both square to the lens and level, both sides of the figure equally visible, arms relaxed at the sides, hands in the red mittens hanging loose, feet planted parallel and pointing straight at camera, weight even across both feet. This is a flat frontal view: no three-quarter turn, no rotation of the torso or hips away from the lens, no twist at the waist, no contrapposto, no weight shifted onto one hip, no shoulder dropped or pushed forward, no foot turned out. There is no head, no neck, and no hair at all: nothing rises above the shoulder line, and no hair falls across the chest or shoulders. The wrapped cream knitted scarf holds its own three-dimensional shape at the top of the garment and its opening is an empty dark hollow looking down into the inside of the garment, with the inner back of the knit faintly visible inside the opening. The garment reads as worn by an invisible body: full volume, natural drape, real fabric weight, but nothing emerging from the neckline. No stump, no skin, no cut edge, no anatomy, no blood, not blurred, not faded, not dissolving, no wisps, no smoke, no ghosting, no transparency in the body. The panel keeps full headroom, generous empty field above the shoulders where the head would be, so the figure sits at the same scale and position in the frame as a normal full-body portrait.

RIGHT PANEL: full body rear, head attached. The complete figure from above the crown down to the boots, seen dead-on from directly behind: shoulders and hips square to the lens and level, the spine centered in the panel, arms relaxed at the sides, feet parallel, weight even. This is a flat rear view: no three-quarter turn, no rotation, no twist at the waist, no weight shifted onto one hip, no glance back over the shoulder. The fine flat hair ending at the scarf, the coat hood lying on the upper back, the long straight back of the coat, the red mittens at the sides, the felt boots.

Skin renders at its true natural tone, identical in value and hue across the face and neck in every panel, never darkened, never cool-shifted.

The following applies uniformly across all three panels. The background is a single flat 18% neutral gray field, one uniform value at every pixel corner to corner, identical directly beside the subject and in the far corners, with no seam line, no gradient, no hotspot, no vignette, and no falloff to lighter or darker anywhere in the frame. It is a flat color field, not a photographed backdrop: no surface, no floor, no wall, no corner, no horizon, and no plane the figure stands on or in front of.

Completely flat shadowless illumination, one enormous soft frontal source at camera position wrapping the subject evenly, matched equal fill from camera-left and camera-right at identical intensity, matched fill from above and below, so both sides of the face read at exactly the same brightness. No key-and-fill ratio, no modelling, no shadow side, no cheek triangle, no nose shadow, no under-chin shadow, no rim light, no hair light, no kicker, no specular hotspot. Extremely low contrast, even, milky, catalogue-flat. Form is described by bone structure, hair strands, and fabric folds alone, not by light and shadow.

Absolutely zero shadow anywhere outside the subject. No cast shadow, no contact shadow, no floor shadow, no drop shadow, no ambient occlusion where the body meets the background, no soft darkening behind the shoulders or beneath the hem, no halo, no edge darkening, and no rim separating the figure from the field. Shading exists only on the subject and stops cleanly at the silhouette. Absolutely zero light bleed outside the subject: no spill, no glow, no bounce, no reflected color cast thrown from the skin or the red mittens onto the background, and no brightening anywhere behind the figure.

Skin reads matte and velvety, zero shine. Skin renders at its true natural skin tone and wardrobe at its true natural color, never washed-out or cool-shifted by the background. Real peach fuzz at the jaw and hairline, real soft fine even pore texture, subsurface scattering reading as semi-translucent biology, real hair rendered strand by strand with fine flyaways, real wool weave and knit texture, never plastic, never waxy, never glass-skin, never harsh.

Even sharpness edge to edge across the entire frame. No depth-of-field falloff, no bokeh, no background blur, no lens vignette, no lens distortion, no flare, no bloom, no chromatic aberration, no atmosphere, no air between the subject and the background. Photographed on a 50mm prime, soft natural film grain. Photographed not generated.
~~~

The police sergeant (Nano Banana Pro, 16:9, 2K, 2 credits, text only)



~~~text
A three-panel character reference sheet composed as one horizontal frame, divided into three equal vertical panels side by side with thin clean separation, the same man and the same outfit rendered identically across all three. No text, no labels, no numbering anywhere in the image.

A tall, heavy, slow-moving Nordic small-town policeman late in his career, barrel chest and a large firm belly, thick neck, big square hands. A broad ruddy weathered face with fine broken veins across the cheeks and nose, a soft double chin, a wide fleshy nose, large ears with long lobes. Small pale blue eyes under heavy drooping upper lids, bushy grey brows with a few long wild hairs. A thick grey walrus moustache that hides the upper lip, stained yellowish on its right edge. Thin grey hair combed flat sideways across a mostly bald crown, pressed down in a ring where a hat has been sitting. Calm, patient, almost kind. A real, particular, unglamorous face.

Wardrobe, a northern winter at the end of the 1980s: a dark navy quilted winter duty parka to the hip with a dark brown fur collar, zipped halfway, completely plain with no badges, no insignia, no patches and no lettering anywhere; at the open neck a pale blue shirt collar and a dark navy tie with a slightly crooked knot; dark navy wool trousers with a sharp crease, a little short; heavy black leather winter boots; a wide black leather belt with a plain steel buckle showing under the belly. In his left hand he holds a grey fur hat with ear flaps tied up on top. No jewelry except a plain gold wedding ring.

LEFT PANEL: tight chest-up face lock. Framed from just above the crown down to the collarbones with the face filling the panel. The head is dead-on to camera, squared and level, bare-headed, both ears equally visible, the nose centered between the eyes, eyes directly into the lens, neutral patient expression, lips closed under the moustache. This is a flat frontal view: no three-quarter turn, no head rotation, no chin lifted or dropped, no tilt to either side. The fur collar, shirt collar and tie knot enter at the bottom of the frame. Every facial plane, the eyes, brows, nose, moustache, and hairline read at maximum detail.

CENTER PANEL: full body front view, no head, no neck, and no hair. The body faces the camera dead-on from the shoulders down to the boots: shoulders and hips both square to the lens and level, both sides of the figure equally visible, arms relaxed at the sides, the fur hat held in the left hand, the right hand open and loose, feet planted parallel and pointing straight at camera, weight even across both feet. This is a flat frontal view: no three-quarter turn, no rotation of the torso or hips away from the lens, no twist at the waist, no contrapposto, no weight shifted onto one hip, no shoulder dropped or pushed forward, no foot turned out. There is no head, no neck, and no hair at all: nothing rises above the shoulder line. The pale blue shirt collar with its tie knot, framed by the brown fur parka collar, holds its own three-dimensional shape at the top of the garment and its opening is an empty dark hollow looking down into the inside of the garment, with the inner back of the fabric faintly visible inside the opening. The garment reads as worn by an invisible body: full volume, natural drape, real fabric tension across the chest and belly, but nothing emerging from the neckline. No stump, no skin, no cut edge, no anatomy, no blood, not blurred, not faded, not dissolving, no wisps, no smoke, no ghosting, no transparency in the body. The panel keeps full headroom, generous empty field above the shoulders where the head would be, so the figure sits at the same scale and position in the frame as a normal full-body portrait.

RIGHT PANEL: full body rear, head attached. The complete figure from above the crown down to the boots, seen dead-on from directly behind: shoulders and hips square to the lens and level, the spine centered in the panel, arms relaxed at the sides, feet parallel, weight even. This is a flat rear view: no three-quarter turn, no rotation, no twist at the waist, no weight shifted onto one hip, no glance back over the shoulder. The thin grey hair and the thick red neck above the fur collar, the broad plain quilted back of the parka, the trouser creases, the boot heels, the fur hat hanging in the left hand.

Skin renders at its true natural tone, identical in value and hue across the face, neck and hands in every panel, never darkened, never pale or cool-shifted.

The following applies uniformly across all three panels. The background is a single flat 18% neutral gray field, one uniform value at every pixel corner to corner, identical directly beside the subject and in the far corners, with no seam line, no gradient, no hotspot, no vignette, and no falloff to lighter or darker anywhere in the frame. It is a flat color field, not a photographed backdrop: no surface, no floor, no wall, no corner, no horizon, and no plane the figure stands on or in front of.

Completely flat shadowless illumination, one enormous soft frontal source at camera position wrapping the subject evenly, matched equal fill from camera-left and camera-right at identical intensity, matched fill from above and below, so both sides of the face read at exactly the same brightness. No key-and-fill ratio, no modelling, no shadow side, no cheek triangle, no nose shadow, no under-chin shadow, no rim light, no hair light, no kicker, no specular hotspot. Extremely low contrast, even, milky, catalogue-flat. Form is described by bone structure, hair strands, and fabric folds alone, not by light and shadow.

Absolutely zero shadow anywhere outside the subject. No cast shadow, no contact shadow, no floor shadow, no drop shadow, no ambient occlusion where the body meets the background, no soft darkening behind the shoulders or beneath the hem, no halo, no edge darkening, and no rim separating the figure from the field. Shading exists only on the subject and stops cleanly at the silhouette. Absolutely zero light bleed outside the subject: no spill, no glow, no bounce, no reflected color cast onto the background, and no brightening anywhere behind the figure.

Skin reads matte, zero shine. Skin renders at its true natural skin tone and wardrobe at its true natural color, never washed-out or cool-shifted by the background. Real soft fine even pore texture, subsurface scattering reading as semi-translucent biology, real hair and moustache rendered strand by strand, real quilted fabric, fur and wool texture, never plastic, never waxy, never glass-skin, never harsh.

Even sharpness edge to edge across the entire frame. No depth-of-field falloff, no bokeh, no background blur, no lens vignette, no lens distortion, no flare, no bloom, no chromatic aberration, no atmosphere, no air between the subject and the background. Photographed on a 50mm prime, soft natural film grain. Photographed not generated.
~~~

The night clerk (Nano Banana Pro, 16:9, 2K, 2 credits, text only)



~~~text
A three-panel character reference sheet composed as one horizontal frame, divided into three equal vertical panels side by side with thin clean separation, the same young man and the same outfit rendered identically across all three. No text, no labels, no numbering anywhere in the image.

A lanky young Nordic man who works the night shift at a rural petrol station, grown too fast for his own frame: narrow sloping shoulders, long arms, a long neck with a prominent Adam's apple, a slight forward slouch. A long narrow face with a weak chin, a long straight nose, ears that stick out. Sleepy pale blue eyes with heavy lids and faint dark circles, thin fair brows. A wispy, patchy attempt at a fair moustache on the upper lip. A slightly open, uncertain mouth held closed. Dirty-blond hair in a home-cut mullet: short and uneven on top and at the sides, long, thin and limp at the back down to the collar. A real, particular, unglamorous face.

Wardrobe, a northern winter at the end of the 1980s: an oversized crinkly nylon shell-suit jacket in purple and teal color blocks with a white stripe across the chest, zipped all the way up to a stand collar under the chin, the sleeves a little too short; over it a navy padded sleeveless work vest, unzipped, completely plain with no logo and no lettering; pale stone-washed jeans that end too high above the ankle; white tube socks; scuffed grey trainers; a black plastic digital wristwatch on the left wrist. No jewelry.

LEFT PANEL: tight chest-up face lock. Framed from just above the crown down to the collarbones with the face filling the panel. The head is dead-on to camera, squared and level, both ears equally visible, the nose centered between the eyes, eyes directly into the lens, neutral sleepy expression, lips closed. This is a flat frontal view: no three-quarter turn, no head rotation, no chin lifted or dropped, no tilt to either side. The zipped purple and teal stand collar and the navy vest enter at the bottom of the frame. Every facial plane, the eyes, brows, nose, lips, and hairline read at maximum detail.

CENTER PANEL: full body front view, no head, no neck, and no hair. The body faces the camera dead-on from the shoulders down to the trainers: shoulders and hips both square to the lens and level, both sides of the figure equally visible, arms relaxed at the sides, hands open and loose, feet planted parallel and pointing straight at camera, weight even across both feet. This is a flat frontal view: no three-quarter turn, no rotation of the torso or hips away from the lens, no twist at the waist, no contrapposto, no weight shifted onto one hip, no shoulder dropped or pushed forward, no foot turned out. There is no head, no neck, and no hair at all: nothing rises above the shoulder line, and no hair falls across the shoulders. The zipped nylon stand collar holds its own three-dimensional shape at the top of the garment and its opening is an empty dark hollow looking down into the inside of the garment, with the inner back of the fabric faintly visible inside the opening. The garment reads as worn by an invisible body: full volume, natural drape, real fabric tension across the chest and shoulders, but nothing emerging from the neckline. No stump, no skin, no cut edge, no anatomy, no blood, not blurred, not faded, not dissolving, no wisps, no smoke, no ghosting, no transparency in the body. The panel keeps full headroom, generous empty field above the shoulders where the head would be, so the figure sits at the same scale and position in the frame as a normal full-body portrait.

RIGHT PANEL: full body rear, head attached. The complete figure from above the crown down to the trainers, seen dead-on from directly behind: shoulders and hips square to the lens and level, the spine centered in the panel, arms relaxed at the sides, feet parallel, weight even. This is a flat rear view: no three-quarter turn, no rotation, no twist at the waist, no weight shifted onto one hip, no glance back over the shoulder. The long thin back of the mullet lying over the collar, the plain navy back of the padded vest, the purple and teal sleeves, the short jeans, the white socks and the trainer heels.

Skin renders at its true natural tone, identical in value and hue across the face, neck and hands in every panel, never darkened, never pale or cool-shifted.

The following applies uniformly across all three panels. The background is a single flat 18% neutral gray field, one uniform value at every pixel corner to corner, identical directly beside the subject and in the far corners, with no seam line, no gradient, no hotspot, no vignette, and no falloff to lighter or darker anywhere in the frame. It is a flat color field, not a photographed backdrop: no surface, no floor, no wall, no corner, no horizon, and no plane the figure stands on or in front of.

Completely flat shadowless illumination, one enormous soft frontal source at camera position wrapping the subject evenly, matched equal fill from camera-left and camera-right at identical intensity, matched fill from above and below, so both sides of the face read at exactly the same brightness. No key-and-fill ratio, no modelling, no shadow side, no cheek triangle, no nose shadow, no under-chin shadow, no rim light, no hair light, no kicker, no specular hotspot. Extremely low contrast, even, milky, catalogue-flat. Form is described by bone structure, hair strands, and fabric folds alone, not by light and shadow.

Absolutely zero shadow anywhere outside the subject. No cast shadow, no contact shadow, no floor shadow, no drop shadow, no ambient occlusion where the body meets the background, no soft darkening behind the shoulders or beneath the hem, no halo, no edge darkening, and no rim separating the figure from the field. Shading exists only on the subject and stops cleanly at the silhouette. Absolutely zero light bleed outside the subject: no spill, no glow, no bounce, no reflected color cast thrown from the purple and teal jacket onto the background, and no brightening anywhere behind the figure.

Skin reads matte, zero shine. Skin renders at its true natural skin tone and wardrobe at its true natural color, never washed-out or cool-shifted by the background. Real peach fuzz at the jaw and hairline, real soft fine even pore texture, subsurface scattering reading as semi-translucent biology, real hair rendered strand by strand, real crinkled nylon, quilted padding and denim texture, never plastic, never waxy, never glass-skin, never harsh.

Even sharpness edge to edge across the entire frame. No depth-of-field falloff, no bokeh, no background blur, no lens vignette, no lens distortion, no flare, no bloom, no chromatic aberration, no atmosphere, no air between the subject and the background. Photographed on a 50mm prime, soft natural film grain. Photographed not generated.
~~~

The clerk belongs to a petrol station scene that did not make the final cut.

### The places

The radio booth (Nano Banana Pro, 21:9, 2K, 2 credits, text only)



~~~text
A cinematic still photograph of the empty on-air booth of a tiny small-town radio station in northern Finland deep in a winter night at the end of the 1980s, a low composition from the dark corner of the room at desk height looking diagonally across a worn mixing desk, a broadcast microphone on a sprung arm anchored on the left third in the near foreground, a reel-to-reel tape machine standing against the wall on the right third, and a wide soundproof window in the back wall looking into a dark outer room, the frame holding the stillness of a room where someone has just stepped out.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no lower thirds, no watermarks, no logos overlaid on the image, no timecode, no UI or social-media overlays, no borders, no frame labels anywhere in the image.

Dark wood-panelled walls with yellowed perforated acoustic tiles above them, a low ceiling, a brown carpet worn pale under the chair. The desk is a small mixing console with rows of round knobs and faders, two glowing needle meters, a turntable with a record on it, a corded telephone with a row of small square lamp buttons, a heavy glass ashtray, a steel thermos and a coffee cup, a pair of large headphones lying on a stack of record sleeves whose covers are too dark to read. A swivel chair with a cracked vinyl seat is pushed back from the microphone. Above the soundproof window sits a small plain glass lamp box. Beyond the double glass the outer room is nearly black, a single wooden chair against its far wall. A narrow outside window on the far right shows blue-black polar night and a snow-covered roof. Nothing on any surface carries readable lettering. No people.

The small brass desk lamp beside the telephone is the anchor of the frame: a low warm source throwing a hard pool across the desk, the knobs and the base of the microphone, falling off to near-black within arm's reach and leaving the camera side of every object in shadow. The two needle meters glow amber and the lamp box above the window glows deep red, laying a thin red edge along the top of the tape machine and the rim of the microphone. Through the outside window a cold sodium-orange street light on snow reads small and distant, the one cool-warm clash in the room. The air carries real density at every depth: the foreground microphone already softened a touch, the desk a step lower in contrast, the glass and the dark room beyond it paler and closer to the brown ambient, blacks lifted and grainy between every source.

Captured with a wide-latitude cinema look through a vintage anamorphic lens with a wide field of view, oval bokeh on the deeper highlights, a gentle horizontal squeeze, soft frame-edge falloff, natural bloom around every point light source. Color-negative motion-picture film rendition, tungsten-balanced and pushed for night, heavy fine grain across the entire frame and heaviest in the lifted shadows. Low macro contrast with blacks lifted at every depth and highlights rolling off softly, never clipping; high micro contrast with razor texture in every surface: wood, brushed metal, glass, vinyl, carpet. A real photographic frame from a real camera on a real location, no CGI, no rendered look, no game-engine look, no digital cleanliness, no plastic surfaces, no glossy AI sheen, no oversharpening, no HDR overprocessing.
~~~

The frozen lake with the car (Nano Banana Pro, 21:9, 2K, 2 credits, text only)



~~~text
A cinematic still photograph of a wide frozen lake in northern Finland at midday in the polar night, when the sun never clears the horizon, a low wide composition from knee height on the snow-covered ice looking out across the lake, a pair of tyre tracks running from the bottom of the frame into the distance, a small abandoned car stopped alone on the ice weighted to the right third in the middle distance, and a black spruce shoreline lying thin along the upper third, the frame holding a vast, cold, suspended stillness.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no lower thirds, no watermarks, no logos overlaid on the image, no timecode, no UI or social-media overlays, no borders, no frame labels anywhere in the image.

Wind-packed snow over lake ice, scoured into low ridges, with patches of bare dark ice showing through near the camera. The car is a small boxy two-door saloon from the 1970s in faded mustard yellow, with no badges and no readable plates, frost on its windows, its driver's door standing wide open and a drift of snow already on the sill. A line of thin wooden poles marks an ice road running past it toward the far shore. On the shoreline a few small wooden houses sit dark among the trees, and one tall mast stands above the forest far to the left. No people, no footprints except one faint line leading away from the open door toward the trees.

The car is the anchor of the frame. Its headlights are still on, weak and yellow, the one warm source in the picture, lighting a short patch of snow in front of the bumper. Everything else is lit by the sky alone: a broad, soft, shadowless deep blue from overhead, with a thin band of rose and pale orange lying along the southern horizon behind the trees, so the car and the poles read as dark shapes against paler snow. The air carries real density at every depth: the snow ridges at the lens already softened a touch, the car a step paler and bluer, the pole line fading, the far shoreline melting into the horizon band, blacks lifted and grainy in the trees.

Captured with a wide-latitude cinema look through a vintage anamorphic lens with a wide field of view, oval bokeh on the deeper highlights, a gentle horizontal squeeze, soft frame-edge falloff, natural bloom around every point light source. Color-negative motion-picture film rendition, tungsten-balanced so the twilight reads deep blue, heavy fine grain across the entire frame and heaviest in the lifted shadows. Low macro contrast with blacks lifted at every depth and highlights rolling off softly, never clipping; high micro contrast with razor texture in every surface: snow crust, ice, frosted glass, faded paint, bark. A real photographic frame from a real camera on a real location, no CGI, no rendered look, no game-engine look, no digital cleanliness, no plastic surfaces, no glossy AI sheen, no oversharpening, no HDR overprocessing.
~~~

The police office (Nano Banana Pro, 21:9, 2K, 2 credits, text only)



~~~text
A cinematic still photograph of an empty small-town police office in northern Finland on a winter night at the end of the 1980s, a locked composition from the dark side of the room at seated eye level looking across a heavy wooden desk, a swivel chair behind the desk on the left third and a plain wooden visitor's chair in front of it on the right third, the two chairs facing each other across the lamp, the frame holding the stillness of a room that is waiting for two people to sit down.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no lower thirds, no watermarks, no logos overlaid on the image, no timecode, no UI or social-media overlays, no borders, no frame labels anywhere in the image.

Pale green painted walls gone dull with age, a brown linoleum floor, a grey steel filing cabinet, a coat stand with one empty hook, a wall map of a lake district too dim to read, a round wall clock in shadow. On the desk: a green leather blotter, a heavy black corded telephone, a manual typewriter under a dust cover, a glass ashtray, a small round metal pastille tin, a stack of brown card folders. In the left wall a door with a frosted glass pane. In the back wall a window with half-open metal blinds. Nothing in the room carries readable lettering. No people.

The desk lamp with its dark green metal shade is the anchor of the frame: a low warm source throwing a hard, tight pool onto the blotter and the pastille tin and lighting only the edges of the two chairs, the rest of the room falling away into green-black shadow, the camera on the unlit side. Through the frosted pane of the door a cold green-white corridor light spills a pale rectangle across the floor camera-left. Through the blinds a sodium-orange street light and slow falling snow lay thin orange bars on the back wall. The air carries real density at every depth: the near chair back already softened a touch, the desk a step lower in contrast, the back wall and window paler and closer to the green ambient, blacks lifted and grainy between every source.

Captured with a wide-latitude cinema look through a vintage anamorphic lens with a normal field of view, oval bokeh on the deeper highlights, a gentle horizontal squeeze, soft frame-edge falloff, natural bloom around every point light source. Color-negative motion-picture film rendition, tungsten-balanced and pushed for night, heavy fine grain across the entire frame and heaviest in the lifted shadows. Low macro contrast with blacks lifted at every depth and highlights rolling off softly, never clipping; high micro contrast with razor texture in every surface: painted plaster, wood, linoleum, steel, frosted glass. A real photographic frame from a real camera on a real location, no CGI, no rendered look, no game-engine look, no digital cleanliness, no plastic surfaces, no glossy AI sheen, no oversharpening, no HDR overprocessing.
~~~

The petrol station (Nano Banana Pro, 21:9, 2K, 2 credits, text only)



~~~text
A cinematic still photograph of the empty shop of a small rural petrol station in northern Finland on a snowy night at the end of the 1980s, a composition from just inside the room at chest height looking along the sales counter, the counter with its till running down the left third, a wall-mounted coin payphone beside the glass entrance door on the right third, and a wide plate-glass window between them showing two old fuel pumps under a canopy outside, the frame holding the dead quiet of a place that stays open all night for nobody.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no lower thirds, no watermarks, no logos overlaid on the image, no timecode, no UI or social-media overlays, no borders, no frame labels anywhere in the image.

A speckled linoleum floor with grey puddles of melted snow and a rubber mat at the door. A laminate counter with a mechanical cash register, a glass coffee pot on a hotplate, a rack of chocolate bars and a jar of sweets, all in plain unmarked wrappers. Behind the counter, shelves of motor oil cans, fan belts, windscreen scrapers and cigarette cartons, every label a plain block of color with no readable words, and a stool. A round convex security mirror high in the corner. The payphone is a grey steel box with a black handset on a coiled cord, a small shelf under it. Outside, the two pumps are squat and rounded with dials instead of digits, snow on their tops, and beyond them an empty road. No people, no cars.

The ceiling tubes are the anchor of the light: a hard, flat, green-cyan wash from directly overhead that makes every surface look tired and falls off toward the corners, one tube near the door dimmer than the rest. Behind the counter the orange coil of a small electric heater gives the one warm point in the room, glowing on the side of the stool. Outside, the canopy tubes light the falling snow from above in cold white, and far down the road a single sodium lamp reads small and orange. The window glass carries a faint reflection of the interior tubes over the night. The air carries real density at every depth: the near end of the counter already softened a touch, the payphone and door a step lower in contrast, the pumps outside paler behind the glass, the road fading into blue-black, blacks lifted and grainy between every source.

Captured with a wide-latitude cinema look through a vintage anamorphic lens with a wide field of view, oval bokeh on the deeper highlights, a gentle horizontal squeeze, soft frame-edge falloff, natural bloom around every point light source. Color-negative motion-picture film rendition, tungsten-balanced and pushed for night so the tubes read green, heavy fine grain across the entire frame and heaviest in the lifted shadows. Low macro contrast with blacks lifted at every depth and highlights rolling off softly, never clipping; high micro contrast with razor texture in every surface: linoleum, laminate, steel, glass, snow. A real photographic frame from a real camera on a real location, no CGI, no rendered look, no game-engine look, no digital cleanliness, no plastic surfaces, no glossy AI sheen, no oversharpening, no HDR overprocessing.
~~~

### The prop

The brick phone (Nano Banana Pro, 16:9, 2K, 2 credits, text only)



~~~text
A prop reference sheet for a film: one single hand-held mobile telephone from the late 1980s, shown three times side by side at the same scale on one horizontal frame: on the left a straight-on front view, in the centre a three-quarter view, on the right a straight side profile. Nothing else in the image, no hand, no person.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no labels, no watermarks, no logos, no borders, no frame labels anywhere in the image.

The telephone is a tall, heavy, one-piece handset of the kind people called a brick, about twenty centimetres tall without its antenna, eight centimetres wide and five centimetres deep. It is a solid slab with no hinge, no flap and no folding part of any kind. The body is matte charcoal grey plastic with slightly rounded edges and a fine moulded grain. A thick black rubber antenna about twelve centimetres long rises from the top right corner. On the front, from the top down: a narrow earpiece grille of horizontal slots, a small rectangular liquid crystal display tinted dull green and showing nothing, two wide pale grey rubber buttons side by side, then a grid of twelve small rounded pale grey rubber buttons in four rows of three, worn smooth and blank, then a mouthpiece of a few small holes near the bottom edge. A thick removable battery pack is clipped to the whole back, making the telephone deep and blocky in profile, with a ribbed release catch. The corners are scuffed pale and the plastic is lightly scratched from years of use. There is no brand, no logo, no lettering and no numerals anywhere on it.

The background is a single flat 18% neutral grey field, one uniform value corner to corner, with no gradient, no vignette, no surface, no floor and no horizon. Completely flat shadowless frontal light, no key direction, no cast shadow, no contact shadow, no reflection on the background, no glow. The plastic, rubber and display render at their true colours.

Even sharpness edge to edge, no depth of field, no blur, no lens distortion. A real photographed object: real moulded plastic with fine grain, real rubber with a dull sheen, real wear, soft natural film grain. No CGI look, no glossy render, no oversharpening.
~~~

## Scene 1. The request line

The opening of the film (Muse Video 2, 30 s, 720p, 30 credits)

@image1 is me as the radio host, @image2 is my character sheet and @image3 is the radio booth.



~~~text
A multi-shot scene of seven shots from a live action feature film, 30 seconds, 21:9, joined by hard cuts. A night radio host alone in his booth is live on air when the request line rings, and he takes the call. Still and tense. Not a trailer, not a music video: no music at any point.

LOOK
Live action on 35 mm film. A small town in northern Finland, December 1989, the weeks when the sun does not rise. Visible living grain, soft orange halation around lamps, deep blacks that keep their texture, the picture a little dark. Real worn places, real tired skin.

REFERENCES
<<<image_1>>> and <<<image_2>>> are the same man, the radio host. <<<image_1>>> is how he looks in this film: take his face, hair, stubble and every piece of clothing from it. <<<image_2>>> is a second look at his face and build only: ignore its clothes. Ignore the grey background and the three-panel layout of both sheets.
<<<image_3>>> is the radio booth: use it for materials, colours, light and layout, never as a flat backdrop.

GEOMETRY
He sits on the swivel chair at the desk with the microphone on its arm in front of his mouth. The telephone is by his right hand. The reel-to-reel tape machine stands against the wall beside the desk. Behind him is the soundproof window to the dark outer room, with the red lamp box above it. This never changes.

LIGHT
Only what is in the room: the small brass desk lamp, the two amber needle meters, the red lamp above the window. In every shot the desk lamp is beside or behind him and the camera stands on the dark side of his face: the near cheek in shadow, a thin warm line along the far cheek, the nose and the hair, a red edge on his shoulder. No light from the camera side, no fill on the front of the face.

COLOUR
Dark brown wood and black as the ground, lamp amber second, the red lamp as the one accent.

CAMERA
Locked frames and very slow push-ins on 35 mm and 50 mm lenses, shallow focus, from the dark part of the room. No handheld, no floating.

MOTION
Real 24 frames a second, 180 degree shutter, normal speed throughout. No slow motion, no speed ramps, no ghosting, no duplicate hands.

PERFORMANCE
He is a late-night radio presenter speaking live to his listeners: unhurried, low, intimate, the same calm delivery from the first word to the last. The cause of the scene: a stranger then tells him something he cannot un-hear. How he hides it: he stays the calm voice of the station. Where it shows: his eyes stop moving, one swallow, his thumb pressing white on the handset.
The woman on the telephone is frightened and out of breath, as if she has been running in the cold. She speaks quickly and quietly, holding herself together on the first line and close to breaking on the second.
Voices are low and close, never projected. Spoken English. The station name Kaamos is said the Finnish way, "KAH-moss", and the number is said "one oh one".

SHOTS
Shot 1, 0-2.5 s. Detail, locked. The two reels of the tape machine turn slowly, the red lamp reflected in their metal.
Shot 2, 2.5-12 s. Close-up on him, 50 mm, slow push in, the microphone at the edge of frame. He leans in to the microphone and says, low and unhurried: "Three in the morning. The sun has been gone thirty-one days. You're awake. So am I. This is Kaamos Radio, one oh one." As the last word leaves his mouth a telephone starts to ring beside him, a loud old mechanical bell. His eyes go toward it.
Shot 3, 12-15 s. Detail, locked. The telephone rings a second time, its bell loud in the small room, and one small square lamp button on it blinks with the ring. His hand comes into the lamp light and lifts the handset. The ringing stops at once.
Shot 4, 15-20 s. Close-up on him, the handset at his ear, locked. He listens. A woman's voice on the line, small and close, only a voice: "Tomorrow they will find my car on the ice." His eyes stop moving.
Shot 5, 20-25.5 s. Tighter close-up in profile from the dark side, the red lamp out of focus behind him. Her voice, breaking: "They will try to blame me. You have to help me." He opens his mouth to answer. A click, then the dial tone.
Shot 6, 25.5-27.5 s. Detail. His hand lowers the handset slowly onto its cradle and stays on it.
Shot 7, 27.5-30 s. Wide, locked, from the dark outer room through the soundproof glass. He sits small in the pool of the lamp, not moving, then turns his head to look at the tape reels, still turning. Hold.

SOUND
In order: equipment hum and faint tape hiss, his voice close and dry into the microphone, then the telephone ringing twice, a real mechanical bell from the 1980s, loud and clearly heard, the second ring cut short as the handset is lifted. Then her voice thin through a long telephone line, breathing hard, a click, the dial tone, the handset set down, the reels turning. Two voices only: his, and hers on the line. She is never seen.

RULES
Nobody looks into the lens. No text on screen, no subtitles, nothing readable on any sign, label or lamp box. Every object is moved by a visible hand. 1989: no mobile phones, no flat screens. His face, hair and clothes stay the same in every shot. The telephone must be heard ringing before he picks it up. Light rule for every shot: the camera is in the dark, the light is beside or behind him. No music.
~~~

I changed the story so the caller is my wife, and the scene cuts between both ends of the call (Muse Video 2, 30 s, 720p, 30 credits)

@image1 is me as the radio host, @image2 is the caller, @image3 is the radio booth and @image4 is the petrol station.



~~~text
A multi-shot scene of seven shots from a live action feature film, 30 seconds, 21:9, joined by hard cuts. The scene opens on a telephone already ringing. A night radio host, live on air in his booth, picks it up and it is his wife, calling from a payphone in a petrol station in the middle of the night, in a panic, begging him for help. The scene cuts back and forth between the two ends of the call. Not a trailer, not a music video: no music at any point.

LOOK
Live action on 35 mm film. A small town in northern Finland, December 1989, the weeks when the sun does not rise. Visible living grain, soft halation around lamps, deep blacks that keep their texture, the picture a little dark. Real worn places, real tired skin.

REFERENCES
<<<image_1>>> is the radio host, the husband: take his face, hair, stubble, build and every piece of clothing from it. He wears a plain gold wedding ring.
<<<image_2>>> is his wife: take her face, her ash-blonde hair with the short crooked fringe, the green duffel coat and the cream scarf from it. In this scene she has only one red wool mitten, on her left hand. Her right hand is bare, red and raw with cold. Snow is melting in her hair and on her shoulders, her face is wet with tears and her nose is red.
Ignore the grey background and the three-panel layout of both sheets.
<<<image_3>>> is the radio booth, his end of the call. <<<image_4>>> is the petrol station shop, her end of the call. Use them for materials, colours, light and layout, never as flat backdrops.

GEOMETRY
Two places, never mixed. In the booth he sits at the desk with the microphone on its arm, the telephone by his hand, the reel-to-reel tape machine against the wall and the red lamp box above the soundproof window. In the petrol station she stands at the payphone on the wall beside the glass door, with the big window and the two fuel pumps behind her and falling snow under the canopy light outside. The shop is empty: nobody else is seen. He is only ever in the booth. She is only ever at the payphone.

LIGHT
Booth: the small brass desk lamp, the two amber needle meters, the red lamp. Petrol station: green-cyan ceiling tubes, cold white canopy light on the snow outside. In every shot the light is beside or behind the person and the camera is on the dark side of the face. No light from the camera side.

COLOUR
Booth: dark brown wood and black, lamp amber, the red lamp as the accent. Petrol station: tube green, cold white snow light, the one red mitten as the accent.

CAMERA
Booth: locked frames and very slow push-ins on a 50 mm lens, shallow focus. Petrol station: one handheld operator on a 35 mm lens, very close to her face, unsteady, breathing with her.

MOTION
Real 24 frames a second, 180 degree shutter, normal speed throughout. No slow motion, no speed ramps, no ghosting, no duplicate hands.

PERFORMANCE
The wife. This is the most important performance in the scene and it is acted with her whole face and body, on screen. She has just run a long way through the snow from something terrible. She is crying, out of breath and shaking with cold and fear. She clings to the handset with both hands. Her voice is raw, loud enough to break, never flat and never calm: she gulps air between phrases, her pitch jumps, her words tumble out and then stall, she sobs in the middle of a sentence and forces herself on. She keeps glancing at the window behind her as if someone is coming. By her last line she is begging.
The husband. He answers as the calm voice of the station. The moment he hears her, that voice is gone: he sits forward, grips the handset, and his own fear comes up fast.
Each line is spoken in the speaker's own close-up, lips moving exactly with the words. Spoken English. Her name is Aino, said "EYE-no". His name is Thomas.

SHOTS
Shot 1, 0-3.5 s. Detail in the booth, locked. An old telephone is already ringing as the scene begins, a loud mechanical bell, one small square lamp button blinking with each ring. It rings twice. A man's hand with a plain gold wedding ring comes into the lamp light and lifts the handset. The ringing stops.
Shot 2, 3.5-9 s. Petrol station, handheld close-up on the wife at the payphone, the handset pressed to her ear with both hands, tears on her face, snow in her hair. She says, gasping, fast: "Thomas, it's me. I know you're on air. I'm sorry, I'm sorry."
Shot 3, 9-12 s. Booth, close-up on the husband with the handset at his ear. His face changes. He leans forward and says, low and urgent: "Aino? What's wrong?"
Shot 4, 12-19.5 s. Petrol station, tighter close-up on her. The words tumble out between sobs: "Something happened on the ice. There's a man. He's not moving. They're going to say it was me." She presses her bare hand over her mouth and looks over her shoulder at the window.
Shot 5, 19.5-21.5 s. Booth, tight close-up on him listening. His eyes stop moving. He swallows. He cannot speak.
Shot 6, 21.5-27 s. Petrol station, close-up on her, begging, her voice cracking: "Please. You have to help me. I don't know what to do." Behind her the headlights of a car swing across the big window. She turns her head toward them, terrified, and slams the handset onto its hook.
Shot 7, 27-30 s. Booth, close-up on him. He says, louder: "Aino? Aino!" Only the dial tone answers. He slowly lowers the handset. Hold on his face.

SOUND
In order: the telephone bell ringing twice, the handset lifted, booth hum and tape hiss. Her voice in the petrol station is full, close and human, with her sobbing breath, the buzz of the tubes and wind at the door behind it. His voice is close and dry. While he listens in shot 5, her crying is heard small through the telephone. Then a car engine arriving outside the petrol station, the handset slammed down, a click, the dial tone in the booth. Two voices only: his and hers.

RULES
Nobody looks into the lens. No text on screen, no subtitles, nothing readable on any sign, label, packet or lamp box. Every object is moved by a visible hand. 1989: no mobile phones, no flat screens. She has one red mitten only, on her left hand. Nobody is seen inside the car outside. Faces, hair and clothes stay the same in every shot. Her voice must sound like a living, terrified, crying woman, never robotic, flat or calm. No music.
~~~

## Scene 2. The crime scene

The next day I walk out onto the frozen lake and find the police at her car. I notice a red mitten in the snow that nobody else has seen, and hide it just before the sergeant sends me home.

The take in the film (Muse Video 2, 30 s, 720p, 30 credits)

@image1 is me as the radio host, @image2 is my character sheet, @image3 is the police sergeant and @image4 is the frozen lake with the car.



~~~text
A multi-shot scene of nine shots from a live action feature film, 30 seconds, 21:9, joined by hard cuts. At midday in the polar night a man walks out onto a frozen lake and finds a police scene: an abandoned car, a body under a blanket on the ice beside it, and officers at work. Standing well back from them, he notices one red mitten in the snow that nobody else has seen, and hides it in his pocket just before the police sergeant walks over and sends him home. Mostly silent. Not a trailer, not a music video: no music at any point.

LOOK
Live action on 35 mm film. A small town in northern Finland, December 1989, the weeks when the sun does not rise. Visible living grain, deep blue shadows that keep their texture, the picture a little dark. Real cold: breath smokes, noses are red, snow blows low across the ice.

REFERENCES
<<<image_1>>> and <<<image_2>>> are the same man, the radio host. <<<image_1>>> is how he looks in this film: take his face, hair, stubble and every piece of clothing from it. <<<image_2>>> is a second look at his face and build only: ignore its clothes.
<<<image_3>>> is the police sergeant: take his face, moustache and clothes from it. Out here he wears the grey fur hat on his head. Ignore the grey background and the three-panel layout of all the sheets.
<<<image_4>>> is the frozen lake with the abandoned mustard car: use it for the car, the ice, the light and the layout, never as a flat backdrop.

THE POLICE SCENE
The mustard car is already there when the scene begins, standing on the ice with its driver's door open, exactly as in <<<image_4>>>. On the ice a few steps in front of the car lies a person who was hit by it, completely covered by a grey wool blanket, with only one dark winter boot showing at the end. No face, no wound and no blood are ever seen. Three uniformed police officers in long dark blue winter coats and grey fur hats work around the car: one crouches beside the blanket writing in a notebook, one photographs the car with an old flash camera, one walks slowly with a torch studying the tyre tracks. The sergeant from <<<image_3>>> stands by the car watching them. A plain dark police car is parked on the ice behind the mustard car with one blue lamp turning slowly on its roof. No lettering or badges can be read on anything.

GEOMETRY
The car, the blanket and all the police are together in one group far out on the ice, with the forest shoreline behind them. The man walks out from the shore and stops well short of them, about thirty paces from the car, outside the scene. He never goes closer than that and never reaches the car. The red mitten lies in the snow near his own boots, thirty paces from the car, where none of the police have looked. When the sergeant comes to him, the sergeant walks the thirty paces away from the car toward the man. The police scene is always behind the sergeant. This never changes.

LIGHT
Only what is there: a deep blue dusk from overhead, a thin band of rose on the horizon, the car's weak yellow headlights, the slow blue sweep of the police lamp, the white pop of the camera flash, one torch. In every shot the rose horizon is behind the person and the camera is on the dark blue side of the face, so the near cheek is blue shadow and a thin pale line runs along the far cheek and the shoulder. No light from the camera side.

COLOUR
Blue snow and blue-black forest as the ground, the faded mustard of the car second, the red mitten as the one accent.

CAMERA
One handheld operator with an 18 mm wide lens, 40 cm from the face when close, the lake stretching away behind. His hands sway, he arrives at each move a moment late, the horizon sits tilted a few degrees.

MOTION
Real 24 frames a second, normal speed throughout. No slow motion, no speed ramps, no ghosting, no duplicate hands.

PERFORMANCE
The man. The cause: he heard her voice on the telephone last night and now the car is here, exactly as she said, and somebody is dead. How he hides it: he behaves like a curious local who has wandered out to look. Where it shows: when he sees the mitten he checks that no officer is looking before he bends for it, and he keeps his hand flat on his pocket afterwards.
The sergeant. Calm, patient, almost kind, a man who has never needed to raise his voice. He does not see the mitten and suspects nothing yet. Spoken English, low.

SHOTS
Shot 1, 0-4 s. Wide, very low on the ice, from where the man will stop. Far out on the lake the mustard car with its door open, the grey blanket on the ice in front of it, three officers working around it, the blue lamp turning on the police car behind. Wind drags loose snow across the frame.
Shot 2, 4-7.5 s. Walking backwards ahead of the man, close. He crosses the ice from the shore, collar up, breath smoking, eyes fixed past the camera. He slows and stops.
Shot 3, 7.5-10.5 s. His view from thirty paces. An officer crouched beside the blanket, the one boot showing. Another raises the camera at the car and the flash pops white. The sergeant stands with his back to us.
Shot 4, 10.5-13.5 s. Close on the man, standing still. His eyes drop from the scene to the snow near his own feet and stay there. Something is there.
Shot 5, 13.5-16.5 s. Detail, low on the ice near his boots, the police scene small and out of focus far behind. A bright red wool mitten frozen flat to the ice, half under blown snow, untouched, with no footprints around it but his own.
Shot 6, 16.5-20 s. Close on him. He glances up at the officers: nobody is looking his way. He crouches as if to fix his bootlace, peels the mitten off the ice with his bare hand and pushes it deep into his jacket pocket.
Shot 7, 20-22.5 s. Wide, low, past the crouched man's shoulder. Far off by the car the sergeant turns his head, notices him for the first time, and starts walking across the ice toward him, boots crunching.
Shot 8, 22.5-27.5 s. Close-up on the sergeant from below, arrived and standing over him, the rose horizon and the blue lamp behind his fur hat. He looks down and says, mildly: "Go home. There is nothing here for the radio."
Shot 9, 27.5-30 s. Close-up on the man, rising to his feet, one hand flat over his jacket pocket. He says nothing. One small nod. He turns away toward the shore. Hold.

SOUND
In order: wind across open ice, boots squeaking on dry snow, the man's breath, far-off low voices of the officers too faint to make out, the click and whine of a camera flash, the small crack of wool peeling off ice, heavier boots approaching across the snow, the sergeant's one line, wind. One clear voice only: the sergeant.

RULES
Nobody looks into the lens. No text on screen, no subtitles, no readable number plates, badges or lettering. One red mitten only, and only the man ever sees or touches it. The man never goes near the car or the blanket. The person under the blanket stays fully covered: no face, no blood. Every object is moved by a visible hand. Faces, hair and clothes stay the same in every shot. Light rule for every shot: the camera is on the dark side, the rose horizon is behind the people. No music.
~~~

## Scene 3. The tape

The sergeant questions me at the police office. The quality of the dialogue and the micro expressions in this scene is so impressive.

The take in the film (Muse Video 2, 22 s, 720p, 22 credits)

@image1 is me as the radio host, @image2 is my character sheet, @image3 is the police sergeant and @image4 is the police office.



~~~text
A multi-shot scene of four shots from a live action feature film, 22 seconds, 21:9, joined by hard cuts. A small-town police sergeant questions the night radio host across a desk. The host has just admitted that the woman telephoned his programme. The scene begins on the sergeant's first line and ends on the sergeant's face. Polite, slow and threatening. Not a trailer, not a music video: no music at any point.

LOOK
Live action on 35 mm film. A small town in northern Finland, December 1989, the weeks when the sun does not rise. Visible living grain, soft orange halation around lamps, deep green-black shadows that keep their texture, the picture a little dark. Real worn places, real tired skin.

REFERENCES
<<<image_1>>> and <<<image_2>>> are the same man, the radio host. <<<image_1>>> is how he looks in this film: take his face, hair, stubble and every piece of clothing from it. <<<image_2>>> is a second look at his face and build only: ignore its clothes.
<<<image_3>>> is the police sergeant: take his face, moustache and clothes from it. He is bare-headed and his grey fur hat lies on the desk. Ignore the grey background and the three-panel layout of all the sheets.
<<<image_4>>> is the police office: use it for materials, colours, light and layout, never as a flat backdrop.

GEOMETRY
The sergeant sits behind the desk on the left of the frame and faces right. The radio host sits on the wooden visitor's chair on the right and faces left. The desk lamp stands on the desk between them. The window with the blinds is behind the desk. This never flips.

LIGHT
Only what is in the room: the green-shaded desk lamp, the cold green-white corridor light through the frosted door, the orange street lamp through the blinds. In every shot the desk lamp is between or behind the men and the camera stands on the dark side of the face, so the near cheek is in shadow and a thin warm line runs along the far cheek and the jaw. No light from the camera side, no fill on the front of the face.

COLOUR
Dull green and black as the ground, the warm pool of the lamp second, the orange bars of the window as the one accent.

CAMERA
Locked frames and very slow push-ins on 50 mm and 85 mm lenses, shallow focus, from the dark part of the room. Each man is shot in close-up past the dark shoulder of the other. There is no wide shot of the room at any point. No handheld, no floating.

MOTION
Real 24 frames a second, 180 degree shutter, normal speed throughout. No slow motion, no speed ramps, no ghosting, no duplicate hands.

PERFORMANCE
The sergeant. The cause: he has just learned that there may be a recording of her voice, and he wants it. He hides nothing: mild, patient, leaning back in his chair, working it out aloud as if it were good news. On his last line he is almost amused, and then the amusement drains away and he simply waits. He never blinks first.
The radio host. The cause: he has the tape, and her mitten is in his pocket. How he hides it: one short answer and a still face. Where it leaks: the answer comes a beat too late, and his hand presses flat on his jacket pocket.
Each line is spoken in the speaker's own close-up, lips moving with the words. Low voices, spoken English.

SHOTS
Shot 1, 0-8 s. Close-up on the sergeant past the radio host's dark shoulder, slow push in. The scene opens with him already speaking. He says, mildly, thinking it through: "So you're telling me she called you during the program? That means you have the recording?"
Shot 2, 8-10.5 s. Detail below the edge of the desk. The radio host's hand lies pressed flat over his jacket pocket. The fingers tighten once.
Shot 3, 10.5-15.5 s. Close-up on the radio host past the sergeant's dark shoulder, slow push in. A pause that lasts too long. His eyes go down to the desk, then back up. He says, flat and quiet: "The machine was off."
Shot 4, 15.5-22 s. Close-up on the sergeant, tighter than before. He looks at the man for a long moment, the beginning of a smile under his moustache, and says, softly: "Do you really expect me to believe that?" He does not look away. The smile fades. He waits for an answer that does not come. Hold on his face to the end.

SOUND
In order: a tube humming in the corridor, a radiator ticking, the sergeant's first line, a chair creaking once, a long silence, the radio host's one line, a longer silence, the sergeant's last line, then only the radiator. Two voices only, three lines.

RULES
Nobody looks into the lens. No text on screen, no subtitles, nothing readable on the map or the folders. No badges or lettering on the uniform. No wide shot: the scene ends on the sergeant's close-up. 1989: no mobile phones, no flat screens. The sergeant is always on the left and the radio host on the right. Faces, hair and clothes stay the same in every shot. Light rule for every shot: the camera is in the dark, the lamp is between or behind the men. No music.
~~~

## Scene 4. The crash

The night of the accident. The sergeant chases her across the frozen lake and rams her car from behind, which makes her hit a man walking on the ice. She flees in sheer terror.

Both takes of this roll are in the film (Muse Video 2, 30 s, 720p, 30 credits a take)

@image1 is the caller, @image2 is the police sergeant and @image3 is the frozen lake with the car.

Take 1

~~~text
A multi-shot scene of ten shots from a live action feature film, 30 seconds, 21:9, joined by hard cuts. On a snowy night a woman drives along a road ploughed across a frozen lake while a dark car chases her. The dark car rams her from behind. Her car is thrown forward out of control and hits a man walking on the ice. She gets out, sees what has happened, sees the driver of the other car step out, and runs away into the dark in sheer terror. No one speaks. Not a trailer, not a music video: no music at any point.

LOOK
Live action on 35 mm film. A small town in northern Finland, December 1989, the weeks when the sun does not rise. Visible living grain, soft halation around headlights, deep blue-black shadows that keep their texture, the picture dark. Heavy snow falls through every beam of light. Real cold: breath smokes.

REFERENCES
<<<image_1>>> is the woman: take her face, ash-blonde hair with the short crooked fringe, green duffel coat, cream scarf and bright red wool mittens from it.
<<<image_2>>> is the police sergeant, the driver of the dark car: take his face, grey moustache, navy parka and grey fur hat from it. He wears the fur hat. Ignore the grey background and the three-panel layout of both sheets.
<<<image_3>>> shows her car and the lake: the faded mustard saloon and the frozen lake with the forest shoreline. Use it for the car and the place only. This scene happens at night in falling snow, so ignore the daylight in the picture.

CAST AND VEHICLES
The woman drives the mustard car and is alone in it. The sergeant drives a large dark saloon with black windows and is alone in it. The third person is an ice fisherman: an old man in a heavy grey coat and a cap with ear flaps, walking along the ice road pulling a small wooden sledge, with a lit paraffin lantern in his hand. No lettering or badges can be read on any car.

GEOMETRY
The ice road is a straight white lane ploughed across the lake, marked by thin poles, with low snowbanks on both sides. Both cars travel in the same direction. The mustard car is in front. The dark car is always behind it, never beside it and never in front. The fisherman is far ahead on the road, walking in the same direction with his back to the cars. After the impact the order along the road is: the dark car, then the mustard car, then the man lying on the ice in the mustard car's headlights. When the woman runs, she runs off the road to the side, into the dark, away from all of it.

LIGHT
Only what is there: the two pairs of headlights, red tail lights on snow, the weak green glow of her dashboard, the small warm flame of the lantern. Everything else is black. Faces are lit from behind or from the side by headlights, and the camera is on the dark side.

COLOUR
Black and blue-white snow as the ground, headlight white second, the red of her mittens as the one accent.

CAMERA
One handheld operator on a 21 mm lens, inside the cars and low on the ice, shaken by the cars. Shots 7 and 10 are locked and still.

MOTION
Real 24 frames a second, 180 degree shutter, real speed. Cars have weight and there is no grip: on ice a car that is hit keeps sliding and cannot stop. No slow motion, no speed ramps, no ghosting, no morphing cars.

PERFORMANCE
The woman. The cause: she is being hunted, and then in one second she has hit a man. She cannot hide anything. Panic first, then a frozen moment of disbelief with both mittens over her mouth, then pure flight.
The sergeant. He does it on purpose and without hurry. When he steps out he is calm, a heavy black shape, and he does not chase her.

SHOTS
Shot 1, 0-3 s. From the back seat of her car. Her red mittens tight on the steering wheel, the ice road and the poles in her headlights, snow streaming at the windscreen. The cabin floods white from behind.
Shot 2, 3-5.5 s. Close on her rear-view mirror. Her wide eyes, lit white. The headlights behind fill the mirror completely.
Shot 3, 5.5-8 s. Low on the ice beside the road. The dark car's front bumper slams into the back of the mustard car. A tail lamp bursts. The mustard car lurches forward and its tail swings out.
Shot 4, 8-10.5 s. Inside her car, close on her from the passenger seat. She is thrown back in her seat, fighting the wheel, the car sliding sideways, both feet on the brake.
Shot 5, 10.5-13 s. Through her windscreen. In the sliding headlights, close ahead, an old man pulling a sledge turns round, lantern raised, one arm coming up.
Shot 6, 13-15 s. Close-up on her face. She screams. A heavy thud shakes the car. The car stops. The impact itself is not shown.
Shot 7, 15-18.5 s. Wide, low and still, from the snowbank. Two cars stopped on the ice road in falling snow. In the mustard car's headlights a dark shape lies still on the ice beside an overturned sledge. The lantern lies on its side, still burning. Nothing moves.
Shot 8, 18.5-22 s. Close on her, standing beside her open door, both red mittens pressed over her mouth, breath tearing out between them. Behind her, out of focus, the door of the dark car opens.
Shot 9, 22-25 s. Past her shoulder. The heavy man in the fur hat steps out into his own headlights, a black shape. He looks at the body on the ice, then slowly turns his head toward her.
Shot 10, 25-30 s. Wide and still, from far out on the dark ice. She turns and runs off the road into the darkness, straight toward the camera, slips on bare ice and falls on both hands, gets up and runs on past the lens. One red mitten stays behind on the snow. Far behind it, the two cars, and the black shape of the man standing in the headlights, not following. Hold on the mitten.

SOUND
In order: her engine straining, wipers, her fast breathing, a heavier engine closing, the crunch of metal on metal and breaking glass, tyres hissing uselessly on ice, her scream, one heavy thud, then sudden quiet: an engine ticking, wind, falling snow. A car door opening. Her breath through wool. Slow heavy boots on snow. Then her running feet, a fall, and her feet again, fading. No words.

RULES
Nobody looks into the lens. No text on screen, no subtitles, no readable number plates or badges. The impact with the man is never shown and there is no blood: he is only a dark shape lying still. Two cars only, and the dark car is always behind the mustard car. The sergeant never runs and never touches her. Faces, hair and clothes stay the same in every shot. One red mitten is left on the ice, the other stays on her hand. No music.
~~~

## Scene 5. The ending

Back at the radio station with the sergeant. My wife calls my mobile phone and tells me it was the sergeant who ran into her car, and he comes out of the dark behind me.

With the brick phone as a prop reference. Both takes of this roll are in the film (Muse Video 2, 30 s, 720p, 30 credits a take)

@image1 is me as the radio host, @image2 is the police sergeant, @image3 is the caller, @image4 is the radio booth and @image5 is the brick phone.

Take 1

~~~text
A multi-shot scene of seven shots from a live action feature film, 30 seconds, 21:9, joined by hard cuts. Night in a small radio station. A police sergeant walks the radio host into his booth to hand over a tape. The host's mobile telephone rings: it is his wife. He steps out into the dark outer room to take it. She tells him the sergeant is the one who ran into her car. The sergeant, who has heard, comes out of the dark behind him and knocks him down from behind. Not a trailer, not a music video: no music at any point.

LOOK
Live action on 35 mm film. A small town in northern Finland, December 1989, the weeks when the sun does not rise. Visible living grain, soft orange halation around lamps, deep blacks that keep their texture, the picture dark. Real worn places, real tired skin.

REFERENCES
<<<image_1>>> is the radio host, the husband: take his face, hair, stubble, build and every piece of clothing from it. He wears a plain gold wedding ring.
<<<image_2>>> is the police sergeant: take his face, grey moustache and navy parka from it. Indoors he is bare-headed and holds his grey fur hat in one hand.
<<<image_3>>> is the host's wife: take her face, her ash-blonde hair with the short crooked fringe, the green duffel coat and the cream scarf from it. Snow in her hair, tears on her face, her nose red with cold.
Ignore the grey background and the three-panel layout of the three character sheets.
<<<image_4>>> is the radio booth: use it for materials, colours, light and layout, never as a flat backdrop.
<<<image_5>>> is the host's mobile telephone, shown from three sides: a tall, heavy, one-piece charcoal grey handset with a thick black rubber antenna, a small green display and pale grey rubber buttons. Use it exactly, at that size: it is as long as his forearm from wrist to elbow and fills his hand. It is one solid piece. It never folds, it has no flap and no hinge. Ignore the grey background of the sheet.

WHO SPEAKS
Three lines are spoken by the host and two by his wife. The sergeant speaks exactly once, in shot 1, and after that he never speaks again: in every later shot his mouth stays closed and he makes no sound. Nobody says the wife's name.

GEOMETRY
The booth is the small lit room with the desk, the microphone and the reel-to-reel tape machine. A door leads from the booth into the outer room, which is dark and empty, and the soundproof window between the two rooms lets the booth's lamp light fall into the outer room. When the host takes the call he stands in the dark outer room with his back to the booth window and the booth door. The sergeant stays behind in the booth, visible through the glass, and later comes through the booth door behind the host's back. The host never turns round. The wife is somewhere else entirely: inside a roadside telephone box at night, snow on its glass, darkness outside.

LIGHT
Booth: the small brass desk lamp, the two amber needle meters, the red lamp above the window. Outer room: only the lamp light spilling through the soundproof window behind the host, and the faint green glow of the telephone display on his cheek. Telephone box: one weak bulb overhead. In every shot the light is beside or behind the person and the camera is on the dark side of the face. No light from the camera side.

COLOUR
Dark brown wood and black as the ground, lamp amber second, the red lamp and the small green telephone display as accents.

CAMERA
Locked frames and very slow push-ins on 35 mm and 50 mm lenses, shallow focus. Shot 1 is a wide on a 24 mm lens. The wife's shot is handheld and very close. The last shot is on the floor.

MOTION
Real 24 frames a second, 180 degree shutter, normal speed throughout. No slow motion, no speed ramps, no ghosting, no duplicate hands.

PERFORMANCE
The sergeant. Mild, patient, almost friendly on his one line. Afterwards silent. When he hears what is said on the telephone his face empties. He moves without hurry and without a sound.
The host. Tense and careful in front of the sergeant. On the telephone he whispers, turned away, desperate to know where his wife is. When she tells him, he goes completely still.
The wife. Acted with her whole face, on screen. She is crying, out of breath and shaking, but determined: she has only seconds and she must get the words out. Her voice is raw and human, never flat and never calm: fast, breaking, pushing through her tears.
Each line is spoken in the speaker's own shot, lips moving exactly with the words. Spoken English. The wife calls her husband Thomas.

SHOTS
Shot 1, 0-5.5 s. Wide, locked, from the far corner of the booth, the whole small room in frame. The door opens and the two men walk in from the dark outer room: the host first, reaching to switch on the brass desk lamp, the big sergeant behind him, filling the doorway, fur hat in his hand. The sergeant looks at the tape machine and says, mildly: "Show me the machine that was off." This is the only time he speaks.
Shot 2, 5.5-9.5 s. Close on the host beside the tape machine. A thin electronic trill sounds from his jacket. He pulls out the heavy grey telephone from <<<image_5>>>, its black antenna sticking up, presses a button with his thumb, and the small display glows green on his face. He says, quietly: "I have to take this." He goes out through the booth door.
Shot 3, 9.5-12.5 s. The dark outer room. Close-up on the host with the big telephone held to his ear, his back to the lit soundproof window. Through the glass behind him, soft and out of focus, the sergeant stands in the booth watching, mouth closed. The host whispers: "Where are you?"
Shot 4, 12.5-20.5 s. The telephone box, handheld, very close on the wife, the receiver gripped in both hands, snow on the glass behind her. She says, fast, crying, forcing the words out: "There's no time. I need you to know. It was the sergeant. He ran into me. It's all his fault."
Shot 5, 20.5-23.5 s. The outer room, tight close-up on the host. He goes still. He whispers: "The sergeant?" Behind him, through the glass, the booth is now empty.
Shot 6, 23.5-26.5 s. Wider, from in front of the host, the dark booth doorway behind him. The big shape of the sergeant comes out of the darkness behind his shoulder without a sound, face blank, mouth closed, and raises a long heavy black torch. The host does not see him. Cut before the blow lands.
Shot 7, 26.5-30 s. On the floor, locked, very low. A dull blow is heard. The heavy grey telephone drops into frame, hits the floor and slides toward the lens, its display glowing green. Behind it, out of focus, the host falls to the floor and lies still. From the telephone, small and tinny, the wife's voice: "Thomas? Thomas!" A pair of heavy boots steps slowly into frame beside it. Hold.

SOUND
In order: a door, two pairs of footsteps, the click of the lamp switch, booth hum, the sergeant's one line, a thin electronic telephone trill, a button click, the host's low voice, the door, the silence of the dark room, his whisper, then her voice full and close and human with her crying breath and wind against the glass, his whisper again, a floorboard, a soft rush of cloth, one dull blow, the telephone clattering on the floor, a body falling, her small voice calling his name from the telephone, slow boots. The sergeant is heard only on his first line.

RULES
Nobody looks into the lens. No text on screen, no subtitles, nothing readable on any sign, label, lamp box or telephone display. The sergeant says one line in shot 1 and nothing else. Nobody says the name of the wife. The telephone is the one-piece handset from <<<image_5>>> in every shot, never a flip phone, never a modern phone. No blood, and the blow itself is never shown on screen. The host never sees the sergeant behind him. Every object is moved by a visible hand. Faces, hair and clothes stay the same in every shot. Her voice must sound like a living, terrified, crying woman, never robotic, flat or calm. No music.
~~~

## Try it yourself

Let me know how it goes in the comments on the video. I read every one of them!

My Skool community is also FREE to join: https://www.skool.com/thomas-skool-community-6132/about

<https://www.skool.com/thomas-skool-community-6132/about>



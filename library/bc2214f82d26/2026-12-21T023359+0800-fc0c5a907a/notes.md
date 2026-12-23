# How to Save AI Credits on Animation

[在线原文](https://higgsfield.ai/@higgsfield.studio/blogs/how-to-save-ai-credits-on-animation) · [归档正文](article.md) · [结构化数据](cases.json)

以下时间轴、动作和运镜来自提示词。标签由关键词辅助提取，未做逐帧鉴定。参数来自 Recreate 链接，未提供的参考图或种子均为未知。

[采集核对记录、展示版本与正文候选](check.md)

中文研读待补充。

## 01 · Character sheet 1: the gunner

[提示词](prompts/01.txt) · soul-v2 · 16:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

The gunner is the character who shoots at the monster during the chase. The first request sets her palette and silhouette: an orange jacket over a white bodysuit, yellow goggles and blue mechanical arms. She holds two pistols pointed down, which makes her role clear from the silhouette alone.

Request to Claude:

Write a SOUL 2.0 prompt for a young adult cyborg gunner who looks calm and unfazed.

Give her curly black hair, yellow goggles, a fitted orange leather jacket, a white bodysuit, black fishnets, orange leg warmers and white sneakers. Add blue mechanical forearms and hands. Mix bold 2000s pop styling with futuristic details.

She stands relaxed, holding two pistols pointed down. Full-body front view on white, with painted shading and sharper highlights on the leather and metal.

Soul 2.0 prompt:

## 02 · Character sheet 1: the gunner

[提示词](prompts/02.txt) · soul-v2 · 16:9 · 链接时长 未知 秒 · 页面 First result: the orange-and-white design · 分辨率 未知

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_142006_21eca8f4-29d4-4d05-8da8-16b43e35272d.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_142006_f6b6f039-723d-4102-a40a-c4a20a58a9ac.png>)

The gunner is the character who shoots at the monster during the chase. The first request sets her palette and silhouette: an orange jacket over a white bodysuit, yellow goggles and blue mechanical arms. She holds two pistols pointed down, which makes her role clear from the silhouette alone.

Request to Claude:

Write a SOUL 2.0 prompt for a young adult cyborg gunner who looks calm and unfazed.

Give her curly black hair, yellow goggles, a fitted orange leather jacket, a white bodysuit, black fishnets, orange leg warmers and white sneakers. Add blue mechanical forearms and hands. Mix bold 2000s pop styling with futuristic details.

She stands relaxed, holding two pistols pointed down. Full-body front view on white, with painted shading and sharper highlights on the leather and metal.

Soul 2.0 prompt:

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

## 03 · Character sheet 1: the gunner

[提示词](prompts/03.txt) · soul-v2 · 16:9 · 链接时长 未知 秒 · 页面 Second result: a character sheet with front, back and portrait views · 分辨率 未知

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_142222_394ae1c8-96e4-4d48-8ee1-d560d69fab8d.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_142222_b5bd76da-3636-49ff-9e42-4451b94e88cb.png>)

The gunner is the character who shoots at the monster during the chase. The first request sets her palette and silhouette: an orange jacket over a white bodysuit, yellow goggles and blue mechanical arms. She holds two pistols pointed down, which makes her role clear from the silhouette alone.

Request to Claude:

Write a SOUL 2.0 prompt for a young adult cyborg gunner who looks calm and unfazed.

Give her curly black hair, yellow goggles, a fitted orange leather jacket, a white bodysuit, black fishnets, orange leg warmers and white sneakers. Add blue mechanical forearms and hands. Mix bold 2000s pop styling with futuristic details.

She stands relaxed, holding two pistols pointed down. Full-body front view on white, with painted shading and sharper highlights on the leather and metal.

Soul 2.0 prompt:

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

- Works: the mechanical arms and face implants are clearly visible, and the sheet is clean.
- To fix: the art style differs between the two sheets.
- To fix: the leg warmers differ between the front and back views.

The third request changes only the body proportions and tells Claude to keep every other description unchanged. Changing one thing per revision protects the parts of the design that already work.

Request to Claude:

Update the SOUL 2.0 prompt for the combined design. Keep the descriptions of her face, hair, goggles, costume and mechanical arms unchanged. Only the proportions change.

Make her head smaller and her shoulders narrower, with a short torso and a thin waist set high on the body. Make the hips much wider and taper the legs down to tiny feet. Scale up the mechanical hands so they hang to the middle of her thighs.

Match the new proportions in the front and back views, and keep the painted finish.

Soul 2.0 prompt:

## 04 · Character sheet 2: the driver

[提示词](prompts/04.txt) · soul-v2 · 16:9 · 链接时长 未知 秒 · 页面 First result: too many colors and small details · 分辨率 未知

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_160455_af67ee33-f1bf-409d-818e-b590511c4483.png>)

The driver is the second character in the car. The first request describes a sporty 1980s look: a cropped blue jacket, mismatched red and yellow legwear, a beaded belt and a small music player.

Request to Claude:

Write a SOUL 2.0 prompt for a new character.

She’s a young adult driver in an animated chase: slim and athletic, with a short brown bob with bangs, a cropped blue sports jacket with a white collar, white shorts with a little overskirt and silver sneakers. Give her mismatched red and yellow legwear, a red beaded belt, a small music player at her hip and red wired earphones.

Use a hand-painted look with broad color planes, visible brushstrokes in the hair and clothes and softer shading on the face.

Show a full-body front view, a back view and a larger portrait on a white background.

The overall look works, but the design has too many colors and small details competing for attention. The second request limits the palette to red and white and removes some of the details.

Request to Claude:

Update the SOUL 2.0 prompt for the driver.

Give her a short bob, a red sports jacket with white stripes, a white polka-dot skirt, white knee-high socks and big red headphones. Add a small music player, a simple belt and fewer small details.

Keep the palette mostly red and white. Use a painted style, with front and back views and a larger portrait on white.

Soul 2.0 prompt:

## 05 · The monster: silhouette first, color second

[提示词](prompts/05.txt) · soul-v2 · 16:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

The monster has to look heavy enough to push a car aside, so the request asks for a low, crouched body, huge arms and a small head. The first version is kept gray, so the options can be compared by shape alone.

Request to Claude:

Write a SOUL 2.0 prompt for a monster in our chase.

Give it a heavy, crouched body, huge arms, short legs and a small head pressed down between the shoulders, with its weight low to the ground. Keep it mostly gray for now, so we can focus on the shape.

Use broad painted shadows for the big forms, with fine, slightly scratchy lines in the skin folds. Full body on a white background.

Soul 2.0 prompt:

## 06 · The monster: silhouette first, color second

[提示词](prompts/06.txt) · soul-v2 · 16:9 · 链接时长 未知 秒 · 页面 First result: gray options compared by shape · 分辨率 未知

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_154446_f2e899da-50bc-45dc-a3a6-7d8ec8c09ec3.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_154446_a546e446-1e42-4b66-aa3d-4cc8a1a023f7.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_154451_8d3d4716-9d18-4f98-9201-e3e5bac8d608.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_154451_3236807a-85fd-46e4-bb05-cb08defce5d0.png>)

The monster has to look heavy enough to push a car aside, so the request asks for a low, crouched body, huge arms and a small head. The first version is kept gray, so the options can be compared by shape alone.

Request to Claude:

Write a SOUL 2.0 prompt for a monster in our chase.

Give it a heavy, crouched body, huge arms, short legs and a small head pressed down between the shoulders, with its weight low to the ground. Keep it mostly gray for now, so we can focus on the shape.

Use broad painted shadows for the big forms, with fine, slightly scratchy lines in the skin folds. Full body on a white background.

Soul 2.0 prompt:

All the options look heavy, but none is distinctive: they resemble a cross between a gorilla and a toad. More gray variations would not fix that, so the second request changes the design in two ways:

- Asymmetry: one enormous arm with a claw and one thin, bony arm. An asymmetrical silhouette is easier to recognize, even when the monster is on screen for only a few frames.
- Color: an orange claw, blue legs and a pale skull. Distinct color areas make the monster easier to follow in fast motion.

Request to Claude:

Update the SOUL 2.0 prompt for the monster.

Keep the heavy, crouched posture, broad shoulders, short legs, small head and painted texture.

Break the symmetry: one enormous, fleshy orange arm with a big claw, and one thin, bony arm. Make the head a pale, skull-like shape and add glossy blue and teal growths with dark spikes across the back. Give it blue patterns on the legs.

Replace the gray with orange, blue, teal and bone-white, and keep the silhouette easy to read.

Soul 2.0 prompt:

## 07 · The city: a background for the chase

[提示词](prompts/07.txt) · soul-v2 · 16:9 · 链接时长 未知 秒 · 页面 First result: layout options · 分辨率 未知

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_160205_bd2cd4d4-ebd4-4aa7-add1-1090c26269b4.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_160205_cc6c284b-1942-45ff-963a-e270e422ceed.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_160147_d0266e19-74de-4627-8a36-9a49886419e9.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_155738_2a7061b7-3701-4cf5-ba4d-e87621c53853.png>)

The city is inspired by Tokyo: bright signs on white buildings, pink trees on the rooftops and balloons in the sky. The first request asks for a wide view from above, because in a chase the viewer needs to understand how the streets connect.

Request to Claude:

Write a SOUL 2.0 prompt for city concepts for our animated chase, in 16:9.

It’s a Tokyo-inspired street with white buildings covered in big, colorful signs, pink cherry trees on the rooftops, and balloons floating against a deep blue sky. Add crosswalks, small cars and tiny people for scale.

Use a hand-painted animation-background style, with broad color shapes, simple architecture and visible brush texture. Warm sunlight on the buildings, cool blue shadows.

Show a wide, high view looking down into the street, and try different layouts in the same style.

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

## 08 · The car: a color that stands out

[提示词](prompts/08.txt) · soul-v2 · 16:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

The car has to be easy to find in every shot. The characters, the monster and the city already use orange, red, blue and pink, so the car is lime green, a color that none of the other assets use. The 1970s coupe shape matches the retro styling of the characters.

Request to Claude:

Write a SOUL 2.0 prompt for a car concept for our chase, in 16:9.

It’s a lime-green 1970s two-door coupe with a long hood, a sloping fastback roof, chrome bumpers and window trim, silver wheels and a beige interior.

Use a painted automotive concept style, with solid volume, long painted reflections along the body and crisp highlights on the chrome.

Show the whole car in a front three-quarter view, in a simple white hall with soft daylight.

Soul 2.0 prompt:

## 09 · The car: a color that stands out

[提示词](prompts/09.txt) · soul-v2 · 16:9 · 链接时长 未知 秒 · 页面 First result: an ordinary coupe in a white hall · 分辨率 未知

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_143011_4dedf1ce-acfe-40ab-8f9d-f247d152db5a.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_143011_118444df-ba3a-4ef6-be87-0058752d9b00.png>)

[IMG](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261124_143011_72297b56-206a-4d92-bb53-ebc016cd37fc.png>)

The car has to be easy to find in every shot. The characters, the monster and the city already use orange, red, blue and pink, so the car is lime green, a color that none of the other assets use. The 1970s coupe shape matches the retro styling of the characters.

Request to Claude:

Write a SOUL 2.0 prompt for a car concept for our chase, in 16:9.

It’s a lime-green 1970s two-door coupe with a long hood, a sloping fastback roof, chrome bumpers and window trim, silver wheels and a beige interior.

Use a painted automotive concept style, with solid volume, long painted reflections along the body and crisp highlights on the chrome.

Show the whole car in a front three-quarter view, in a simple white hall with soft daylight.

Soul 2.0 prompt:

The color and the era are right, but the car looks like an ordinary coupe rather than a muscle car, and the blue-tinted windows make it look like a toy. The second request:

- makes the body lower and the front end more aggressive
- replaces the hall with a plain white background, where the shape is easier to judge
- adds a black hood stripe to one option only, to compare the car with and without it

Request to Claude:

Keep the lime green, the chrome, the fastback roof, the beige interior, the same angle and the painted style.

Make it lower and more muscular, with a raised center on the hood, a black grille and four round headlights. Make the windows clear instead of blue, and put the car on a plain white background.

Try a few different grille widths, and add a black hood stripe to just one option, so we can compare. Show me four options.

Soul 2.0 prompt:

## 10 · Generate the first half in Seedance 2.5 Draft Mode

[提示词](prompts/10.txt) · seedance_2_5 · 21:9 · 链接时长 30 秒 · 页面 ACTIVE REFERENCES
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

<engine roar> <tyre squeal> <bazooka shot> <rocket whoosh> <explosion> <monster roar> Dialogue and sound effects only, every line spoken in American English; the soundtrack stays clean of music and the frame stays clean of subtitles. · 分辨率 480p

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/50ac7203-4b8b-4a29-9733-2bdee4458f94.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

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

## 11 · Generate the second half in Draft Mode

[提示词](prompts/11.txt) · seedance_2_5 · 21:9 · 链接时长 29 秒 · 页面 ACTIVE REFERENCES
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

<engine roar> <concrete impacts> <metal tearing> <tyre squeal> <bazooka shot> <explosion> <monster roar> Dialogue and sound effects only, the line spoken in American English; the soundtrack stays clean of music and the frame stays clean of subtitles. · 分辨率 480p

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/50ac7203-4b8b-4a29-9733-2bdee4458f94.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

In the second half of the scene, the monster runs along the buildings, jumps across the street and tears the roof off the car. The gunner climbs onto the hood and fires into its open mouth.

Request to Claude:

Write a 29-second Seedance 2.5 prompt using the Blender previs and the same five images. Preserve the painted designs and follow the previs for action, camera, timing and cuts.

Keep the roof off after the monster tears it away. The driver stays left and says, "I’ve got a plan. One shot." The gunner climbs from the right seat onto the hood and jumps as the car brakes.

Only the final side shot is slow motion: the airborne gunner fires into the monster’s open mouth. No earlier rocket fire.

English dialogue and sound effects, no music or subtitles.

The references and settings stay the same. The duration is 29 seconds.

Seedance 2.5 prompt:

提示词共 1 个时间段，止于 6.3 秒。

- **0–6.3s**　甩动 / 俯视线索　the car has its roof, as in <<<image_2>>>.
6.3s to the end: the same car is an open-top car. The roof panel, the rear window and the side-window frames are torn away; the windshield in its frame stays; short jagged pillar stubs stand behind the doors. From every angle, near or far, the tan seats and the heads and shoulders of both girls show above the doors against the street and the sky, their hair whipping in the wind. The torn-off roof stays behind on the road and is out of the video for good.

## 12 · The same scene in HappyWan

[提示词](prompts/12.txt) · happy_wan · 画幅未知 · 链接时长 未知 秒 · 页面 upscale · 分辨率 未知

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_204308_5c4be1d5-aec2-408c-a8d4-d5514239f3c3.mp4>)

For comparison, the same previs, prompts and references were used in HappyWan. HappyWan has no Draft Mode, so the takes were generated at 480p and then upscaled to 1080p.

The first half took eight takes at 480p. The results had more errors than expected, most likely because the scene combines saturated colors, fast action and a painted style, which tends to cause morphing.

HappyWan has no built-in upscale. As a workaround, the selected 480p take is attached as a video reference with a prompt that asks for an upscale.

HappyWan prompt:

## 13 · The same scene in HappyWan

[提示词](prompts/13.txt) · happy_wan · 画幅未知 · 链接时长 未知 秒 · 页面 Upscale <<<video_1>>> one to one. Every frame keeps exactly the same content, timing and motion · 分辨率 未知

[VIDEO](<https://d8j0ntlcm91z4.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/hf_20261210_204308_5c4be1d5-aec2-408c-a8d4-d5514239f3c3.mp4>)

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KgixoOyNG7YwIiIjoWhY7UZdb6/3c4474f7-53d1-4685-b934-e1653bd2776f.mp4>)

For comparison, the same previs, prompts and references were used in HappyWan. HappyWan has no Draft Mode, so the takes were generated at 480p and then upscaled to 1080p.

The first half took eight takes at 480p. The results had more errors than expected, most likely because the scene combines saturated colors, fast action and a painted style, which tends to cause morphing.

HappyWan has no built-in upscale. As a workaround, the selected 480p take is attached as a video reference with a prompt that asks for an upscale.

HappyWan prompt:

With a one-word prompt, the result differs from the source video and contains new details. The second prompt states what has to stay the same.

HappyWan prompt:
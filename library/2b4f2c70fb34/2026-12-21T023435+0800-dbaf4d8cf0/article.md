# MOVING DAY: How I Made a 45-Second Anime in One Generation with Anime Studio (Every Prompt)

https://higgsfield.ai/@brunobenetti/blogs/moving-day-anime-studio-45-second-anime-every-prompt

Everyone on my feed is posting AI anime and making it look easy. So I tested it: can you make a real anime scene in under two hours without burning all your credits? This is the full breakdown, with every prompt, of a 45-second action comedy made in one generation with Higgsfield Anime Studio, written with Claude and run through the Higgsfield MCP without leaving the chat.

The story: my wife Mari, our dog Belinha and I are moving into a new apartment. Every floor of the building has a boss. The first one is the neighbor.

More on my channel: YouTube @br_benetti

<https://www.youtube.com/@br_benetti>



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_38IjtwBWxYBKs4QZ4LE37CMromI/49bdab25-78f9-4c54-853b-7b38f9c9a1f8.mp4>)

## The pipeline in one picture

- Close the story before opening any generator.
- Lock the drawing style in words: line, shading, colour, and no 3D gradients.
- Build the cast in Anime Cast: one sheet per character, from a real photo when the character is a real person.
- Build the location.
- Write one long prompt with numbered shots and times, sound first.
- Generate 45 seconds at once: picture, music, sound effects and Japanese dialogue together.
- Generate a second version with only the idea and the presets, and compare.

👉 Want to make your own anime? Create your Higgsfield account through my link and you get a discount plus bonus credits: https://higgsfield.ai?fpr=brbenetti

<https://higgsfield.ai/?fpr=brbenetti>

## Step 0. Close the story first

The mistake is opening the generator without knowing what happens in the scene. You change your mind on every generation and every change is credit going away. My story fit in five lines before I generated anything: a calm climb with boxes and a pink orchid, the neighbor bursts out with his cat, a fast fight, Mari protects the orchid like a kung fu comedian, and the punchline: "which floor is ours?" "The tenth."

## Step 1. Lock the drawing style

Anime is not one style. If the prompt only says "anime style", the model guesses, each shot comes out a little different and it often slides into a strange 3D texture. Every prompt below ends with a drawing technique sentence that names the line, the shading and the colours, and closes with "No 3D gradients".

I used two techniques on purpose. The family is drawn light and soft. The bosses and the building are drawn with thick ink and hard shadows. The contrast is part of the joke.

## Step 2. The cast

Anime Cast turns a photo into a character sheet: front, back and a close portrait. With the cast locked, nobody changes face in the middle of 45 seconds. Each reference photo gets a focus note that tells the model what to take from it and what to ignore.

### Bruno

Style preset: Modern TV. References: my face sheet (focus: face shape, hair, proportions, ignore the shirt) and my glasses.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38IjtwBWxYBKs4QZ4LE37CMromI%2Fb08bb810-68a2-4701-9911-4bcd17a3d69d.jpg&w=1280&q=85>)

~~~text
Anime character sheet of Bruno, a friendly 38-year-old Brazilian man on moving day: front full body, back full body and a 3/4 close portrait. Dark curly hair, clean-shaven, bright light blue eyes behind thin transparent rectangular glasses with light yellow lenses, medium build, never slimmed. New outfit: a light blue denim shirt with rolled sleeves open over a plain white t-shirt, beige chino pants, white sneakers. Warm, easygoing smile. Drawing technique: light and soft modern TV anime, clean fine lines, gentle soft cel shading, airy bright pastel-leaning colors, soft highlights, appealing and handsome. No 3D gradients, no text on the sheet.
~~~

<https://higgsfield.ai/anime-studio?videoModel=animation_studio_video&prompt=Anime+character+sheet+of+Bruno%2C+a+friendly+38-year-old+Brazilian+man+on+moving+day%3A+front+full+body%2C+back+full+body+and+a+3%2F4+close+portrait.+Dark+curly+hair%2C+clean-shaven%2C+bright+light+blue+eyes+behind+thin+transparent+rectangular+glasses+with+light+yellow+lenses%2C+medium+build%2C+never+slimmed.+New+outfit%3A+a+light+blue+denim+shirt+with+rolled+sleeves+open+over+a+plain+white+t-shirt%2C+beige+chino+pants%2C+white+sneakers.+Warm%2C+easygoing+smile.+Drawing+technique%3A+light+and+soft+modern+TV+anime%2C+clean+fine+lines%2C+gentle+soft+cel+shading%2C+airy+bright+pastel-leaning+colors%2C+soft+highlights%2C+appealing+and+handsome.+No+3D+gradients%2C+no+text+on+the+sheet.>

### Mari

Style preset: Modern TV. Reference: a real photo of her (focus: her face exactly, ignore the clothes).



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38IjtwBWxYBKs4QZ4LE37CMromI%2F87b5c0ec-f3b2-45b5-b77c-b2d1ed0ce682.jpg&w=1280&q=85>)

~~~text
Anime character sheet of Mari, a lovely Brazilian woman in her early 30s on moving day: front full body, back full body and a 3/4 close portrait. Her face matches the reference photo, youthful and pretty, never older. Shoulder-length dark brown hair with clearly visible blonde highlights in a loose low ponytail with a scrunchie, warm open smile. New outfit: a white t-shirt with a small red heart print, high-waisted light-wash jeans, a pastel yellow cardigan tied around her waist, white sneakers. Drawing technique: light and soft modern TV anime, clean fine lines, gentle soft cel shading, airy bright pastel-leaning colors, soft highlights. No 3D gradients, no text on the sheet.
~~~

<https://higgsfield.ai/anime-studio?videoModel=animation_studio_video&prompt=Anime+character+sheet+of+Mari%2C+a+lovely+Brazilian+woman+in+her+early+30s+on+moving+day%3A+front+full+body%2C+back+full+body+and+a+3%2F4+close+portrait.+Her+face+matches+the+reference+photo%2C+youthful+and+pretty%2C+never+older.+Shoulder-length+dark+brown+hair+with+clearly+visible+blonde+highlights+in+a+loose+low+ponytail+with+a+scrunchie%2C+warm+open+smile.+New+outfit%3A+a+white+t-shirt+with+a+small+red+heart+print%2C+high-waisted+light-wash+jeans%2C+a+pastel+yellow+cardigan+tied+around+her+waist%2C+white+sneakers.+Drawing+technique%3A+light+and+soft+modern+TV+anime%2C+clean+fine+lines%2C+gentle+soft+cel+shading%2C+airy+bright+pastel-leaning+colors%2C+soft+highlights.+No+3D+gradients%2C+no+text+on+the+sheet.>

### Belinha

Style preset: Modern TV. Reference: a photo of our dog (focus: only the colours and the breed look).



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38IjtwBWxYBKs4QZ4LE37CMromI%2Fc21cd233-d0f9-4e46-bcf3-cbcfbd057fde.jpg&w=1280&q=85>)

~~~text
Anime character sheet of Belinha, a tiny super cute fluffy dog: front full body, back full body and a 3/4 close portrait of her head. Very light caramel cream fur, soft and round, pinkish nose, mouth and inner ears, big sparkly gentle eyes, happy little smile with a tiny pink tongue, calm and sweet, never angry. A pink satin bow on top of her head and a matching tiny pink collar. Drawing technique: light and soft modern TV anime, clean fine lines, gentle soft cel shading, airy pastel colors, kawaii and adorable. No 3D gradients, no text on the sheet.
~~~

<https://higgsfield.ai/anime-studio?videoModel=animation_studio_video&prompt=Anime+character+sheet+of+Belinha%2C+a+tiny+super+cute+fluffy+dog%3A+front+full+body%2C+back+full+body+and+a+3%2F4+close+portrait+of+her+head.+Very+light+caramel+cream+fur%2C+soft+and+round%2C+pinkish+nose%2C+mouth+and+inner+ears%2C+big+sparkly+gentle+eyes%2C+happy+little+smile+with+a+tiny+pink+tongue%2C+calm+and+sweet%2C+never+angry.+A+pink+satin+bow+on+top+of+her+head+and+a+matching+tiny+pink+collar.+Drawing+technique%3A+light+and+soft+modern+TV+anime%2C+clean+fine+lines%2C+gentle+soft+cel+shading%2C+airy+pastel+colors%2C+kawaii+and+adorable.+No+3D+gradients%2C+no+text+on+the+sheet.>

### The Neighbor (boss 1)

Style preset: Shounen Action. No reference image, only the description.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38IjtwBWxYBKs4QZ4LE37CMromI%2F83f9f625-fd39-40db-ae7a-efa454ebfefa.jpg&w=1280&q=85>)

~~~text
Anime character sheet of the Neighbor boss: a grumpy retired man in his 60s, bald on top with wild white side hair, thick black eyebrows, bathrobe over a striped pajama, slippers, holding a broom like a samurai sword, furious exaggerated face with veins popping: front full body, back full body and a 3/4 close portrait. Drawing technique: energetic thick ink lines with variable weight, dense manga hatching in the shadows, bold flat two-tone cel shading, saturated pop colors, wild comedic expression. No 3D gradients, no text on the sheet.
~~~

<https://higgsfield.ai/anime-studio?videoModel=animation_studio_video&prompt=Anime+character+sheet+of+the+Neighbor+boss%3A+a+grumpy+retired+man+in+his+60s%2C+bald+on+top+with+wild+white+side+hair%2C+thick+black+eyebrows%2C+bathrobe+over+a+striped+pajama%2C+slippers%2C+holding+a+broom+like+a+samurai+sword%2C+furious+exaggerated+face+with+veins+popping%3A+front+full+body%2C+back+full+body+and+a+3%2F4+close+portrait.+Drawing+technique%3A+energetic+thick+ink+lines+with+variable+weight%2C+dense+manga+hatching+in+the+shadows%2C+bold+flat+two-tone+cel+shading%2C+saturated+pop+colors%2C+wild+comedic+expression.+No+3D+gradients%2C+no+text+on+the+sheet.>

### The Cat

Style preset: Shounen Action.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38IjtwBWxYBKs4QZ4LE37CMromI%2F7e6fd25a-469e-483a-96fa-54f72c8d1d70.jpg&w=1280&q=85>)

~~~text
Anime character sheet of the Cat boss: a huge fat orange tabby cat with a torn ear, a scar over one eye and glowing yellow eyes, sitting like a final boss, fur bristling, claws out, hissing with an exaggerated menacing face: front full body, back full body and a 3/4 close portrait of the head. Drawing technique: energetic thick ink lines with variable weight, dense manga hatching in the shadows, bold flat two-tone cel shading, saturated pop colors, wild comedic expression. No 3D gradients, no text on the sheet.
~~~

<https://higgsfield.ai/anime-studio?videoModel=animation_studio_video&prompt=Anime+character+sheet+of+the+Cat+boss%3A+a+huge+fat+orange+tabby+cat+with+a+torn+ear%2C+a+scar+over+one+eye+and+glowing+yellow+eyes%2C+sitting+like+a+final+boss%2C+fur+bristling%2C+claws+out%2C+hissing+with+an+exaggerated+menacing+face%3A+front+full+body%2C+back+full+body+and+a+3%2F4+close+portrait+of+the+head.+Drawing+technique%3A+energetic+thick+ink+lines+with+variable+weight%2C+dense+manga+hatching+in+the+shadows%2C+bold+flat+two-tone+cel+shading%2C+saturated+pop+colors%2C+wild+comedic+expression.+No+3D+gradients%2C+no+text+on+the+sheet.>

## Step 3. The location

One empty plate of the stairwell, with the things the story needs already in it: the broken elevator, the neighbor's door on the landing and the stairs going up.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38IjtwBWxYBKs4QZ4LE37CMromI%2F9c87abc4-4d93-4c95-ac27-ddea8355bb6d.jpg&w=1280&q=85>)

~~~text
Empty stairwell of an old Brazilian 6-floor apartment building, wide view looking up the narrow zigzag concrete staircase with green painted iron railings, cracked beige walls with floor numbers 1 to 6 painted on each landing, a broken elevator with half-open metal doors and an OUT OF ORDER style blank sign on the ground floor, a neighbor's wooden door with a welcome mat on the 3rd floor, potted plants, flickering fluorescent tube light, late afternoon clear-sky sunlight coming through small square windows. Drawing technique: energetic thick ink lines with variable weight, dense manga hatching in the corners, bold flat two-tone cel shading, saturated pop colors, dramatic warped fisheye perspective looking up the stairwell. No people, no text.
~~~

<https://higgsfield.ai/anime-studio?videoModel=animation_studio_video&prompt=Empty+stairwell+of+an+old+Brazilian+6-floor+apartment+building%2C+wide+view+looking+up+the+narrow+zigzag+concrete+staircase+with+green+painted+iron+railings%2C+cracked+beige+walls+with+floor+numbers+1+to+6+painted+on+each+landing%2C+a+broken+elevator+with+half-open+metal+doors+and+an+OUT+OF+ORDER+style+blank+sign+on+the+ground+floor%2C+a+neighbor%27s+wooden+door+with+a+welcome+mat+on+the+3rd+floor%2C+potted+plants%2C+flickering+fluorescent+tube+light%2C+late+afternoon+clear-sky+sunlight+coming+through+small+square+windows.+Drawing+technique%3A+energetic+thick+ink+lines+with+variable+weight%2C+dense+manga+hatching+in+the+corners%2C+bold+flat+two-tone+cel+shading%2C+saturated+pop+colors%2C+dramatic+warped+fisheye+perspective+looking+up+the+stairwell.+No+people%2C+no+text.>

## Step 4. Direction: the prompt with 12 shots

This is the version that opens the video. I wrote it like a shot list on a set: 12 shots, each with its time, its framing and one action. Three things carry the weight.

- A breath before the boss. The door slams, a shadow covers them, and the scene waits.
- A camera that moves. Low on the climb, orbiting in the fight, a fast zoom out at the end.
- A change of phase. When the boss appears the palette flips to dark and psychedelic, the sound gets heavy, and it returns to soft pastel after the hit.

The order of the prompt matters: SOUND first, then REFERENCES (one line per character), LOOK, CHARACTERS, EDITING, SHOTS and TALK. The dialogue is literal text in Japanese, in quotes, with the shot where each line is spoken.

Settings: Anime Studio video, 45 s, 1080p, 24 fps, style Modern TV, direction Fight, palette Clear Sky, language Japanese, sound on. References, in order: @image1 Bruno, @image2 Mari, @image3 Belinha, @image4 Neighbor, @image5 Cat, @image6 stairwell.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_38IjtwBWxYBKs4QZ4LE37CMromI/49bdab25-78f9-4c54-853b-7b38f9c9a1f8.mp4>)

~~~text
SOUND. Light bouncy music at the start, cut to a heavy bass drop and taiko hits when the boss appears, fast fight percussion, whooshes and impact cracks, then a comedic silence and a tiny sad trumpet at the end. Japanese dialogue.
REFERENCES. Error while loadingthe media...@Image 1 Bruno, curly dark hair, light blue eyes, thin transparent glasses with yellow lenses, light blue denim shirt over a white t-shirt, beige chinos. Error while loadingthe media...@Image 2 Mari, shoulder-length brown hair with blonde highlights in a low ponytail with a yellow scrunchie, white t-shirt with a small red heart, light jeans, yellow cardigan tied at her waist. Error while loadingthe media...@Image 3 Belinha, their tiny fluffy cream dog with a pink bow. Error while loadingthe media...@Image 4 the Neighbor, a huge fat bald old man with wild white side hair, maroon bathrobe over striped pajamas, holding a broom. Error while loadingthe media...@Image 5 the Neighbor's fat orange tabby cat with a torn ear. Error while loadingthe media...@Image 6 the stairwell of an old apartment building, green railings, broken elevator on the ground floor, a wooden door on the landing above.
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
45-second anime action comedy. Moving day: Bruno and Mari carry their things up the stairs to their new apartment and must beat the building's first boss.
LOOK. Opens soft and cute: clean fine lines, gentle pastel cel shading, warm afternoon sun. When the Neighbor appears the whole palette flips: sudden dark psychedelic colors, deep purples and acid greens, hard black shadows, thick wobbly ink, warped fisheye perspective, rubbery elastic motion, speed lines and big impact frames. After the fight it returns to soft pastel light. Hand-drawn 2D, no 3D look. Every character keeps the exact design, face, outfit and colors of their reference in every shot, drawn in one consistent line style; only the lighting and palette change in the fight.
CHARACTERS. Bruno is clumsy but brave. Mari is sweet and cute, and very protective of a small pink orchid in a white pot. Belinha is calm and adorable. No one is hurt; it is slapstick.
EDITING. Keep exactly 12 shots at these times. Fast cutting in the fight, longer holds at the start and the end.
SHOTS.
1 (0-4s) WIDE low angle from the bottom of Error while loadingthe media...@Image 6. Bruno climbs the stairs hugging a tower of three huge cardboard boxes, wobbling, legs shaking. Mari follows holding the pink orchid with both hands. Belinha trots happily beside them.
Error while loadingthe media...
2 (4-7s) MEDIUM SIDE. The top box tilts, Bruno leans and rebalances it with his chin, sweating, a comic sweat drop. Mari giggles, Belinha wags her tail.
3 (7-10s) CLOSE on the landing door. It slams open. A giant shadow covers them.
4 (10-13s) LOW HERO ANGLE. The fat Neighbor fills the doorway, broom raised like a sword, the orange cat on his shoulder hissing. The palette flips dark and psychedelic. He shouts his line.
5 (13-16s) CLOSE on Bruno. He drops the boxes, they burst open, he raises his fists, glasses flashing.
6 (16-19s) FAST TRACKING. The Neighbor swings the broom at Mari. She spins, ducks and bends backward like a kung fu comedian, the orchid held high and safe every time.
7 (19-22s) MEDIUM. Mari gently sets the orchid down in a safe corner of the landing, the pot glows softly, untouched. She cracks her knuckles with a cute determined smile.
8 (22-26s) CAMERA ORBITS the landing. Bruno blocks the broom with a flattened box like a shield, Mari slides in and sweeps the Neighbor's legs. The cat leaps at Bruno's face, Belinha barks once and the cat freezes.
9 (26-29s) IMPACT FRAME. Bruno and Mari jump and push together. The fat Neighbor flies backward through his own door. Time freezes on the hit, white flash, ink splash.
10 (29-34s) WIDE. Dust settles, the palette returns to soft pastel. The landing is wrecked: broken railing, holes in the wall, paper everywhere. Mari picks up the orchid, perfect. Bruno picks up Belinha, proud, breathing hard.
11 (34-39s) MEDIUM TWO-SHOT. Bruno smiles and asks his line. Mari answers hers with a sweet smile, pointing up the stairwell.
12 (39-45s) CLOSE then fast zoom out up the stairwell. Bruno's face drops in comic disbelief, glasses sliding down his nose. Above them, on each of the next floors, shadowy boss silhouettes with glowing eyes appear one after another. Belinha licks his chin. Hold on his frozen face.
TALK.
Neighbor (shot 4, roaring): "ここに住みたいなら、俺を倒してからだ！"
Bruno (shot 11): "よし…で、俺たちの部屋って何階だっけ？"
Mari (shot 11, cheerful): "十階だよ！"
No captions or on-screen text.
~~~

<https://higgsfield.ai/anime-studio?videoModel=animation_studio_video&prompt=SOUND.+Light+bouncy+music+at+the+start%2C+cut+to+a+heavy+bass+drop+and+taiko+hits+when+the+boss+appears%2C+fast+fight+percussion%2C+whooshes+and+impact+cracks%2C+then+a+comedic+silence+and+a+tiny+sad+trumpet+at+the+end.+Japanese+dialogue.%0AREFERENCES.+%40image1+Bruno%2C+curly+dark+hair%2C+light+blue+eyes%2C+thin+transparent+glasses+with+yellow+lenses%2C+light+blue+denim+shirt+over+a+white+t-shirt%2C+beige+chinos.+%40image2+Mari%2C+shoulder-length+brown+hair+with+blonde+highlights+in+a+low+ponytail+with+a+yellow+scrunchie%2C+white+t-shirt+with+a+small+red+heart%2C+light+jeans%2C+yellow+cardigan+tied+at+her+waist.+%40image3+Belinha%2C+their+tiny+fluffy+cream+dog+with+a+pink+bow.+%40image4+the+Neighbor%2C+a+huge+fat+bald+old+man+with+wild+white+side+hair%2C+maroon+bathrobe+over+striped+pajamas%2C+holding+a+broom.+%40image5+the+Neighbor%27s+fat+orange+tabby+cat+with+a+torn+ear.+%40image6+the+stairwell+of+an+old+apartment+building%2C+green+railings%2C+broken+elevator+on+the+ground+floor%2C+a+wooden+door+on+the+landing+above.%0A45-second+anime+action+comedy.+Moving+day%3A+Bruno+and+Mari+carry+their+things+up+the+stairs+to+their+new+apartment+and+must+beat+the+building%27s+first+boss.%0ALOOK.+Opens+soft+and+cute%3A+clean+fine+lines%2C+gentle+pastel+cel+shading%2C+warm+afternoon+sun.+When+the+Neighbor+appears+the+whole+palette+flips%3A+sudden+dark+psychedelic+colors%2C+deep+purples+and+acid+greens%2C+hard+black+shadows%2C+thick+wobbly+ink%2C+warped+fisheye+perspective%2C+rubbery+elastic+motion%2C+speed+lines+and+big+impact+frames.+After+the+fight+it+returns+to+soft+pastel+light.+Hand-drawn+2D%2C+no+3D+look.+Every+character+keeps+the+exact+design%2C+face%2C+outfit+and+colors+of+their+reference+in+every+shot%2C+drawn+in+one+consistent+line+style%3B+only+the+lighting+and+palette+change+in+the+fight.%0ACHARACTERS.+Bruno+is+clumsy+but+brave.+Mari+is+sweet+and+cute%2C+and+very+protective+of+a+small+pink+orchid+in+a+white+pot.+Belinha+is+calm+and+adorable.+No+one+is+hurt%3B+it+is+slapstick.%0AEDITING.+Keep+exactly+12+shots+at+these+times.+Fast+cutting+in+the+fight%2C+longer+holds+at+the+start+and+the+end.%0ASHOTS.%0A1+%280-4s%29+WIDE+low+angle+from+the+bottom+of+%40image6.+Bruno+climbs+the+stairs+hugging+a+tower+of+three+huge+cardboard+boxes%2C+wobbling%2C+legs+shaking.+Mari+follows+holding+the+pink+orchid+with+both+hands.+Belinha+trots+happily+beside+them.%0A2+%284-7s%29+MEDIUM+SIDE.+The+top+box+tilts%2C+Bruno+leans+and+rebalances+it+with+his+chin%2C+sweating%2C+a+comic+sweat+drop.+Mari+giggles%2C+Belinha+wags+her+tail.%0A3+%287-10s%29+CLOSE+on+the+landing+door.+It+slams+open.+A+giant+shadow+covers+them.%0A4+%2810-13s%29+LOW+HERO+ANGLE.+The+fat+Neighbor+fills+the+doorway%2C+broom+raised+like+a+sword%2C+the+orange+cat+on+his+shoulder+hissing.+The+palette+flips+dark+and+psychedelic.+He+shouts+his+line.%0A5+%2813-16s%29+CLOSE+on+Bruno.+He+drops+the+boxes%2C+they+burst+open%2C+he+raises+his+fists%2C+glasses+flashing.%0A6+%2816-19s%29+FAST+TRACKING.+The+Neighbor+swings+the+broom+at+Mari.+She+spins%2C+ducks+and+bends+backward+like+a+kung+fu+comedian%2C+the+orchid+held+high+and+safe+every+time.%0A7+%2819-22s%29+MEDIUM.+Mari+gently+sets+the+orchid+down+in+a+safe+corner+of+the+landing%2C+the+pot+glows+softly%2C+untouched.+She+cracks+her+knuckles+with+a+cute+determined+smile.%0A8+%2822-26s%29+CAMERA+ORBITS+the+landing.+Bruno+blocks+the+broom+with+a+flattened+box+like+a+shield%2C+Mari+slides+in+and+sweeps+the+Neighbor%27s+legs.+The+cat+leaps+at+Bruno%27s+face%2C+Belinha+barks+once+and+the+cat+freezes.%0A9+%2826-29s%29+IMPACT+FRAME.+Bruno+and+Mari+jump+and+push+together.+The+fat+Neighbor+flies+backward+through+his+own+door.+Time+freezes+on+the+hit%2C+white+flash%2C+ink+splash.%0A10+%2829-34s%29+WIDE.+Dust+settles%2C+the+palette+returns+to+soft+pastel.+The+landing+is+wrecked%3A+broken+railing%2C+holes+in+the+wall%2C+paper+everywhere.+Mari+picks+up+the+orchid%2C+perfect.+Bruno+picks+up+Belinha%2C+proud%2C+breathing+hard.%0A11+%2834-39s%29+MEDIUM+TWO-SHOT.+Bruno+smiles+and+asks+his+line.+Mari+answers+hers+with+a+sweet+smile%2C+pointing+up+the+stairwell.%0A12+%2839-45s%29+CLOSE+then+fast+zoom+out+up+the+stairwell.+Bruno%27s+face+drops+in+comic+disbelief%2C+glasses+sliding+down+his+nose.+Above+them%2C+on+each+of+the+next+floors%2C+shadowy+boss+silhouettes+with+glowing+eyes+appear+one+after+another.+Belinha+licks+his+chin.+Hold+on+his+frozen+face.%0ATALK.%0ANeighbor+%28shot+4%2C+roaring%29%3A+%22%E3%81%93%E3%81%93%E3%81%AB%E4%BD%8F%E3%81%BF%E3%81%9F%E3%81%84%E3%81%AA%E3%82%89%E3%80%81%E4%BF%BA%E3%82%92%E5%80%92%E3%81%97%E3%81%A6%E3%81%8B%E3%82%89%E3%81%A0%EF%BC%81%22%0ABruno+%28shot+11%29%3A+%22%E3%82%88%E3%81%97%E2%80%A6%E3%81%A7%E3%80%81%E4%BF%BA%E3%81%9F%E3%81%A1%E3%81%AE%E9%83%A8%E5%B1%8B%E3%81%A3%E3%81%A6%E4%BD%95%E9%9A%8E%E3%81%A0%E3%81%A3%E3%81%91%EF%BC%9F%22%0AMari+%28shot+11%2C+cheerful%29%3A+%22%E5%8D%81%E9%9A%8E%E3%81%A0%E3%82%88%EF%BC%81%22%0ANo+captions+or+on-screen+text.>

## Step 5. The same story with only the idea and the presets

Same story, same cast, same cost. Here I wrote only the idea and let the tool decide the shots, with the presets doing the work and the tempo set to Fast. If you are starting, this already gives a good result. When you want the joke on the exact beat and the hit exactly where you imagined it, that is what the shot list does.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_38IjtwBWxYBKs4QZ4LE37CMromI/c621487f-afb4-4c84-8386-d5cc46916fd1.mp4>)

~~~text
Error while loadingthe media...@Image 1 Bruno, Error while loadingthe media...@Image 2 his wife Mari, Error while loadingthe media...@Image 3 their tiny cute dog Belinha, Error while loadingthe media...@Image 4 the fat grumpy Neighbor, Error while loadingthe media...@Image 5 his orange cat, Error while loadingthe media...@Image 6 the old apartment stairwell.
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Anime action comedy about moving day. Bruno, Mari and Belinha calmly climb the stairs: Bruno clumsily carries a tower of very heavy boxes, sweet Mari carries a little pink orchid in a pot. Suddenly the fat Neighbor bursts out of his door with his cat and shouts: "ここに住みたいなら、俺を倒してからだ！" The colors flip from soft and cute to dark and psychedelic and a fast, crazy fight starts. Mari dodges his broom like a kung fu comedian while protecting the orchid, then puts it down safely in a corner and joins the fight. Bruno and Mari beat him together with big impact frames and he flies back through his own door. Everything is wrecked, the colors return to soft pastel, Mari picks up the intact orchid and Bruno picks up Belinha. Bruno asks: "で、俺たちの部屋って何階だっけ？" Mari smiles: "十階だよ！" Bruno's face drops in comic disbelief as boss silhouettes appear on every floor above. Every character keeps the design of their reference. Slapstick, no one gets hurt. No captions.
~~~

<https://higgsfield.ai/anime-studio?videoModel=animation_studio_video&prompt=%40image1+Bruno%2C+%40image2+his+wife+Mari%2C+%40image3+their+tiny+cute+dog+Belinha%2C+%40image4+the+fat+grumpy+Neighbor%2C+%40image5+his+orange+cat%2C+%40image6+the+old+apartment+stairwell.%0AAnime+action+comedy+about+moving+day.+Bruno%2C+Mari+and+Belinha+calmly+climb+the+stairs%3A+Bruno+clumsily+carries+a+tower+of+very+heavy+boxes%2C+sweet+Mari+carries+a+little+pink+orchid+in+a+pot.+Suddenly+the+fat+Neighbor+bursts+out+of+his+door+with+his+cat+and+shouts%3A+%22%E3%81%93%E3%81%93%E3%81%AB%E4%BD%8F%E3%81%BF%E3%81%9F%E3%81%84%E3%81%AA%E3%82%89%E3%80%81%E4%BF%BA%E3%82%92%E5%80%92%E3%81%97%E3%81%A6%E3%81%8B%E3%82%89%E3%81%A0%EF%BC%81%22+The+colors+flip+from+soft+and+cute+to+dark+and+psychedelic+and+a+fast%2C+crazy+fight+starts.+Mari+dodges+his+broom+like+a+kung+fu+comedian+while+protecting+the+orchid%2C+then+puts+it+down+safely+in+a+corner+and+joins+the+fight.+Bruno+and+Mari+beat+him+together+with+big+impact+frames+and+he+flies+back+through+his+own+door.+Everything+is+wrecked%2C+the+colors+return+to+soft+pastel%2C+Mari+picks+up+the+intact+orchid+and+Bruno+picks+up+Belinha.+Bruno+asks%3A+%22%E3%81%A7%E3%80%81%E4%BF%BA%E3%81%9F%E3%81%A1%E3%81%AE%E9%83%A8%E5%B1%8B%E3%81%A3%E3%81%A6%E4%BD%95%E9%9A%8E%E3%81%A0%E3%81%A3%E3%81%91%EF%BC%9F%22+Mari+smiles%3A+%22%E5%8D%81%E9%9A%8E%E3%81%A0%E3%82%88%EF%BC%81%22+Bruno%27s+face+drops+in+comic+disbelief+as+boss+silhouettes+appear+on+every+floor+above.+Every+character+keeps+the+design+of+their+reference.+Slapstick%2C+no+one+gets+hurt.+No+captions.>

## The editing room trick

When the prompt already works, stop generating ten times waiting for the perfect take. Run the same prompt two or three times at most and cut the best part of each one in the edit: one version nails the opening, another nails the cat, a third has the cleanest ending. It is like calling up a national team: you take the best player from each club.

## The real cost

- Character and location sheets: 1.75 credits each in 2K.
- Each 45-second video in 1080p: 112.5 credits.
- The two versions in this post: 225 credits, plus 10.5 for the six sheets.

## Subtitles

The characters speak Japanese, so I added Portuguese and English subtitles afterwards, outside the generation. The prompt asks for "No captions or on-screen text" so the picture stays clean.

---

More breakdowns like this one: YouTube @br_benetti and Instagram @brbenetti.

<https://www.youtube.com/@br_benetti>

<https://www.instagram.com/brbenetti>

MAKE YOUR OWN ANIME WITH ANIME STUDIO ON HIGGSFIELD.
Create your account (discount + bonus)

<https://higgsfield.ai/?fpr=brbenetti>
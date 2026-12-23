# Kling 4.5 manga fight: my workflow and prompts

https://higgsfield.ai/@kentdhani/blogs/kling-4-5-manga-fight-my-workflow-and-prompts

Hey guys, Kent here 👋 You came from the Reel, so here's everything I promised: my full workflow, my prompt and the link to try Kling 4.5. Make your own fight and tag me @kentdhani, I want to see it.

Kling 4.5 is the new video model from Kling on Higgsfield, and it's made for stylized and hand-drawn animation. In this post I'll show you the first take of my fight: one start frame, one prompt, and halfway through the whole fight turns from colour anime into black-and-white ink.

Follow me step by step 👀

---

# The result

Here's the full Reel. Turn your sound on 🔊⤵️



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3GK0MOJ0kGj4Sncd7p3TdnvKo2O/611589ec-67f0-4efa-86d0-5d2ae9a64927.mp4>)

It holds your style. Lines, colours and brushstrokes stay while the character moves
It starts on your exact frame. Your picture becomes the first frame of the video
Up to 45 seconds in one generation, with several shots and camera angles
Cheap drafts. Test a shot at 480p, then render the same shot at 1080p

---

# What you need

- A Higgsfield account with credits. Kling 4.5 Preview is under Video → Create video
- Claude with Higgsfield connected, if you want the fast way. Connect Higgsfield to Claude. You can also do every step on the Higgsfield website
- A start frame. Make it with Claude in Step 1, by hand in Step 2, or save mine
- Credits. My 25-second take costs 25 credits as a 480p draft and 62.5 credits at 1080p. Prices checked 16 Dec 2026

<https://higgsfield.ai/mcp>

---

# Step 1. Tell Claude what you want

This is the part from the Reel. With Higgsfield connected, Claude does the whole chain for you. You just tell it what you want, one message at a time ⬇️

## 1. Show it the look

Attach the pictures, then send this ⬇️

Attach 1 or 2 pictures of the style you like
Swap my fight for your own idea
If Claude asks to use Higgsfield, allow it

I want a manga anime fight like this: cyan fire fists vs an ink giant. Help me figure out how to make it.

Claude picks the Kling 4.5 workflow for you.

## 2. Ask for the start frame

Say what the very first moment of your video looks like ⬇️

Make the start frame with Nano Banana 3 in 4:3: a close-up of his burning fist flying at the camera on a rooftop at night.

Not happy with it? Ask for one change at a time and keep the rest ⬇️

Keep everything the same, just make the fire brighter.

## 3. Ask for the video prompt

Now write the Kling 4.5 prompt for a 25-second take from this start frame. Use short beats with timings: the story in one sentence, the timed beats, the look, the rules and what to avoid.

That's the same formula as in Step 3, so you can check Claude's prompt against it.

## 4. Draft first, then 1080p

Generate it with Kling 4.5: this start frame, 4:3, 25 seconds, as a 480p draft.

Watch the draft. If the beats and the style switch look right ⬇️

Render this draft at 1080p.

---

# Step 2. Or make your start frame on Higgsfield

No Claude? Do it by hand. Kling 4.5 starts on the exact picture you give it, so the start frame sets the character, the place and the style of the whole video. Here's mine ⤵️ You can save it, or make your own with the prompt below.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3GK0MOJ0kGj4Sncd7p3TdnvKo2O%2F7890d7ed-70c4-44de-b72f-5fc415173bee.jpg&w=1280&q=85>)

Tap Recreate. It opens Nano Banana 3 at 4:3
Want your own style? Upload a style picture and add "Match the art style of @Image 1"
Generate a few and keep the one you like most

~~~text
Hand-drawn 2D anime still, 4:3. A young man with short messy black hair, a torn white T-shirt and white bandages on his hands throws a punch at the camera. His right fist is big in the foreground and burns with bright cyan fire. His left fist guards his face and his teeth are clenched. Behind him: a rooftop railing and city lights at night. Deep blue night with a soft purple glow and glowing sparks. Clean line art, soft cel shading. No text.
~~~

<https://higgsfield.ai/ai/image?model=nano-banana-3&aspectRatio=4%3A3&prompt=Hand-drawn+2D+anime+still%2C+4%3A3.+A+young+man+with+short+messy+black+hair%2C+a+torn+white+T-shirt+and+white+bandages+on+his+hands+throws+a+punch+at+the+camera.+His+right+fist+is+big+in+the+foreground+and+burns+with+bright+cyan+fire.+His+left+fist+guards+his+face+and+his+teeth+are+clenched.+Behind+him%3A+a+rooftop+railing+and+city+lights+at+night.+Deep+blue+night+with+a+soft+purple+glow+and+glowing+sparks.+Clean+line+art%2C+soft+cel+shading.+No+text.>

---

# Step 3. The prompt formula

For the video prompt I followed this guide: Pika's Kling 4.5 Preview prompt guide. Its formula goes in this order: the story, the timed beats, the look, the rules, then what to avoid.

<https://pika.art/learn/kling-4-5-preview-prompt-guide>

Three rules from the guide that matter most here:

- Set the length and shape in the settings, not in the prompt. Writing "25 seconds" or "4:3" in the prompt does nothing
- With a start frame, describe only what moves. The picture already sets the person, the place and the look. Anyone who isn't in the picture, like my ink giant, gets described once, in full
- One main action per beat, and say how each beat ends

Here's the formula as a template ⬇️

Replace every [bracket] with your own scene
Add or remove beats so they add up to your duration
Tap Recreate, open the Frames tab and upload your start frame

~~~text
[Who], [where], [doing what]: [the whole story in one sentence].

0–[x]s: [shot size and camera move]. [One main action]. [How the beat ends].
[x]–[y]s: [next camera move]. [One main action]. [How the beat ends].
[y]–[end]s: [closing shot]. [One main action]. [The final image].

Look: [style, light, colour, texture].
Rules: [one continuous shot, no cuts]. [What stays the same all the way].
Avoid: [the few things that must not appear].
~~~

<https://higgsfield.ai/ai/video?model=kling_4_5_preview&resolution=480p&aspectRatio=4%3A3&prompt=%5BWho%5D%2C+%5Bwhere%5D%2C+%5Bdoing+what%5D%3A+%5Bthe+whole+story+in+one+sentence%5D.%0A%0A0%E2%80%93%5Bx%5Ds%3A+%5Bshot+size+and+camera+move%5D.+%5BOne+main+action%5D.+%5BHow+the+beat+ends%5D.%0A%5Bx%5D%E2%80%93%5By%5Ds%3A+%5Bnext+camera+move%5D.+%5BOne+main+action%5D.+%5BHow+the+beat+ends%5D.%0A%5By%5D%E2%80%93%5Bend%5Ds%3A+%5Bclosing+shot%5D.+%5BOne+main+action%5D.+%5BThe+final+image%5D.%0A%0ALook%3A+%5Bstyle%2C+light%2C+colour%2C+texture%5D.%0ARules%3A+%5Bone+continuous+shot%2C+no+cuts%5D.+%5BWhat+stays+the+same+all+the+way%5D.%0AAvoid%3A+%5Bthe+few+things+that+must+not+appear%5D.>

---

# Step 4. My prompt, in the formula

Here's my take ⤵️ 25 seconds, straight out of Kling 4.5.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3GK0MOJ0kGj4Sncd7p3TdnvKo2O/6dc3eb91-b540-4fc2-8927-5b0c11b64f2a.mp4>)

The style switch lands at about 13 seconds. I ran it a few times and kept my favourite.

Kling 4.5 Preview · Frames · 4:3 · 25 s · 1080p · 62.5 credits

Tap Recreate, then open the Frames tab
Put your start frame in Start frame
Start with 480p Draft
Check the credits on the button, then tap Generate

~~~text
The young man from the start frame fights the ink giant on a wet city rooftop at night: he lands the first punch, gets thrown around, bursts through a comic panel into a black-and-white ink world and wins with one last punch. The ink giant is twice his height, made of shiny black liquid ink that drips as it moves, with a smooth round head with no mouth, a cluster of glowing purple eyes, long arms with hooked claws and four whip-like tentacles on its back.

0–2s: Close-up, the camera swings to the side. His burning right fist hits the ink giant in the face. A ring of ink bursts out in slow motion and hangs in the air.
2–5s: Medium shot, handheld. The ink giant catches his fist in its claw and throws him across the rooftop. He slides through the puddles and stops near the railing.
5–9s: Low angle from the ground. He runs back in, and the ink giant grabs his ankle with a tentacle and slams him down. The concrete cracks under him.
9–12s: Wide shot. The ink giant swings three ink blades with glowing purple edges. The last one knocks him back onto one knee.
12–14s: The picture splits into three comic panels with thick black borders. He bursts out through the middle panel, and black ink lines spread across the frame until everything is black-and-white ink.
14–17s: Tracking shot. He flies at the ink giant and hits its chest with a cyan palm strike. Cyan light floods through its body.
17–19s: Low angle. The ink giant throws him into the railing. The railing bends.
19–21s: He kicks off the bent railing and flies back at the ink giant, trailing cyan fire.
21–23s: Close-up from the ink giant's view. He punches straight at the camera. The frame flashes cyan.
23–25s: Low angle, the camera rises. The ink giant collapses into a puddle of ink with two purple eyes. He stands up under the full moon, fire still burning on his fist.

Look: until 12s, hand-drawn colour anime like the start frame, a deep blue night, glowing cyan fire and the purple glow of the giant's eyes. From 14s, black-and-white ink manga with bold brush and pen lines, screentone and paper texture. Only his cyan fire and the ink giant's purple eyes and attacks keep their colour.
Rules: one continuous shot, no cuts. The young man looks the same as in the start frame all the way. The ink giant keeps the same shape and purple eyes.
Avoid: background music, extra people, blood, a mouth or teeth on the giant, subtitles or on-screen text.
~~~

<https://higgsfield.ai/ai/video?model=kling_4_5_preview&duration=25&resolution=480p&aspectRatio=4%3A3&prompt=The+young+man+from+the+start+frame+fights+the+ink+giant+on+a+wet+city+rooftop+at+night%3A+he+lands+the+first+punch%2C+gets+thrown+around%2C+bursts+through+a+comic+panel+into+a+black-and-white+ink+world+and+wins+with+one+last+punch.+The+ink+giant+is+twice+his+height%2C+made+of+shiny+black+liquid+ink+that+drips+as+it+moves%2C+with+a+smooth+round+head+with+no+mouth%2C+a+cluster+of+glowing+purple+eyes%2C+long+arms+with+hooked+claws+and+four+whip-like+tentacles+on+its+back.%0A%0A0%E2%80%932s%3A+Close-up%2C+the+camera+swings+to+the+side.+His+burning+right+fist+hits+the+ink+giant+in+the+face.+A+ring+of+ink+bursts+out+in+slow+motion+and+hangs+in+the+air.%0A2%E2%80%935s%3A+Medium+shot%2C+handheld.+The+ink+giant+catches+his+fist+in+its+claw+and+throws+him+across+the+rooftop.+He+slides+through+the+puddles+and+stops+near+the+railing.%0A5%E2%80%939s%3A+Low+angle+from+the+ground.+He+runs+back+in%2C+and+the+ink+giant+grabs+his+ankle+with+a+tentacle+and+slams+him+down.+The+concrete+cracks+under+him.%0A9%E2%80%9312s%3A+Wide+shot.+The+ink+giant+swings+three+ink+blades+with+glowing+purple+edges.+The+last+one+knocks+him+back+onto+one+knee.%0A12%E2%80%9314s%3A+The+picture+splits+into+three+comic+panels+with+thick+black+borders.+He+bursts+out+through+the+middle+panel%2C+and+black+ink+lines+spread+across+the+frame+until+everything+is+black-and-white+ink.%0A14%E2%80%9317s%3A+Tracking+shot.+He+flies+at+the+ink+giant+and+hits+its+chest+with+a+cyan+palm+strike.+Cyan+light+floods+through+its+body.%0A17%E2%80%9319s%3A+Low+angle.+The+ink+giant+throws+him+into+the+railing.+The+railing+bends.%0A19%E2%80%9321s%3A+He+kicks+off+the+bent+railing+and+flies+back+at+the+ink+giant%2C+trailing+cyan+fire.%0A21%E2%80%9323s%3A+Close-up+from+the+ink+giant%27s+view.+He+punches+straight+at+the+camera.+The+frame+flashes+cyan.%0A23%E2%80%9325s%3A+Low+angle%2C+the+camera+rises.+The+ink+giant+collapses+into+a+puddle+of+ink+with+two+purple+eyes.+He+stands+up+under+the+full+moon%2C+fire+still+burning+on+his+fist.%0A%0ALook%3A+until+12s%2C+hand-drawn+colour+anime+like+the+start+frame%2C+a+deep+blue+night%2C+glowing+cyan+fire+and+the+purple+glow+of+the+giant%27s+eyes.+From+14s%2C+black-and-white+ink+manga+with+bold+brush+and+pen+lines%2C+screentone+and+paper+texture.+Only+his+cyan+fire+and+the+ink+giant%27s+purple+eyes+and+attacks+keep+their+colour.%0ARules%3A+one+continuous+shot%2C+no+cuts.+The+young+man+looks+the+same+as+in+the+start+frame+all+the+way.+The+ink+giant+keeps+the+same+shape+and+purple+eyes.%0AAvoid%3A+background+music%2C+extra+people%2C+blood%2C+a+mouth+or+teeth+on+the+giant%2C+subtitles+or+on-screen+text.>

---

# Step 5. Draft first, then 1080p

- Run it at 480p Draft first. That's 1 credit per second
- Watch it. If the beats and the style switch look right, render the same shot at 1080p
- If something's off, change one beat and draft again

---

Try Kling 4.5 on Higgsfield and start with a 480p draft. Tag me @kentdhani with your fight, I want to see it 🎬

<https://higgsfield.ai/ai/video?model=kling_4_5_preview>

FOLLOW @KENTDHANI FOR MORE BEHIND THE SCENES
FOLLOW

<https://www.instagram.com/kentdhani>
# THE LAST TALISMAN: How I Made an 89-Second Sakuga Anime with Kling 4.5 Reference Mode (Full Fight Prompt Inside)

https://higgsfield.ai/@crowey/blogs/the-last-talisman-sakuga-anime-kling-4-5-reference-mode

An old demon hunter, his apprentice and a talisman that gives its wearer supernatural power. When a cursed creature claws the master, the curse turns him into an oni. Now Rin has to fight the man who trained her. THE LAST TALISMAN is an 89-second dark samurai-era anime I made for the Higgsfield RUN:TIME Sakuga contest.

In this post I show the whole pipeline: how I locked the look, how I built the reference images, how Kling 4.5 Preview handled reference mode with Japanese dialogue and the prompt structure that finally made the fight scenes work. You can watch the film and open every prompt in the project below.

THE LAST TALISMAN
THE LAST TALISMAN

THE LAST TALISMAN is an 89-second dark gothic anime short set in samurai-era Japan.
Old demon hunter Tetsu and his apprentice Rin fight cursed creatures at their order house. One claws him. As the curse spreads up his arm and reaches for the amber talisman that gives him his power, he hangs it around Rin's neck, hands her a yellow paper seal and asks her to use it while he is still himself. She can't. He becomes an oni.
Rin first tries to bind him with chains of light. When he leaps down into th

Explore project
C
Created by
crowey

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F0e461cf3-812f-4774-a68a-fe5fb7047274.png&w=1920&q=85>)

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F9b96cbbb-d02c-401f-be7d-b4109984f0e1.webp&w=64&q=85>)

<https://higgsfield.ai/@crowey/projects/@id__611ba81c-0a30-4fa6-9a4f-e6ef64e49dc2?from=%2F%40crowey%2Fblogs%2Fthe-last-talisman-sakuga-anime-kling-4-5-reference-mode>

<https://higgsfield.ai/@crowey/projects/@id__611ba81c-0a30-4fa6-9a4f-e6ef64e49dc2?from=%2F%40crowey%2Fblogs%2Fthe-last-talisman-sakuga-anime-kling-4-5-reference-mode>

<https://higgsfield.ai/@crowey>




## Story first

Before generating a single image I fixed the logic of the story: what each object can do and what it cannot do. The talisman gives power to whoever wears it. A paper seal can only stop and destroy a cursed being; it can never bring anyone back. That one rule decides the ending: Rin wins. Winning means losing him. Every later change to that logic would have cost images and video runs, so I settled it on paper first.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F0bec6ab3-c6f0-4191-a643-1fd80086dfc8.jpg&w=1280&q=85>)




The contest asked for yellow, so yellow carries the story: Rin's jacket, the talisman, the seals, her lightning and the sunrise. Everything else stays dark and desaturated.

## Step 1: Lock the look with a style test

My first look was a woodcut style. In the first reference images it looked cheap. So I started over with a proper style test: two key scenes, each drawn in two rendering styles with Nano Banana 3, side by side on one page. The clean cel look won: confident dark outlines, two-tone cel shading, hand-painted gouache backgrounds and a strict palette with exact color values.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F98932ef7-fed1-4cf3-8aef-7c6428950782.jpg&w=1280&q=85>)




That decision became one fixed STYLE block that goes into every image and video prompt word for word.

Tip: keep objects out of your global style block. When my style text mentioned seals or lightning, the model put them into images where they did not belong. Describe only the rendering there and bind colors to things: "yellow appears only on what the description calls yellow".

## Step 2: Reference images with Nano Banana 3

All 18 reference images came from Nano Banana 3 in the contest project. Every character got a full-body view on a plain grey-brown background, so the video model reads the design without guessing. The oni was made from the image of the master, so beard, hair and coat carry over and you still recognize him.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F7ef8c01b-3a33-4a77-8301-611eef6c0bc4.jpg&w=1280&q=85>)




Locations got one image per state: the village street intact, burning and at dawn, the courtyard intact, torn open and after the crash. Each new state was generated with the previous one as reference, so the street stays the same street.

Size was the hardest part. "Normal human size" did not work: my first two versions of the kneeling oni looked like a giant. What worked was camera logic: the camera at eye height, the vanishing point of the street just above his horns, the doorways beside the crater taller than his kneeling figure.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F02b962cf-fabf-4ddc-ba42-5ea7702603eb.jpg&w=1280&q=85>)






[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F8bb741b2-259b-4919-93a0-6a15763a5e17.jpg&w=1280&q=85>)




## Step 3: Kling 4.5 Preview in reference mode

Every shot of the film comes from Kling 4.5 Preview in reference mode, with up to six reference images per run. The order of the images is the number you use in the prompt. The first line of every prompt gives each image exactly one role: "Image 1 is RIN WITH THE TALISMAN. Image 2 is THE ONI MASTER." After that the prompt only uses the names in capitals.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F27abf046-9290-45c0-b2a9-ccec6525b74c.jpg&w=1280&q=85>)




I used my free generation for the longest run: 45 seconds in 1080p with 21 time blocks and eight dialogue lines in one prompt of about 13,600 characters. Kling took all of it and kept the order of events.

The dialogue is spoken by Kling itself. Each line sits in its time block in Japanese, with one fixed voice description per character in every run. Lips and voice match without any lip-sync tool. The English subtitles came later in the edit.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F0c9bef6f-acc3-42b2-ac1b-d5a4181b5b9c.jpg&w=1280&q=85>)




## Step 4: The prompt blueprint that fixed the fights

My first fight runs were lame: correct, but slow and stiff. I compared my prompts with the most watched entries and rebuilt them. These changes made round two and three far better:

- One action per time block -> a chain of three to five linked actions per block: still wind-up, attack, dodge or answer, consequence in the surroundings.
- Neutral camera labels -> the camera as a participant: position, height, distance in meters and movement in every block, jolts on impact, still during freeze frames.
- One paragraph for everything -> separate sections: STYLE, SAKUGA, CAMERA, PHYSICS, SHOTS, time blocks, GEOGRAPHY, KEEP, CONSTRAINTS, AUDIO.
- Fine contact like blade against claw -> big unambiguous hits like shockwaves, craters and breaking walls; contact only inside a freeze or impact frame.
- Open endings -> every shot names its end state and what does not happen in it.
- "Normal size" -> size anchors like "as tall as a doorway" and "whole body visible, both feet on the ground" in every wide shot.
- No sides -> in every shot who is left, who is right, the distance in meters and who is not in frame.

Here is the complete prompt of one fight run from the film: seven seconds, three shots, five reference images. Its three shots appear in the film between 0:48 and 0:59.

~~~text
[Image 1] is RIN WITH THE TALISMAN. [Image 2] is THE ONI MASTER. [Image 3] is the master's katana, which RIN wields. [Image 4] is the village street where the whole clip happens; in this clip its houses burn. [Image 5] shows THE VILLAGERS; exactly three of them appear, and only in the first shot.
RIN -- the apprentice: a clearly adult 21-year-old woman, tall, slim and athletic, with adult proportions (about seven and a half heads tall) and a mature angular face with defined cheekbones, pale skin, large sharp dark eyes, a thin pale scar across her left cheek, black hair in a high ponytail; a bright yellow hip-length haori jacket with wide sleeves, worn open over a plain black kimono top and black hakama trousers, bone-white leg wraps, straw sandals; a small closed dark cloth pouch on her right hip. She wears the amber talisman, a palm-sized smooth teardrop of amber stone: it hangs on its dark braided cord over the black kimono top at her chest and glows yellow from inside, and the irises of her eyes glow bright yellow. She appears only from 2.5s. From 2.5s to 4.0s she holds the whole katana in both hands; from 4.0s she holds only its broken lower half in her right hand.
THE ONI MASTER -- the same old man turned into a horned oni, still recognizable by his long bone-white beard, his long bone-white hair, half tied back in a knot, and his black haori coat: his face has become a cracked bone-white skull face with hollow black eye sockets, one small violet point of light glowing deep in each socket, no lips, and a jaw stretched far too wide in a frozen grin with rows of long thin teeth; two long curved black horns grow from his temples and the forehead between them is bare; ash-grey cracked skin on his neck and arms with thick black veins; his left arm is swollen, and both arms end in large hands with long black claws; thin black smoke with a dark violet edge drifts down off his shoulders. He carries nothing. He moves in sudden jerky snaps and tilts his head at wrong angles.
THE KATANA -- the master's katana: plain steel blade, round black guard, handle wrapped in bright yellow cord.
THE VILLAGERS -- three of the adult villagers of [Image 5]: the bearded farmer, the woman with the grey head cloth and the old bald man, in plain grey-brown work clothes. They are frightened and never hurt; nothing ever touches them.
STYLE: Dark gothic horror anime set in samurai-era Japan, look of a frame from a hand-drawn animated feature film. Clean, confident dark outlines of even weight. Refined anime faces with large sharp eyes and small noses, adult proportions. Crisp two-tone cel shading with hard shadow shapes and large areas of deep black shadow. Backgrounds hand-painted in matte gouache with visible brushwork. Fine film grain; no gloss, no 3D render look, no photorealism, no lens flare. Strictly limited palette: warm charcoal black (#14110F) and dark umber (#2B221C) for the darkest tones, muted grey-browns (#6B5F55) for the mid tones, bone white (#E9E1D0) for the lightest tones, pale desaturated skin. Bright yellow (#FFD400) is the single saturated accent color; it appears only on what the description below calls yellow, and there it is the most vivid color in the frame. Dark muted violet (#6A2FA0) appears only on what the description below calls violet. Everything else stays desaturated. Low-key lighting: figures are lit softly from the front, and in scenes the surroundings fall off into darkness. Hand-drawn 2D animation with exactly the rendering of the reference images in every shot. Full 16:9 frame with no border. All characters, costumes and techniques are original.
SAKUGA: Top-tier sakuga fight animation. Animated on twos, with bursts on ones in the fastest moves. Every attack starts from a short, still wind-up and then explodes into motion. Drawn smear frames, speed lines and after-images on every fast move. Every big hit freezes the image for three frames; the hardest hit of the clip gets two impact frames in pure black and bone white with yellow streaks, then the normal image returns. Every hit is readable: attack and answer happen one after the other, never at the same moment; the fighters stand apart before every contact, and afterwards it is clear who lost balance.
CAMERA: The camera is a living operator: handheld right beside the fighters, low wide-angle views from the ground, orbits around the fighters, crash zooms into the hit. It jolts on every impact and holds perfectly still during the freeze frames. Each time block starts with a hard cut to a new shot.
PHYSICS: Heavy weight and real consequences: impacts crack stone and splinter wood, debris and dust fly outward and fall back down, shockwaves bend flames and smoke. Whatever breaks stays broken for the rest of the clip.
FIRE: all house fires are low flames under thick black smoke; the flames are a dark, dull red-orange, smaller and far less bright than anything yellow.
SHOTS: This clip is three separate shots from one fight. Each shot starts with a hard cut, shows a different moment and is complete in itself.
0.0-2.5s Opening frame: shot from behind THE VILLAGERS at night, the camera low at their shoulder height. The three villagers crouch in the left foreground with their backs to the camera, pressed against the wooden wall of a house. Eight meters in front of them, in the middle of the burning street of [Image 4], stands THE ONI MASTER, facing them, his whole body visible, both feet on the ground; RIN is not in this shot. His head snaps toward them at a wrong angle. With one jerk he rips a burning roof beam off the ruined house beside him and hurls it at them; the beam spins over their heads and smashes into the wall high above them in a burst of sparks and splinters; they duck and throw their arms over their heads. Then he strides toward them and raises his right arm high above his head, dark violet flame flaring around it; the camera shakes and pushes in on him. The shot ends with his arm still raised, three meters away from them.
2.5-4.0s Hard cut, low handheld side view of the burning street, RIN on the left and THE ONI MASTER on the right, four meters apart, both whole bodies visible, no villagers. RIN stands in a low stance, the whole katana in both hands, its blade wrapped in crackling yellow lightning; a short, still wind-up. Then she bursts forward, leaving a yellow after-image, and springs high into the air toward his head, the katana raised over her head in both hands; he jerks his head up toward her; the camera whips up with her. The shot ends while she is still in the air above him with the blade raised high; the blade does not come down and touches nothing in this shot.
4.0-7.0s Hard cut, wide side view of the same street, the camera level at standing eye height, fifteen meters away: RIN on the left third of the frame, THE ONI MASTER on the right third, six meters apart, both whole bodies visible. RIN drops out of the air and lands on her feet, skidding backward to the left in a low stance, dust trailing from her sandals; in her right hand she holds only the broken lower half of the katana. She is seen in profile, facing him, and keeps her eyes on him the whole time; she never turns toward the camera. A beat of complete stillness, the two facing each other. Then THE ONI MASTER throws his head back and roars; a ring-shaped shockwave of dark violet smoke bursts out of his body and races across the ground toward her; the house fires bend flat and splinters fly. RIN raises her left arm in front of her face and braces; the shockwave hits her inside a three-frame freeze; she cries out, is lifted off her feet and hurled backward to the left, flying out of the left edge of the frame. THE ONI MASTER stays standing on the right, both feet on the ground.
GEOGRAPHY: In side views RIN is on screen left and her opponent on screen right. When the night sky is visible, the full moon is in the upper left. KEEP: only the characters named in this clip, each exactly as in its reference image and never doubled within a shot unless this clip says so; designs and colors identical in every shot; no blood, no wounds; no children; nothing modern; no text, no subtitles, no logos, no religious symbols; no character sheets or turnaround views. CONSTRAINTS: The clip starts directly inside the scene of the first time block; no reference image, character sheet, turnaround view or split screen ever appears. Exactly the characters named in a time block are visible in it. Every character keeps the design, size and colors of its reference image in every shot. In fights, a blade never touches a hand or a claw; contact happens only where a time block names it, and then inside a freeze or impact frame. ONI RULES: THE ONI MASTER has the size of a tall man, as tall as a doorway, never a giant. In every wide shot his whole body is visible, his feet or knees on the ground, nothing of him hidden below the ground. Each of his hands has a thumb and four fingers; no close-ups of his hands. AUDIO: no music, no spoken words, only wordless voices; fire roar and frightened gasps, a wooden crash at 1s, heavy steps and a low growl; at 2.5s crackling lightning, a rush of air and a short wordless battle shout; at 4s a skidding landing, a beat of silence at 5s, then a distorted roar, a deep boom, rushing wind and one short cry.
~~~






[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F94609a32-c81d-4f41-8e89-91ea588f129b.jpg&w=1280&q=85>)






[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F8e340c9b-0d78-4917-8ba3-34b0fefe0300.jpg&w=1280&q=85>)




## Step 5: Three rounds of corrections

The film took three rounds of runs: four, then three, then three. I never repeated the long run. Weak moments were replaced with short single runs of four to twelve seconds that were written to match the shots before and after them: same sides, same direction of flight, same state of the street.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F06634653-3885-4fda-b3e4-c02e6ba1c8f3.jpg&w=1280&q=85>)




After every run I checked each time block against the prompt on a contact sheet. When Kling added something extra, like an additional hit at the head, I cut it out in the edit instead of paying for a new run. In the end eight of ten runs are in the film.

## Step 6: Edit, finishing and music

The edit was done frame by frame in After Effects, without any generative features. Glows and impact flashes are built from the film image itself: a brightened, blurred copy of the area that already glows plus a soft light core, instead of drawn lightning. The subtitles are white Montserrat with a soft shadow, the title appears only over the last shot and the contest watermark sits on top of everything.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2Ff2c467c7-4252-452e-8321-29ac0eef5ee8.jpg&w=1280&q=85>)




The music is ElevenLabs Music, made outside Higgsfield as the rules allowed. After several rounds I combined two pieces: the opening of one, because the film starts in the middle of a fight, plus the main part of another for the tragedy.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2Fb1711b58-5eb8-4591-8b59-2ac0a8c4c08b.jpg&w=1280&q=85>)




## What went wrong

- The first look looked cheap in the first reference images. A style test with two styles side by side would have saved a day.
- The oni came out as a giant twice until I described size through camera height and vanishing point.
- One action per time block gave slow, stiff fights. Chains of actions fixed it.
- Blade against claw at close range broke every time. Big hits with clear consequences work.
- The first second of a run sometimes showed the reference sheet or a white border. I start every clip after the first clean frame.
- In Director mode the time blocks often land 0.5 to 2 seconds earlier than written, so I measured every cut on the result.
- A single job can take up to two hours in the queue. Never send it twice.

## The numbers



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32T9E96Km6ahfGt0vbkYWxVKH5u%2F9bdce64a-de10-47e0-ba58-22610c6c6f8b.jpg&w=1280&q=85>)




- Film: 89.5 seconds, 16:9, 24 fps, Japanese voices with English subtitles
- Reference images: 18 final images with Nano Banana 3, plus 4 for the style test; the first woodcut round and two oversized oni versions were discarded
- Video: 10 Kling 4.5 Preview runs, 8 of them in the film
- Credits: about 210, plus one free 45-second generation in 1080p
- Dialogue: 11 Japanese lines spoken by Kling inside the runs, plus one battle cry

If you have questions about the prompts or the setup, ask in the comments. If the ending got you, a like on the film means a lot.
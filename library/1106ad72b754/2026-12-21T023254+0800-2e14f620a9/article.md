# How to Make Better AI Videos Without Wasting Your Credits

https://higgsfield.ai/@youtubeteam/blogs/how-to-make-better-ai-videos-without-wasting-your-credits

The workflow I use now, the two free Claude skills behind it, and every prompt.

I used to pay full price for every take I deleted.

If you came here from one of my videos, thanks for clicking through. If you didn't, hi. I make AI videos, and this is the post I wish someone had handed me when I started.

Back then I worked the way most people do. I typed an idea, hit generate and hoped. Some takes were great. A lot of them went straight in the bin, and every one of those had cost me a full render.

It took me too long to see that the model wasn't the problem. The order was. So now I plan the whole video before I generate anything, test it on cheap drafts, and render only the take I pick.

Two Claude skills do the planning and the cost check for me, and I'm giving you both for free. I don't like tutorials that hold back the part that matters, so this one doesn't. Below is how each skill works, how to prompt it, what a run costs and the prompts themselves.

Take them apart, change them, and make something better than I did. When you do, tag me so I can watch it.

My code HIGGSGIFT_75 takes up to 75% off a plan, and this link applies it. Purchases made with it are credited to me.

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

## The two skills

Free. Download each one.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2Fa817a17d-0e4f-40d1-8b20-e0693a4a6ab8.png&w=1280&q=85>)

### Happy Wan Director

Turns a one-line idea into a shot-by-shot plan.

happy-wan-director.zip
ZIP

---



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F35719e1b-d7c4-404a-b73c-b4a90ca3bd7b.png&w=1280&q=85>)

### Credit Saver

Shows what each step costs before it runs, and drafts in low-res first.

higgsfield-credit-saver.skill
SKIL

## How to install these skills

Do this once.

- Download each .zip file to your local computer
- Do not extract
- Open the 'Settings' in Claude
- Find 'Customize' in the sidebar
- Click over at the 'Skills' tab and make sure 'Yours' is selected
- Click the '+Add' button and upload the entire .zip file
- You can turn on or off any skill you'd like to use or not use

CONNECT HIGGSFIELD TO CLAUDE

MCP connector. Do this once.

1
Go to Claude → Customize
In Claude Desktop or on claude.ai, go to Customize → Connectors.
2
Add a custom connector
Name it Higgsfield and paste the link:
https://mcp.higgsfield.ai/mcp
3
Connect and sign in
Click Add → Connect and sign in with your Higgsfield account.
Add Higgsfield in Claude

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/be2c4.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/54ec6.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/39792.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/07bf8.svg>)

[IMG](<https://static.higgsfield.ai/mcp/connect-tutorials/20261110/claude-install-poster.webp>)

<https://mcp.higgsfield.ai/mcp>

<https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Higgsfield&connectorUrl=https%3A%2F%2Fmcp.higgsfield.ai%2Fmcp>

---

## Happy Wan Director

What it does. You describe the video in one sentence. It splits the runtime into shots and writes each one with its lens, camera move, light and action. You see the whole plan before a credit is spent, and you can change any shot.

How it works. Happy Wan makes up to 45 seconds in one generation, in 1080p, with voices and music made together with the picture. The whole video is one generation, so there is nothing to stitch afterwards. It also means a weak plan gives you 45 weak seconds, which is why the plan comes first.

- 45 seconds in one generation
- 1080p with sound
- Up to 70 references

### How to prompt it

- Tell the story from start to finish in plain language. One sentence is enough to begin.
- Say how long you want it, up to 45 seconds.
- Attach a reference for anything that must look the same in every shot: a character, a product, a place. Say what each one is for.
- Be literal about physical things: who stands where, which way they move, what they hold.
- If you already have a shot in mind, say so. Otherwise the skill picks the camera.
- Read the plan before you approve it. Changing a line in the plan is free. Changing a render is not.

### Example asks

45 seconds. Two sword fighters on a wet rooftop at night. One disarms the other and walks away.

A paper boat rides a gutter stream into a storm drain. Hand-drawn 2D, 30 seconds.

Macro: a drop of ink falls into clear water and spreads. Slow motion, 20 seconds, no music.

A whale breaks through clouds above a city at sunrise. One continuous camera move.

## Credit Saver

What it does. It tells you what a step will cost in credits before it runs. It makes the drafts in low-res, and only the draft you pick goes to 1080p.

How it works. There are three stages: the estimate, the low-res drafts and the final render. A bad idea gets caught at the draft stage, where it costs a few credits and not a full render.

### How to prompt it

- Ask for the estimate first: "What will this plan cost to draft and to render?"
- Ask for two or three drafts of the same shot and compare them side by side.
- Tell it which draft you picked and ask for the 1080p render.

My take. Seeing the cost before anything runs makes me drop weak ideas early. The low-res drafts are where I make my mistakes now, which is exactly where I want them. I still watch the final render next to the draft I picked before I post it.

---

## How I run it, step by step

1. I write the brief. One sentence is enough. This one is a good first test.

~~~text
Error while loadingthe media...
Error while loadingthe media...
Use Happy Wan Director and Credit Saver. 45 seconds. A giant military robot and a deep-sea creature fight in an empty downtown street. The robot tears off the creature's glowing lure and throws it down. Shoot it as one continuous take from a tripod. Make it a 16:9 video in Happy Wan at 1080p. Plan the shots first, and tell me what it will cost before you generate anything.
~~~

<https://claude.ai/new?q=Use%20Happy%20Wan%20Director%20and%20Credit%20Saver.%2045%20seconds.%20A%20giant%20military%20robot%20and%20a%20deep-sea%20creature%20fight%20in%20an%20empty%20downtown%20street.%20The%20robot%20tears%20off%20the%20creature%27s%20glowing%20lure%20and%20throws%20it%20down.%20Shoot%20it%20as%20one%20continuous%20take%20from%20a%20tripod.%20Make%20it%20a%2016%3A9%20video%20in%20Happy%20Wan%20at%201080p.%20Plan%20the%20shots%20first%2C%20and%20tell%20me%20what%20it%20will%20cost%20before%20you%20generate%20anything.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2Fda365344-981a-47e5-9626-e7ae96e99214.png%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F8d47184e-1ece-454f-b4b1-52f243093862.png&model=claude-fable-5-2>

2. I check the cost, then draft. Credit Saver shows me what the plan will cost before it runs. I say go, and it makes the drafts in low-res.

The estimate comes first, then the low-res drafts of the same shot.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/242a8726-8439-4c33-80a0-b9e09c2128ab.mp4>)

3. I render the one I picked. Only that draft goes to 1080p. The whole video comes back as one generation, so there is nothing to stitch afterwards.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/55fc4692-7b63-40e3-af40-6cd62f20feea.mp4>)




## What a run costs

In my test, the same 45-second video was priced two ways: the usual way, and with both skills.

Same 45-second video

	

Credits




The usual way (two 1080p takes)

	

360




With both skills (two 480p drafts, one 1080p render)

	

270




Saved

	

90 (25%)

The saving comes from not rendering ideas that were never going to work. When my first idea is already right, I save less.

A full run, at 270 credits, is more than the Starter plan's 200 credits a month. Plus has 1,000, which is about three videos. Ultra has 3,000, which is about eleven.

My code HIGGSGIFT_75 takes up to 75% off a plan. This link opens the plans with the code applied, so there is nothing to type.

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

## Prompts to start from

Five starting points. Each one opens in Claude with my settings, or in the Higgsfield generator if you do not use Claude.

What do you want to create?
Fight scene
Animation
Cinematic video
Macro shots
VFX
0:00 / 0:00

A 45-second fight you can actually follow. Every hit is planned before anything is generated.

ERROR WHILE LOADING
THE MEDIA...

ERROR WHILE LOADING
THE MEDIA...

ERROR WHILE LOADING
THE MEDIA...

ERROR WHILE LOADING
THE MEDIA...

ERROR WHILE LOADING
THE MEDIA...

ERROR WHILE LOADING
THE MEDIA...

ERROR WHILE LOADING
THE MEDIA...

ERROR WHILE LOADING
THE MEDIA...

Generate with Happy Wan through the Higgsfield MCP.




REFERENCES: @Image 6 is TARO, full figure and close-up. @Image 1 is LIN. @Image 2 is MELIS. @Image 3 is the GUARDIAN; @Image 8 is its living face in close-up, this skin and these eyes in every shot. @Image 4 is LIN's BOW and ARROW. @Image 5 is MELIS's STAFF. Use only the characters and objects from these sheets and ignore their white studio backdrop; both views on a sheet are one character. @Image 7 is the LOCATION, the field of swords; the figures in it are the DEMONS. Keep every design exactly as in the references.




IMAX 65mm aesthetic, photorealistic live-action cinema, anamorphic lenses throughout. The thin white crescent of an eclipsed sun burns through the haze behind the action with a strong horizontal flare streak. Strictly asymmetric framing; handheld camera, constant visible shake in every shot; seventeen shots joined by hard cuts on movement; deep blood-rose and salmon grade, heavy dust haze, one bright accent, liquid gold, cutting through the red; natural film grain. Shots 1 to 7: slow, heavy, solemn. Slow motion only where a shot says so, still hand-held. CAMERA OF THE FIGHT, Shots 8 to 16: one operator with a long lens trapped inside a melee; a dirty, frightened camera that never composes; erratic found-footage shake on every frame. Attacker and target always share the frame. Hard, aggressive moves, each aimed at a fighter or a blow: it finds every blow late, overshoots, jerks back, loses the fighter, catches him again at the frame edge. A soft out-of-focus shoulder, hilt or veil always blocks a third of the picture; blades cross the lens and black it out. Two-frame crash zooms into a face; focus hunts, arrives late, slips again. Dust, clods and gold spray hit the glass and stay. Heavy motion blur on every pan; every impact slams the picture sideways and kicks it for 3-4 frames. Never a smooth, floating or stabilised move; every cut changes the shot size: wide, close-up, medium, detail in turn.




A field of swords under an eclipsed sun: a vast plain of cracked red clay, thousands of old rusted swords standing point-down in it, and three giant swords ten metres tall: one behind TARO on the left, one UPRIGHT and one LEANING on the archangels' side; the burning crescent high on the right. Far off in the haze stand the DEMONS, a silent audience. On the LEFT, TARO, a fallen archangel, two and a half metres tall: ivory skull-like death mask with empty eye sockets in a dark wine-red cowl; sunburst crown of long thin spikes of old dark gold behind his head; open rib cage of stained bone, a dark red heart beating inside; huge tattered wine-red mantle and long layered skirt that always hide his legs and feet. On the RIGHT, across a clear patch of bare clay, three archangels bar his way. MELIS, human-sized: white porcelain full-face mask, tall crimson velvet cap in a gilded crown-band, crimson velvet robes, gold STAFF as tall as he is, topped with a rayed gold ring. LIN, a young woman, human-sized: gilded visor with one engraved eye over the upper half of her face, long white veil, white coat, branch-limbed BOW of old gold as tall as she is, ARROWS of pale gold. The GUARDIAN, a beast as big as a draft horse, always on four legs: a living human-like face, not a mask (chalk-white skin, dry and cracked like old plaster, rust-brown stains around large wet black eyes that blink and look, a small gold sun on the forehead) in a round mane of long tan and brown quills; long legs of bleached driftwood and bone ending in clawed hands.

POWER, WEIGHT AND DAMAGE: TARO never touches anyone, never holds a weapon and never runs: heavy, unhurried. His magic is a dark RED LIQUID: each time, the heart in his open ribs clenches with a deep thud and a ring of air distortion bursts from him; the clay around him splits and a dark-red liquid wells up, thick and glossy like molten glass, glowing ember-red from inside; it does not fall but grows into TENDRILS, smooth ropes thick as an arm or a tree, that coil, whip and crush. The SPIRIT: a colossal six-armed horned eyeless giant, thirty metres tall, made only of the same glowing red liquid; it exists only from Shot 15, rises behind him and moves as his hand moves. MELIS casts with RUNES: rings of small glowing white-gold glyphs of an unknown script ignite around his hands and the STAFF and spin like halos. A PORTAL is a flat disc of such spinning runes around a swirl of gold haze, two to four metres wide: what enters one bursts out of another in the same instant; each lives a second and gutters out in sparks. Inside the archangels is liquid gold, heavy, slow as mercury; when one is broken only gold runs out: no torn flesh, no gore. TARO is never hit, wounded or knocked down: he leans out of a blow's way by a hand's width or stops it in the air, and never staggers or steps back. Every heavy impact throws a ring of air distortion, blows dust and clods outward, makes the ground jump.




Shot 1 (6s): ONE UNBROKEN TAKE: a hand-held PULL-BACK. Camera only ever travels BACKWARD: never forward, never a push-in, never a fly-through; everything shrinks away from the lens. Operator stumbling backward, found footage: uneven jerks, a lurch on every heartbeat, focus lost and found, never smooth. Start: extreme macro deep inside TARO's living heart, wet deep-red muscle, ridged walls and pale tendon cords edge to edge. A slow heavy double beat, thud-thud: on each beat walls clench and dark blood streams along them and past the lens; drops hit the glass and run down it. Chamber recedes; rim of a pale three-leaf valve enters from all four edges and shrinks, then wet mouth of a vessel does the same, and with no cut camera is outside in red daylight: vessel mouth shrinks mid-frame and around it appears the whole dark heart, beating between the stained ribs of TARO's open chest; still backing away, camera tilts up, late, to skull mask as he walks forward, slow and heavy.

Shot 2 (2s): Wide low angle from behind TARO, still at the same funeral pace, cowl and crown a dark soft shape in left foreground; far DEMONS in haze; across the clear patch the three archangels wait: MELIS in front, STAFF planted; GUARDIAN crouched low at one side; LIN at the other, ARROW on the string.

Shot 3 (4.5s): Extreme telephoto close-up, one unbroken full-frame move sliding across three pairs of eyes at right: GUARDIAN's wet black eyes blinking in rust-stained hollows; engraved eye of LIN's gilded visor; then black eye holes of MELIS's porcelain mask under the gilded crown-band, so tight that no mouth or chin is ever in frame; he speaks from behind the mask.

Shot 4 (4.5s): Low-angle medium close-up of TARO at left: he stops, tilts skull mask aside and answers, his voice so low that swords around him rattle in the ground and dust jumps on clay with every word.

Shot 5 (1.5s): Over-shoulder from behind MELIS, crimson cap and hood soft in right foreground, LIN sharp beyond: he barks one word without turning his head; in one movement she raises BOW and looses at TARO, far off; string snap jolts the frame.

Shot 6 (1.5s): Slow-motion close-up: TARO's huge open palm fills left foreground; ARROW streaks in from right and stops dead a hand's width from it, gold point shivering; heart thuds once, every sword rings; speed snaps back, ARROW drops.

Shot 7 (2.5s): Ground-level close-up past fallen ARROW on clay, up at TARO towering against the crescent: he lowers his hand, turns mask to the three and speaks, ARROW rattling with his words.

Shot 8 (1.5s): Medium shot of MELIS at right: he slams STAFF into clay, RUNES ignite and spin around his hands and the rayed ring, and all three strike at once: two PORTALS open mid-air, LIN looses an ARROW into one, GUARDIAN rips a tall cross-shaped sword out of clay on the run and leaps into the other; both are gone.

Shot 9 (2s): Extreme close-up, slow motion, razor-thin focus: TARO's skull mask in profile fills frame left; a small PORTAL opens beside his head and ARROW comes out, shaft flexing; he tilts his head back a hand's width and gold point glides past empty eye sockets a finger's width from the ivory, feathers brushing the cowl; the instant feathers clear his face, speed snaps back and ARROW is gone with a hiss.

Shot 10 (2s): Low medium two-shot, slow motion: a PORTAL opens at TARO's shoulder and GUARDIAN bursts out, swinging the cross-shaped sword flat at his neck; TARO sways back from the waist, hands at his sides, and pitted edge slides over mask a finger's width away, mask mirrored in passing steel; speed snaps back: blade buries itself in clay with an iron thud and GUARDIAN crashes past him through a row of small swords, snapping them.

Shot 11 (2.5s): Wide shot, slow motion: MELIS turns his hand and a PORTAL spins open in clay under TARO's feet; he drops through and falls out of a second PORTAL ten metres up in the red sky; from below MELIS fires a lance of white-gold light from STAFF; TARO turns mid-air and lance passes a hand's width from his open chest, its glare pouring over the mask; speed snaps back: he lands on his feet like a dropped statue, clay craters, a ring of dust.

Shot 12 (3s): Real-time close-up of dark heart in TARO's open ribs: it clenches with a deep thud; camera yanked back and up to a wide shot as clay splits around him and TENDRILS thick as trees erupt and tower ten metres over the field; GUARDIAN, bursting out of a new PORTAL at his back, is caught mid-air, coiled round and lifted; two-frame crash zoom into its face, lips pressed shut, black eyes wide; TENDRILS tighten, liquid gold bursts out between coils, and it is slammed onto clay so hard the ground craters.

Shot 13 (1.5s): Detail: liquid gold runs slowly down a glowing TENDRIL; camera slides down with it to the ground, where old blades rise out of cracked clay, edges smouldering ember-red, and turn until every point looks at LIN, small in the distance.

Shot 14 (3s): Medium long-lens shot running alongside LIN: she throws BOW down, wrenches a short rusted sword out of clay and runs at him; TARO's hand closes. First sword flies, she beats it aside; second tears the sword from her hands and spins her round; the rest strike one after another with heavy iron thuds, drive her back against the LEANING giant blade, straight through her coat and deep into its steel, nailing her upright; thin lines of liquid gold slide down the blades; her head drops forward and she hangs still.

Shot 15 (2.5s): Wide ground-level shot behind MELIS, small at right: he drives STAFF down and a dome of rune strands closes over him; far left TARO raises both hands: every TENDRIL on the field melts, streams back to him and rises behind him into the SPIRIT, its six arms spreading across the sky and blotting out the crescent; camera tilts up its whole height.

Shot 16 (2.5s): Low close shot from inside the dome, looking up past MELIS's crimson shoulder: TARO's hand turns over and one hand of the SPIRIT, bigger than a house, comes down from the sky. Half a second of slow motion at the hit: dome bursts into sparks of runes, STAFF snaps, rayed ring spinning past lens; then real time: fingers close on MELIS and squeeze, liquid gold pours out between them and rains on clay; hand opens and a heap of crimson velvet falls into a pool of gold.

Shot 17 (2s): Close-up, camera at last almost still, dust and gold on glass: TARO's skull mask, unscratched, turns slowly from the dead toward lens while behind him, soft, the SPIRIT comes apart and falls as a slow rain of glowing red sparks; specks of gold on the ivory; one deep heart thud.




Dialogue, all in English, exactly as written. Shot 3, MELIS, a brutal, rough, deep male voice, muffled by the mask: "You are not welcome here, Taro. Go back to where you came from." Shot 4, TARO, a monster's double voice: an abyssal sub-bass growl, a huge rumble under a dry rasping hiss, cavernous echo; slow, mocking, every word dragged out: "Long time no see, Melis. You haven't changed at all. Still the same old bore." Shot 5, MELIS, same voice, barked: "Lin." Shot 7, TARO, same growl, both sentences: "Well then. Let us begin." Each line is spoken once; the fight starts only after his last word and nobody speaks in it, only wordless roars.




Audio: NO MUSIC, no score, only diegetic sound. Opens on a loud double heartbeat heard from inside the heart and the wet rush of blood past the lens, then wind as camera comes out. Then faint ringing of thousands of blades, humming runes, a bowstring, a booming gallop, the deep liquid surge of red magic, heavy iron thuds, the SPIRIT's roar, then quiet, slow steps and the hiss of falling sparks.




PHYSICAL CONSTRAINTS: fixed scale throughout; one of each character, one STAFF, one BOW; TARO's heart stays inside his rib cage, does not glow and nobody touches it; MELIS's porcelain mask is a rigid shell, its lips never move; no mask or visor ever comes off; LIN shoots only in Shots 5 and 8; the dead stay where they fell; no text or subtitles on screen.

See all
Connect MCP
Copy prompt
Recreate in Claude

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/812d0565-2c86-40d3-8b93-4d2d8afe6abf.mp4>)

<https://claude.ai/new?q=Generate%20with%20Happy%20Wan%20through%20the%20Higgsfield%20MCP.%0A%0AREFERENCES%3A%20Image%206%20is%20TARO%2C%20full%20figure%20and%20close-up.%20Image%201%20is%20LIN.%20Image%202%20is%20MELIS.%20Image%203%20is%20the%20GUARDIAN%3B%20Image%208%20is%20its%20living%20face%20in%20close-up%2C%20this%20skin%20and%20these%20eyes%20in%20every%20shot.%20Image%204%20is%20LIN%27s%20BOW%20and%20ARROW.%20Image%205%20is%20MELIS%27s%20STAFF.%20Use%20only%20the%20characters%20and%20objects%20from%20these%20sheets%20and%20ignore%20their%20white%20studio%20backdrop%3B%20both%20views%20on%20a%20sheet%20are%20one%20character.%20Image%207%20is%20the%20LOCATION%2C%20the%20field%20of%20swords%3B%20the%20figures%20in%20it%20are%20the%20DEMONS.%20Keep%20every%20design%20exactly%20as%20in%20the%20references.%0A%0AIMAX%2065mm%20aesthetic%2C%20photorealistic%20live-action%20cinema%2C%20anamorphic%20lenses%20throughout.%20The%20thin%20white%20crescent%20of%20an%20eclipsed%20sun%20burns%20through%20the%20haze%20behind%20the%20action%20with%20a%20strong%20horizontal%20flare%20streak.%20Strictly%20asymmetric%20framing%3B%20handheld%20camera%2C%20constant%20visible%20shake%20in%20every%20shot%3B%20seventeen%20shots%20joined%20by%20hard%20cuts%20on%20movement%3B%20deep%20blood-rose%20and%20salmon%20grade%2C%20heavy%20dust%20haze%2C%20one%20bright%20accent%2C%20liquid%20gold%2C%20cutting%20through%20the%20red%3B%20natural%20film%20grain.%20Shots%201%20to%207%3A%20slow%2C%20heavy%2C%20solemn.%20Slow%20motion%20only%20where%20a%20shot%20says%20so%2C%20still%20hand-held.%20CAMERA%20OF%20THE%20FIGHT%2C%20Shots%208%20to%2016%3A%20one%20operator%20with%20a%20long%20lens%20trapped%20inside%20a%20melee%3B%20a%20dirty%2C%20frightened%20camera%20that%20never%20composes%3B%20erratic%20found-footage%20shake%20on%20every%20frame.%20Attacker%20and%20target%20always%20share%20the%20frame.%20Hard%2C%20aggressive%20moves%2C%20each%20aimed%20at%20a%20fighter%20or%20a%20blow%3A%20it%20finds%20every%20blow%20late%2C%20overshoots%2C%20jerks%20back%2C%20loses%20the%20fighter%2C%20catches%20him%20again%20at%20the%20frame%20edge.%20A%20soft%20out-of-focus%20shoulder%2C%20hilt%20or%20veil%20always%20blocks%20a%20third%20of%20the%20picture%3B%20blades%20cross%20the%20lens%20and%20black%20it%20out.%20Two-frame%20crash%20zooms%20into%20a%20face%3B%20focus%20hunts%2C%20arrives%20late%2C%20slips%20again.%20Dust%2C%20clods%20and%20gold%20spray%20hit%20the%20glass%20and%20stay.%20Heavy%20motion%20blur%20on%20every%20pan%3B%20every%20impact%20slams%20the%20picture%20sideways%20and%20kicks%20it%20for%203-4%20frames.%20Never%20a%20smooth%2C%20floating%20or%20stabilised%20move%3B%20every%20cut%20changes%20the%20shot%20size%3A%20wide%2C%20close-up%2C%20medium%2C%20detail%20in%20turn.%0A%0AA%20field%20of%20swords%20under%20an%20eclipsed%20sun%3A%20a%20vast%20plain%20of%20cracked%20red%20clay%2C%20thousands%20of%20old%20rusted%20swords%20standing%20point-down%20in%20it%2C%20and%20three%20giant%20swords%20ten%20metres%20tall%3A%20one%20behind%20TARO%20on%20the%20left%2C%20one%20UPRIGHT%20and%20one%20LEANING%20on%20the%20archangels%27%20side%3B%20the%20burning%20crescent%20high%20on%20the%20right.%20Far%20off%20in%20the%20haze%20stand%20the%20DEMONS%2C%20a%20silent%20audience.%20On%20the%20LEFT%2C%20TARO%2C%20a%20fallen%20archangel%2C%20two%20and%20a%20half%20metres%20tall%3A%20ivory%20skull-like%20death%20mask%20with%20empty%20eye%20sockets%20in%20a%20dark%20wine-red%20cowl%3B%20sunburst%20crown%20of%20long%20thin%20spikes%20of%20old%20dark%20gold%20behind%20his%20head%3B%20open%20rib%20cage%20of%20stained%20bone%2C%20a%20dark%20red%20heart%20beating%20inside%3B%20huge%20tattered%20wine-red%20mantle%20and%20long%20layered%20skirt%20that%20always%20hide%20his%20legs%20and%20feet.%20On%20the%20RIGHT%2C%20across%20a%20clear%20patch%20of%20bare%20clay%2C%20three%20archangels%20bar%20his%20way.%20MELIS%2C%20human-sized%3A%20white%20porcelain%20full-face%20mask%2C%20tall%20crimson%20velvet%20cap%20in%20a%20gilded%20crown-band%2C%20crimson%20velvet%20robes%2C%20gold%20STAFF%20as%20tall%20as%20he%20is%2C%20topped%20with%20a%20rayed%20gold%20ring.%20LIN%2C%20a%20young%20woman%2C%20human-sized%3A%20gilded%20visor%20with%20one%20engraved%20eye%20over%20the%20upper%20half%20of%20her%20face%2C%20long%20white%20veil%2C%20white%20coat%2C%20branch-limbed%20BOW%20of%20old%20gold%20as%20tall%20as%20she%20is%2C%20ARROWS%20of%20pale%20gold.%20The%20GUARDIAN%2C%20a%20beast%20as%20big%20as%20a%20draft%20horse%2C%20always%20on%20four%20legs%3A%20a%20living%20human-like%20face%2C%20not%20a%20mask%20(chalk-white%20skin%2C%20dry%20and%20cracked%20like%20old%20plaster%2C%20rust-brown%20stains%20around%20large%20wet%20black%20eyes%20that%20blink%20and%20look%2C%20a%20small%20gold%20sun%20on%20the%20forehead)%20in%20a%20round%20mane%20of%20long%20tan%20and%20brown%20quills%3B%20long%20legs%20of%20bleached%20driftwood%20and%20bone%20ending%20in%20clawed%20hands.%0APOWER%2C%20WEIGHT%20AND%20DAMAGE%3A%20TARO%20never%20touches%20anyone%2C%20never%20holds%20a%20weapon%20and%20never%20runs%3A%20heavy%2C%20unhurried.%20His%20magic%20is%20a%20dark%20RED%20LIQUID%3A%20each%20time%2C%20the%20heart%20in%20his%20open%20ribs%20clenches%20with%20a%20deep%20thud%20and%20a%20ring%20of%20air%20distortion%20bursts%20from%20him%3B%20the%20clay%20around%20him%20splits%20and%20a%20dark-red%20liquid%20wells%20up%2C%20thick%20and%20glossy%20like%20molten%20glass%2C%20glowing%20ember-red%20from%20inside%3B%20it%20does%20not%20fall%20but%20grows%20into%20TENDRILS%2C%20smooth%20ropes%20thick%20as%20an%20arm%20or%20a%20tree%2C%20that%20coil%2C%20whip%20and%20crush.%20The%20SPIRIT%3A%20a%20colossal%20six-armed%20horned%20eyeless%20giant%2C%20thirty%20metres%20tall%2C%20made%20only%20of%20the%20same%20glowing%20red%20liquid%3B%20it%20exists%20only%20from%20Shot%2015%2C%20rises%20behind%20him%20and%20moves%20as%20his%20hand%20moves.%20MELIS%20casts%20with%20RUNES%3A%20rings%20of%20small%20glowing%20white-gold%20glyphs%20of%20an%20unknown%20script%20ignite%20around%20his%20hands%20and%20the%20STAFF%20and%20spin%20like%20halos.%20A%20PORTAL%20is%20a%20flat%20disc%20of%20such%20spinning%20runes%20around%20a%20swirl%20of%20gold%20haze%2C%20two%20to%20four%20metres%20wide%3A%20what%20enters%20one%20bursts%20out%20of%20another%20in%20the%20same%20instant%3B%20each%20lives%20a%20second%20and%20gutters%20out%20in%20sparks.%20Inside%20the%20archangels%20is%20liquid%20gold%2C%20heavy%2C%20slow%20as%20mercury%3B%20when%20one%20is%20broken%20only%20gold%20runs%20out%3A%20no%20torn%20flesh%2C%20no%20gore.%20TARO%20is%20never%20hit%2C%20wounded%20or%20knocked%20down%3A%20he%20leans%20out%20of%20a%20blow%27s%20way%20by%20a%20hand%27s%20width%20or%20stops%20it%20in%20the%20air%2C%20and%20never%20staggers%20or%20steps%20back.%20Every%20heavy%20impact%20throws%20a%20ring%20of%20air%20distortion%2C%20blows%20dust%20and%20clods%20outward%2C%20makes%20the%20ground%20jump.%0A%0AShot%201%20(6s)%3A%20ONE%20UNBROKEN%20TAKE%3A%20a%20hand-held%20PULL-BACK.%20Camera%20only%20ever%20travels%20BACKWARD%3A%20never%20forward%2C%20never%20a%20push-in%2C%20never%20a%20fly-through%3B%20everything%20shrinks%20away%20from%20the%20lens.%20Operator%20stumbling%20backward%2C%20found%20footage%3A%20uneven%20jerks%2C%20a%20lurch%20on%20every%20heartbeat%2C%20focus%20lost%20and%20found%2C%20never%20smooth.%20Start%3A%20extreme%20macro%20deep%20inside%20TARO%27s%20living%20heart%2C%20wet%20deep-red%20muscle%2C%20ridged%20walls%20and%20pale%20tendon%20cords%20edge%20to%20edge.%20A%20slow%20heavy%20double%20beat%2C%20thud-thud%3A%20on%20each%20beat%20walls%20clench%20and%20dark%20blood%20streams%20along%20them%20and%20past%20the%20lens%3B%20drops%20hit%20the%20glass%20and%20run%20down%20it.%20Chamber%20recedes%3B%20rim%20of%20a%20pale%20three-leaf%20valve%20enters%20from%20all%20four%20edges%20and%20shrinks%2C%20then%20wet%20mouth%20of%20a%20vessel%20does%20the%20same%2C%20and%20with%20no%20cut%20camera%20is%20outside%20in%20red%20daylight%3A%20vessel%20mouth%20shrinks%20mid-frame%20and%20around%20it%20appears%20the%20whole%20dark%20heart%2C%20beating%20between%20the%20stained%20ribs%20of%20TARO%27s%20open%20chest%3B%20still%20backing%20away%2C%20camera%20tilts%20up%2C%20late%2C%20to%20skull%20mask%20as%20he%20walks%20forward%2C%20slow%20and%20heavy.%0AShot%202%20(2s)%3A%20Wide%20low%20angle%20from%20behind%20TARO%2C%20still%20at%20the%20same%20funeral%20pace%2C%20cowl%20and%20crown%20a%20dark%20soft%20shape%20in%20left%20foreground%3B%20far%20DEMONS%20in%20haze%3B%20across%20the%20clear%20patch%20the%20three%20archangels%20wait%3A%20MELIS%20in%20front%2C%20STAFF%20planted%3B%20GUARDIAN%20crouched%20low%20at%20one%20side%3B%20LIN%20at%20the%20other%2C%20ARROW%20on%20the%20string.%0AShot%203%20(4.5s)%3A%20Extreme%20telephoto%20close-up%2C%20one%20unbroken%20full-frame%20move%20sliding%20across%20three%20pairs%20of%20eyes%20at%20right%3A%20GUARDIAN%27s%20wet%20black%20eyes%20blinking%20in%20rust-stained%20hollows%3B%20engraved%20eye%20of%20LIN%27s%20gilded%20visor%3B%20then%20black%20eye%20holes%20of%20MELIS%27s%20porcelain%20mask%20under%20the%20gilded%20crown-band%2C%20so%20tight%20that%20no%20mouth%20or%20chin%20is%20ever%20in%20frame%3B%20he%20speaks%20from%20behind%20the%20mask.%0AShot%204%20(4.5s)%3A%20Low-angle%20medium%20close-up%20of%20TARO%20at%20left%3A%20he%20stops%2C%20tilts%20skull%20mask%20aside%20and%20answers%2C%20his%20voice%20so%20low%20that%20swords%20around%20him%20rattle%20in%20the%20ground%20and%20dust%20jumps%20on%20clay%20with%20every%20word.%0AShot%205%20(1.5s)%3A%20Over-shoulder%20from%20behind%20MELIS%2C%20crimson%20cap%20and%20hood%20soft%20in%20right%20foreground%2C%20LIN%20sharp%20beyond%3A%20he%20barks%20one%20word%20without%20turning%20his%20head%3B%20in%20one%20movement%20she%20raises%20BOW%20and%20looses%20at%20TARO%2C%20far%20off%3B%20string%20snap%20jolts%20the%20frame.%0AShot%206%20(1.5s)%3A%20Slow-motion%20close-up%3A%20TARO%27s%20huge%20open%20palm%20fills%20left%20foreground%3B%20ARROW%20streaks%20in%20from%20right%20and%20stops%20dead%20a%20hand%27s%20width%20from%20it%2C%20gold%20point%20shivering%3B%20heart%20thuds%20once%2C%20every%20sword%20rings%3B%20speed%20snaps%20back%2C%20ARROW%20drops.%0AShot%207%20(2.5s)%3A%20Ground-level%20close-up%20past%20fallen%20ARROW%20on%20clay%2C%20up%20at%20TARO%20towering%20against%20the%20crescent%3A%20he%20lowers%20his%20hand%2C%20turns%20mask%20to%20the%20three%20and%20speaks%2C%20ARROW%20rattling%20with%20his%20words.%0AShot%208%20(1.5s)%3A%20Medium%20shot%20of%20MELIS%20at%20right%3A%20he%20slams%20STAFF%20into%20clay%2C%20RUNES%20ignite%20and%20spin%20around%20his%20hands%20and%20the%20rayed%20ring%2C%20and%20all%20three%20strike%20at%20once%3A%20two%20PORTALS%20open%20mid-air%2C%20LIN%20looses%20an%20ARROW%20into%20one%2C%20GUARDIAN%20rips%20a%20tall%20cross-shaped%20sword%20out%20of%20clay%20on%20the%20run%20and%20leaps%20into%20the%20other%3B%20both%20are%20gone.%0AShot%209%20(2s)%3A%20Extreme%20close-up%2C%20slow%20motion%2C%20razor-thin%20focus%3A%20TARO%27s%20skull%20mask%20in%20profile%20fills%20frame%20left%3B%20a%20small%20PORTAL%20opens%20beside%20his%20head%20and%20ARROW%20comes%20out%2C%20shaft%20flexing%3B%20he%20tilts%20his%20head%20back%20a%20hand%27s%20width%20and%20gold%20point%20glides%20past%20empty%20eye%20sockets%20a%20finger%27s%20width%20from%20the%20ivory%2C%20feathers%20brushing%20the%20cowl%3B%20the%20instant%20feathers%20clear%20his%20face%2C%20speed%20snaps%20back%20and%20ARROW%20is%20gone%20with%20a%20hiss.%0AShot%2010%20(2s)%3A%20Low%20medium%20two-shot%2C%20slow%20motion%3A%20a%20PORTAL%20opens%20at%20TARO%27s%20shoulder%20and%20GUARDIAN%20bursts%20out%2C%20swinging%20the%20cross-shaped%20sword%20flat%20at%20his%20neck%3B%20TARO%20sways%20back%20from%20the%20waist%2C%20hands%20at%20his%20sides%2C%20and%20pitted%20edge%20slides%20over%20mask%20a%20finger%27s%20width%20away%2C%20mask%20mirrored%20in%20passing%20steel%3B%20speed%20snaps%20back%3A%20blade%20buries%20itself%20in%20clay%20with%20an%20iron%20thud%20and%20GUARDIAN%20crashes%20past%20him%20through%20a%20row%20of%20small%20swords%2C%20snapping%20them.%0AShot%2011%20(2.5s)%3A%20Wide%20shot%2C%20slow%20motion%3A%20MELIS%20turns%20his%20hand%20and%20a%20PORTAL%20spins%20open%20in%20clay%20under%20TARO%27s%20feet%3B%20he%20drops%20through%20and%20falls%20out%20of%20a%20second%20PORTAL%20ten%20metres%20up%20in%20the%20red%20sky%3B%20from%20below%20MELIS%20fires%20a%20lance%20of%20white-gold%20light%20from%20STAFF%3B%20TARO%20turns%20mid-air%20and%20lance%20passes%20a%20hand%27s%20width%20from%20his%20open%20chest%2C%20its%20glare%20pouring%20over%20the%20mask%3B%20speed%20snaps%20back%3A%20he%20lands%20on%20his%20feet%20like%20a%20dropped%20statue%2C%20clay%20craters%2C%20a%20ring%20of%20dust.%0AShot%2012%20(3s)%3A%20Real-time%20close-up%20of%20dark%20heart%20in%20TARO%27s%20open%20ribs%3A%20it%20clenches%20with%20a%20deep%20thud%3B%20camera%20yanked%20back%20and%20up%20to%20a%20wide%20shot%20as%20clay%20splits%20around%20him%20and%20TENDRILS%20thick%20as%20trees%20erupt%20and%20tower%20ten%20metres%20over%20the%20field%3B%20GUARDIAN%2C%20bursting%20out%20of%20a%20new%20PORTAL%20at%20his%20back%2C%20is%20caught%20mid-air%2C%20coiled%20round%20and%20lifted%3B%20two-frame%20crash%20zoom%20into%20its%20face%2C%20lips%20pressed%20shut%2C%20black%20eyes%20wide%3B%20TENDRILS%20tighten%2C%20liquid%20gold%20bursts%20out%20between%20coils%2C%20and%20it%20is%20slammed%20onto%20clay%20so%20hard%20the%20ground%20craters.%0AShot%2013%20(1.5s)%3A%20Detail%3A%20liquid%20gold%20runs%20slowly%20down%20a%20glowing%20TENDRIL%3B%20camera%20slides%20down%20with%20it%20to%20the%20ground%2C%20where%20old%20blades%20rise%20out%20of%20cracked%20clay%2C%20edges%20smouldering%20ember-red%2C%20and%20turn%20until%20every%20point%20looks%20at%20LIN%2C%20small%20in%20the%20distance.%0AShot%2014%20(3s)%3A%20Medium%20long-lens%20shot%20running%20alongside%20LIN%3A%20she%20throws%20BOW%20down%2C%20wrenches%20a%20short%20rusted%20sword%20out%20of%20clay%20and%20runs%20at%20him%3B%20TARO%27s%20hand%20closes.%20First%20sword%20flies%2C%20she%20beats%20it%20aside%3B%20second%20tears%20the%20sword%20from%20her%20hands%20and%20spins%20her%20round%3B%20the%20rest%20strike%20one%20after%20another%20with%20heavy%20iron%20thuds%2C%20drive%20her%20back%20against%20the%20LEANING%20giant%20blade%2C%20straight%20through%20her%20coat%20and%20deep%20into%20its%20steel%2C%20nailing%20her%20upright%3B%20thin%20lines%20of%20liquid%20gold%20slide%20down%20the%20blades%3B%20her%20head%20drops%20forward%20and%20she%20hangs%20still.%0AShot%2015%20(2.5s)%3A%20Wide%20ground-level%20shot%20behind%20MELIS%2C%20small%20at%20right%3A%20he%20drives%20STAFF%20down%20and%20a%20dome%20of%20rune%20strands%20closes%20over%20him%3B%20far%20left%20TARO%20raises%20both%20hands%3A%20every%20TENDRIL%20on%20the%20field%20melts%2C%20streams%20back%20to%20him%20and%20rises%20behind%20him%20into%20the%20SPIRIT%2C%20its%20six%20arms%20spreading%20across%20the%20sky%20and%20blotting%20out%20the%20crescent%3B%20camera%20tilts%20up%20its%20whole%20height.%0AShot%2016%20(2.5s)%3A%20Low%20close%20shot%20from%20inside%20the%20dome%2C%20looking%20up%20past%20MELIS%27s%20crimson%20shoulder%3A%20TARO%27s%20hand%20turns%20over%20and%20one%20hand%20of%20the%20SPIRIT%2C%20bigger%20than%20a%20house%2C%20comes%20down%20from%20the%20sky.%20Half%20a%20second%20of%20slow%20motion%20at%20the%20hit%3A%20dome%20bursts%20into%20sparks%20of%20runes%2C%20STAFF%20snaps%2C%20rayed%20ring%20spinning%20past%20lens%3B%20then%20real%20time%3A%20fingers%20close%20on%20MELIS%20and%20squeeze%2C%20liquid%20gold%20pours%20out%20between%20them%20and%20rains%20on%20clay%3B%20hand%20opens%20and%20a%20heap%20of%20crimson%20velvet%20falls%20into%20a%20pool%20of%20gold.%0AShot%2017%20(2s)%3A%20Close-up%2C%20camera%20at%20last%20almost%20still%2C%20dust%20and%20gold%20on%20glass%3A%20TARO%27s%20skull%20mask%2C%20unscratched%2C%20turns%20slowly%20from%20the%20dead%20toward%20lens%20while%20behind%20him%2C%20soft%2C%20the%20SPIRIT%20comes%20apart%20and%20falls%20as%20a%20slow%20rain%20of%20glowing%20red%20sparks%3B%20specks%20of%20gold%20on%20the%20ivory%3B%20one%20deep%20heart%20thud.%0A%0ADialogue%2C%20all%20in%20English%2C%20exactly%20as%20written.%20Shot%203%2C%20MELIS%2C%20a%20brutal%2C%20rough%2C%20deep%20male%20voice%2C%20muffled%20by%20the%20mask%3A%20%22You%20are%20not%20welcome%20here%2C%20Taro.%20Go%20back%20to%20where%20you%20came%20from.%22%20Shot%204%2C%20TARO%2C%20a%20monster%27s%20double%20voice%3A%20an%20abyssal%20sub-bass%20growl%2C%20a%20huge%20rumble%20under%20a%20dry%20rasping%20hiss%2C%20cavernous%20echo%3B%20slow%2C%20mocking%2C%20every%20word%20dragged%20out%3A%20%22Long%20time%20no%20see%2C%20Melis.%20You%20haven%27t%20changed%20at%20all.%20Still%20the%20same%20old%20bore.%22%20Shot%205%2C%20MELIS%2C%20same%20voice%2C%20barked%3A%20%22Lin.%22%20Shot%207%2C%20TARO%2C%20same%20growl%2C%20both%20sentences%3A%20%22Well%20then.%20Let%20us%20begin.%22%20Each%20line%20is%20spoken%20once%3B%20the%20fight%20starts%20only%20after%20his%20last%20word%20and%20nobody%20speaks%20in%20it%2C%20only%20wordless%20roars.%0A%0AAudio%3A%20NO%20MUSIC%2C%20no%20score%2C%20only%20diegetic%20sound.%20Opens%20on%20a%20loud%20double%20heartbeat%20heard%20from%20inside%20the%20heart%20and%20the%20wet%20rush%20of%20blood%20past%20the%20lens%2C%20then%20wind%20as%20camera%20comes%20out.%20Then%20faint%20ringing%20of%20thousands%20of%20blades%2C%20humming%20runes%2C%20a%20bowstring%2C%20a%20booming%20gallop%2C%20the%20deep%20liquid%20surge%20of%20red%20magic%2C%20heavy%20iron%20thuds%2C%20the%20SPIRIT%27s%20roar%2C%20then%20quiet%2C%20slow%20steps%20and%20the%20hiss%20of%20falling%20sparks.%0A%0APHYSICAL%20CONSTRAINTS%3A%20fixed%20scale%20throughout%3B%20one%20of%20each%20character%2C%20one%20STAFF%2C%20one%20BOW%3B%20TARO%27s%20heart%20stays%20inside%20his%20rib%20cage%2C%20does%20not%20glow%20and%20nobody%20touches%20it%3B%20MELIS%27s%20porcelain%20mask%20is%20a%20rigid%20shell%2C%20its%20lips%20never%20move%3B%20no%20mask%20or%20visor%20ever%20comes%20off%3B%20LIN%20shoots%20only%20in%20Shots%205%20and%208%3B%20the%20dead%20stay%20where%20they%20fell%3B%20no%20text%20or%20subtitles%20on%20screen.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F9ec90305-d235-4624-9667-752d23694bbf.png%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2Fbeac0463-9013-40df-bcad-b727d60e5633.png%0A-%20Image%203%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F35a74d7f-a8dc-47cc-a625-f5be5ea50f2d.png%0A-%20Image%204%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2Fe0bd338b-4f2b-4237-b611-54324623697f.png%0A-%20Image%205%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F8560b610-3bbb-43d5-b04e-3cf4df126a3c.png%0A-%20Image%206%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2Fbb5c441f-3d19-441e-9382-88eac4ca2d8d.png%0A-%20Image%207%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F6a41ba22-5146-4bed-a7c1-8f82e7018596.png%0A-%20Image%208%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F90ec0b59-dff9-49b6-90ae-935fcb41bad9.jpg&model=claude-fable-5-2>

## Questions

### Does a low-res draft make the final video worse?

No. The draft is only there to help you choose. The one you pick gets rendered fresh at 1080p, so none of the low-res look carries over. Just remember the final is a new render, not an upscale, so small things can change. Watch it once before you post.

### A normal prompt was blocked by the safety filter. What now?

Usually you get your credits back automatically. On most models the tile will say "Credits refunded". If you think the filter got it wrong, contact Higgsfield through their Trust page with the time, the model and your prompt. Don't try to trick the filter into letting it through, though. That's against the Terms of Use.

### Can I do this on my phone?

Reading and planning, yes. I'd do the setup on a computer, though, since you're uploading the two .zip files in Claude's settings.

### Where do I enter HIGGSGIFT_75?

You don't have to type it anywhere. This link applies it for you and takes you straight to the plans. It's limited to 1,000 uses, so if the discount doesn't show at checkout, they've all been used.

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

## The short version

- Plan the whole video before you generate anything.
- Test ideas on low-res drafts, where a mistake is cheap.
- Render one take: the one you picked.

That's everything I've got. Made something with these? Tag me so I can see it.

### Happy Wan Director and Credit Saver

Two free skills for Claude, made for Higgsfield.

happy-wan-director.zip
ZIP

higgsfield-credit-saver.skill
SKIL

BOTH SKILLS ARE FREE
Get the skills

<https://higgsfield.ai/mcp>
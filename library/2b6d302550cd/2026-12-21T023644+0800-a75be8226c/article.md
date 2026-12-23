# How to build an animated agency website with Claude and Higgsfield

https://higgsfield.ai/@kyleslyf/blogs/how-to-build-an-animated-agency-website-with-claude-and-higgsfield

MANIA is a made-up marketing agency with a real homepage. A blue monster hops in a looping hero video, three ten-second street clips play with sound, and the client work sits on a ring you can drag.

See it live: mania-agency.higgsfield.app

<https://mania-agency.higgsfield.app/>

Higgsfield gave me a promo code for you: HIGGSGIFT_75 gets you up to 75% off. It only works for the first 1,000 users.

I designed and built it by talking to Claude. Every image and video was generated in Higgsfield. The design took one afternoon, the build took another, and the whole project used 259.25 credits: 67.25 on images and 192 on video.

This guide goes through it in order. Each checkpoint has the request I typed to Claude, the prompt it wrote, the result, and what I changed next. My requests are lightly edited for spelling and length. The prompts are exactly as they were sent.

The finished hero, running in the browser

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_32Q74y5oIEEW1pwNjdDh0dpMrvE/ede2aa31-2644-439d-b057-863d5b6011c9.mp4>)

Here's what we'll cover:

- Getting a full page design from one brief
- Designing a mascot before generating any scenes with it
- Turning that mascot into a hero that reads at thumbnail size
- Turning the design into a responsive site
- Making a looping hero video and three clips with sound in Happy Wan
- Compressing everything and putting it online

## How the workflow is set up

Claude does the work through the Higgsfield MCP. It lets Claude generate images and video, cut out backgrounds, extend images and host the site.

I describe what I want in plain words. Claude turns that into a full prompt, generates the result and places it in the design. I look at it and say what to change.

Checkpoint

	

What was made

	

Higgsfield tools

	

Credits




1. First design

	

15 images and a full page

	

Nano Banana 3

	

10.25




2. Mascot

	

27 images, 1 cut-out

	

Nano Banana 3, Background Remover

	

20.5




3. Hero

	

23 images, 6 cut-outs, 1 extended image

	

Nano Banana 3, Background Remover, Outpaint

	

25.25




4. Rest of the page

	

12 images, 2 extended images

	

Nano Banana 3, Outpaint

	

11.25




5. Code

	

Responsive site

	

None

	

0




6. Hero loop

	

1 video, 8 seconds

	

Happy Wan

	

32




7. Street clips

	

4 videos, 10 seconds each, 3 used

	

Happy Wan

	

160




8. Launch

	

Compressed files and a live site

	

Website hosting

	

0

An image costs 0.75 credits at 2K and 0.5 at 1K. A ten-second 1080p video with sound costs 40. That difference shaped the whole process: get the stills right first, because each one is far cheaper to change than the video made from it.

## Before you start: add the skill

A skill is a folder of instructions that Claude reads when a job needs it. This one is called wow-sites. It covers how to prompt Nano Banana 3 for website images, how to prompt Happy Wan for video, and how to put the finished site online with Higgsfield.

wow-sites.zip
ZIP

- In the Claude app: turn on code execution and file creation in Settings, under Capabilities. Then open Plugins in the sidebar, click Add, and upload the zip. If you see Customize instead of Plugins, go to Customize, then Skills, and upload it there.
- In Claude Code: unzip it and move the wow-sites folder into ~/.claude/skills. You can then call it by typing /wow-sites.
- Connect Higgsfield to Claude, so it can make the images and videos and put the site online.

To use it, mention it in your request: "Use the wow-sites skill for the image prompts."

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

[VIDEO](<https://static.higgsfield.ai/mcp/connect-tutorials/20261110/claude-install.mp4>)

[IMG](<https://static.higgsfield.ai/mcp/connect-tutorials/20261110/claude-install-poster.webp>)

<https://mcp.higgsfield.ai/mcp>

<https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Higgsfield&connectorUrl=https%3A%2F%2Fmcp.higgsfield.ai%2Fmcp>

## Checkpoint 1: the first design from one brief

The first request covers the size, the grid, the hero idea and the order of the sections. Video is left for later on purpose.

Request to Claude:

~~~text
Use the Higgsfield MCP to generate a web design for a marketing agency called MANIA. 

The hero is a looping video of a giant monster fighting a robot in New York. It's sticky, and the first parts of the content scroll on top of it with a scrim. The content is about helping brands stand out and grab attention.

Then it goes into normal website sections about brands, creators and what we do, then a cool footer area with some subtle image parallax. Nano Banana 3 for images. We can focus on video later.
~~~

<https://claude.ai/new?q=Use%20the%20Higgsfield%20MCP%20to%20generate%20a%20web%20design%20for%20a%20marketing%20agency%20called%20MANIA.%20%0A%0AThe%20hero%20is%20a%20looping%20video%20of%20a%20giant%20monster%20fighting%20a%20robot%20in%20New%20York.%20It%27s%20sticky%2C%20and%20the%20first%20parts%20of%20the%20content%20scroll%20on%20top%20of%20it%20with%20a%20scrim.%20The%20content%20is%20about%20helping%20brands%20stand%20out%20and%20grab%20attention.%0A%0AThen%20it%20goes%20into%20normal%20website%20sections%20about%20brands%2C%20creators%20and%20what%20we%20do%2C%20then%20a%20cool%20footer%20area%20with%20some%20subtle%20image%20parallax.%20Nano%20Banana%203%20for%20images.%20We%20can%20focus%20on%20video%20later.&model=claude-fable-5-2>

Nano Banana 3 prompt, hero image (16:9, 2K):

~~~text
Cinematic wide film still, night in Manhattan: a colossal reptilian kaiju with jagged dorsal plates locked in combat with a towering battle-worn mech robot in the middle of a Times Square style intersection. Giant LED billboards glow hot red-orange and white around them, reflecting on rain-soaked streets, sparks and debris mid-air, smoke and steam drifting, tiny yellow taxis and crowds far below for scale. Low camera angle looking up, anamorphic lens, shallow haze, high contrast, deep blacks, moody teal shadows with signal-orange highlights. Billboards are blank glowing panels with no readable text or logos. Photoreal blockbuster VFX quality, 35mm film grain.
~~~

Nano Banana 3 prompt, rooftops for the footer parallax (21:9, 2K):

~~~text
Foreground layer for a parallax scene: a row of dark New York rooftops in silhouette with old wooden water towers, antennas, AC units and a fire escape, seen at night with a faint red-orange rim light on the edges, isolated on a fully transparent background, only the rooftops filling the bottom 40 percent of the frame, everything above is transparent. Photoreal.
~~~

First result: 15 images placed in a complete homepage

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32Q74y5oIEEW1pwNjdDh0dpMrvE%2F645315b8-d46a-44bd-b5be-2b5cbf2af17e.jpg&w=1280&q=85>)

- Works: the big condensed headlines, and the rooftops layer, which came back as a transparent PNG and is still in the final site.
- To fix: the monster and the robot both look too close to characters from existing films.
- To fix: a fight scene looks exciting but doesn't say anything about marketing.

## Checkpoint 2: design the mascot first

Claude redesigned both fighters as original characters, each with its own reference sheet, then put them back into the scenes.



Second cast: original designs, still a fight

They were original, but I wanted a character that could stand for the brand.

Request to Claude:

I like the idea of a brand mascot fighting something, almost like a metaphor. Can we make the MANIA monster a big blue fluffy monster?



### The shortcut: one prompt to the finished design

I got from this first MANI to the final page by hand, one change at a time. Once it was done, I wrote everything I'd learned into a single prompt. Attach the MANI image above, and Claude builds the whole page around him.

One prompt for Claude:

~~~text
I've attached the first version of my mascot, MANI. Redesign the whole MANIA homepage around him and build it as a website, in one go.

Use the wow-sites skill for writing the image prompts only. Where the skill and this brief disagree, follow this brief. Make the images with Nano Banana 3 on the Higgsfield MCP, and use Higgsfield's background remover for cut-outs. Build the page as one static site in plain HTML, CSS and JavaScript, with real text and separate image layers. The measurements below are for a 1512px wide screen, where the whole page is 6221px tall. Look at every image before you place it.

THE IDEA
MANI doesn't fight anyone. He takes over a dull city by pasting loud posters across it. That's what the agency does for brands.

STEP 1: FIX THE MASCOT (4:5, 2K, attached image as reference)
Keep the blue fur, the friendly mood and the toothy grin. Change the rest: one tall, rounded bean shape, with the head running straight into the body, smooth fur where ears and a nose would be, and blue fur all the way to the top of his head. Long, shaggy sky-blue fur with deeper blue shadows. Two big round white eyes with grey-blue irises, set close together, heavy dark-blue brows, a wide grin with small, flat, blunt teeth. Leathery grey-blue fingers and toes, short legs, a long furry tail. He carries a wallpaper-pasting brush: a wide head of straw bristles on a thick wooden handle about as long as his arm. He should look like a real animatronic film costume photographed on a set, not a cartoon. Use this image as the reference for every other picture of him.

STEP 2: MAKE THE OTHER IMAGES
Scenes with MANI, 2K, photoreal, no readable text:
- Hero (3:2): MANI front-on and centred from the knees up on a dark stage at night, smiling at camera. He's big in the frame, with his head near the top. He holds two paste brushes, one resting on each shoulder, so the bristle heads stick up either side of his head in a V. His fists are at shoulder height, out to the sides, so his chest and belly are clear. Directly behind him, one wide, plain violet billboard (#7B2FF7) with a soft, dusky glow and nothing on it. One stage spotlight on the floor at the far left and one at the far right, beams angled up through haze. He's the brightest thing in the picture. Everything else falls away into deep grape purple, with a dark stage floor either side of him. Then make a cut-out of MANI and his brushes from this exact image.
- Street (3:2): dusk on a New York street. MANI sits on the roof of a yellow taxi, waving, with a paste brush in his lap. Behind him, a brick wall covered in torn violet and lime posters. Real people around the taxi laugh and film him. In the near foreground, out of focus, two people hold up phones with him on the screens. The taxi bonnet and everything below it fall into shadow.
- Skyline (4:3): Manhattan at night. MANI sits on top of a skyscraper in the centre, brush over his shoulder, tail hanging down. A ribbon of violet and lime posters winds round his building and a few others. He's about a third of the picture's height, in the lower half, with the ribbon clearly visible below his feet. The top half is empty, dark blue-purple sky.
- Rooftops (21:9, transparent background): a dark row of brick rooftops with a wooden water tower at each end and a low gap in the middle.

Client work for made-up brands, 3:4, 1K, bright and realistic:
- VOLTA: a huge city billboard at dusk, orange running shoe on electric blue, with the word VOLTA
- HALCYON: a laughing blonde woman in a cream shirt with an iced coffee on a sunny street
- BRUTE: three energy drink cans in black, hot pink and yellow on a pink background
- Creator: a dark-haired woman in a bright VOLTA jacket filming herself with a ring light at home
- NOVA/TV: a glowing violet bus-shelter poster on a wet street at night
- BRUTE: a skater in an acid-yellow BRUTE hoodie holding a can, blue sky
- A black and red drinks can as tall as the skyscrapers around it
- A white trainer the size of a bus on a wet street at night, with traffic cones

STEP 3: STYLE
Colours: deep grape #1A0630 for the page, mid grape #3A1E6E, violet #7B2FF7, lime #C6F432 as the one accent, light grey #E9E9E9 for one section, white text.
Type: Anton for headlines, always capitals, 96px with a 96px line height. Geist for everything else, 16px with a 24px line height, and 14px for the menu and small print.
Highlight: where I say "lime block", put a solid lime rectangle behind the words, tilted by about half a degree, with 24px of padding at the sides and 4px above and below. The words on it are dark grape.
Buttons: 48px tall, fully rounded. The main one is solid lime with dark text and a small round dark arrow icon. The second has a thin outline. "Let's Work" has a lime outline and a small round lime icon with a dark diagonal arrow.
Logo: two round eyes side by side, drawn as one lime outline, 48 × 32px. The outlines join where the circles meet, so the shape is open in the middle and no line crosses inside it. Line weight 3px. Each eye has a solid 12px dot for a pupil, the left one slightly higher than the right.
Margins are 64px. Use steps of 8px for spacing unless I give a number. Backgrounds run the full width of any screen, and content stays inside 1400px. Load Anton and Geist from Google Fonts.
No small labels above headlines, no numbered sections, no letterspaced text, no divider lines, no extra copy. Use only the words below.

STEP 4: BUILD THE PAGE
1. Hero, 0 to 982. Layers from back to front: the hero image, filling the section with MANI's head just under the menu; the word MANIA on the billboard in black Anton at 20% opacity, as wide and tall as the billboard; the cut-out of MANI, lined up exactly with the image beneath, so the word is behind him; then fades to #1A0630 at the top and bottom, with the bottom one covering his legs; then the text. Tint the image's blacks towards #1A0630. Menu: logo on the left, "Work", "Services", "Creators" and "About" in the centre, and a "Let's Work" button with a lime outline on the right. The headline is centred over MANI's belly, below his fists, about 632px from the top: "WE HELP BRANDS" in white, then "STAND OUT." on a lime block. Below it, two buttons: "See how we work" in lime and "Watch the reel" with an outline and a lime play icon.
2. Statement, 982 to 1964. The background fades from #1A0630 at the top to #3A1E6E at the bottom. At the top, a centred fan of six client images, each about 170 × 225px with small rounded corners, slightly overlapping and tilted between 1 and 7 degrees in different directions. Order: VOLTA, HALCYON, BRUTE cans, creator, NOVA/TV, skater. Below, centred: "PEOPLE SCROLL PAST / THOUSANDS OF ADS A DAY." in white at 50%, "WE MAKE THE ONE / THEY" in white and "STOP FOR." in lime. At the bottom, one row of made-up client names, each in a different typeface, white at 50%, 36px with 88px gaps. The row is wider than the page and cut off at both edges: VOLTA, halcyon, BRUTE, Lumen&Co, OKAY CHAOS, parlour, NOVA/TV, kinfolk club.
3. Services, 1964 to 2946. The street image fills the section, with a strong fade to #1A0630 over the bottom 40% so the text is easy to read, and a light one at the top. Bottom left, in white on three lines: "MANIA / HELPS / YOU". Bottom centre: "STAY TALKED ABOUT" at 40px on a lime block, then "Stunts, drops and creator collabs that turn a campaign into a conversation people keep having." on two lines, then three short progress bars with the third one lit in lime. Bottom right, a "Let's Work" button with a lime outline.
4. Work, 2946 to 3928, on light grey #E9E9E9. Centred headline in dark grape: "WORK THAT / BROKE THE FEED." Below it, seven client images in one row, as if you're standing inside a curved ring. The centre card is flat and the smallest, 180 × 256px with 20px corners. Cards get taller towards the edges and turn in perspective to face the middle, and the first and last run off the page. Build it with CSS 3D transforms: a ring with a radius of 454px, 24.7 degrees between cards, perspective 872px. Let people drag it sideways, and repeat the cards so it never runs out. Order: VOLTA billboard, NOVA/TV, BRUTE cans, creator in the centre, giant can, giant trainer, skater. Under them, a dark grape "All work →" button, then four captions in one row, each one centred on these points across the page: 312px, 552px, 960px and 1196px. Each has a grey client name, a bold title and a violet result: NOVA/TV, Something's watching 23rd St, #1 trending in the US. Halcyon, Unbothered, SS27, 3.1M watch hours. Brute Energy, A can taller than Midtown, +31% sales. Volta Running, The shoe that fell on SoHo, 212M views.
5. Split, 3928 to 4910, with no gaps. The left 652px is a fade from dark grape to #3A1E6E, with the eyes logo blown up to about 1750px wide in solid lime. Place it so the left eye's pupil sits near the left edge and the point where the two eyes join shows on the right. It's fine for the lime to run into the lime block next to it. The right 860px is two equal blocks: violet on top with "FOR CREATORS" in white, lime below with "FOR BRANDS" in dark grape. The words start 128px into each block, with a solid diagonal arrow, about 72px, right after them.
6. Closing and footer, 4910 to 6221. The skyline image fills the top 985px, with the rooftops layer low across the front, about 250px tall, so a water tower frames each side and the city and the ribbon stay visible. Centred near the top: "READY TO TAKE / OVER THE FEED?" in white, then a lime "Start a project" button and an outlined "contact@mania.studio" button. MANI sits below the buttons, fully visible. The scene fades into near-black #0A0212. Over the fade, 874px from the top of this section, four equal boxes in a row, 334 × 118px with 16px corners, each with a small label, a 24px value and a diagonal arrow: Instagram, @mania.studio. TikTok, @mania.studio. LinkedIn, MANIA Creative. Say hello, contact@mania.studio. The first three are dark with a thin outline and a lime arrow. The last is solid lime. Below them, the word MANIA in giant Anton across the full width, white fading to nothing and very faint, cropped by the bottom of the page. On top of it, one line of 14px small print: "© 2026 MANIA Creative Ltd." on the left, "New York · London · Los Angeles" in the centre, "Privacy Terms Cookies" on the right.

On phones, stack everything in one column, keep 16px margins, shrink the headlines to fit and keep every button easy to tap. Keep motion light: content fades up as it scrolls in, and the client names drift slowly sideways. Turn both off for people who prefer reduced motion.

Don't stop to ask me between steps. When it's done, open the page in a browser at 1512px and at phone width, take full-page screenshots, compare them with this brief line by line, fix what doesn't match and check again. Then show me the page and tell me anything that's still off.
~~~

<https://claude.ai/new?q=I%27ve%20attached%20the%20first%20version%20of%20my%20mascot%2C%20MANI.%20Redesign%20the%20whole%20MANIA%20homepage%20around%20him%20and%20build%20it%20as%20a%20website%2C%20in%20one%20go.%0A%0AUse%20the%20wow-sites%20skill%20for%20writing%20the%20image%20prompts%20only.%20Where%20the%20skill%20and%20this%20brief%20disagree%2C%20follow%20this%20brief.%20Make%20the%20images%20with%20Nano%20Banana%203%20on%20the%20Higgsfield%20MCP%2C%20and%20use%20Higgsfield%27s%20background%20remover%20for%20cut-outs.%20Build%20the%20page%20as%20one%20static%20site%20in%20plain%20HTML%2C%20CSS%20and%20JavaScript%2C%20with%20real%20text%20and%20separate%20image%20layers.%20The%20measurements%20below%20are%20for%20a%201512px%20wide%20screen%2C%20where%20the%20whole%20page%20is%206221px%20tall.%20Look%20at%20every%20image%20before%20you%20place%20it.%0A%0ATHE%20IDEA%0AMANI%20doesn%27t%20fight%20anyone.%20He%20takes%20over%20a%20dull%20city%20by%20pasting%20loud%20posters%20across%20it.%20That%27s%20what%20the%20agency%20does%20for%20brands.%0A%0ASTEP%201%3A%20FIX%20THE%20MASCOT%20(4%3A5%2C%202K%2C%20attached%20image%20as%20reference)%0AKeep%20the%20blue%20fur%2C%20the%20friendly%20mood%20and%20the%20toothy%20grin.%20Change%20the%20rest%3A%20one%20tall%2C%20rounded%20bean%20shape%2C%20with%20the%20head%20running%20straight%20into%20the%20body%2C%20smooth%20fur%20where%20ears%20and%20a%20nose%20would%20be%2C%20and%20blue%20fur%20all%20the%20way%20to%20the%20top%20of%20his%20head.%20Long%2C%20shaggy%20sky-blue%20fur%20with%20deeper%20blue%20shadows.%20Two%20big%20round%20white%20eyes%20with%20grey-blue%20irises%2C%20set%20close%20together%2C%20heavy%20dark-blue%20brows%2C%20a%20wide%20grin%20with%20small%2C%20flat%2C%20blunt%20teeth.%20Leathery%20grey-blue%20fingers%20and%20toes%2C%20short%20legs%2C%20a%20long%20furry%20tail.%20He%20carries%20a%20wallpaper-pasting%20brush%3A%20a%20wide%20head%20of%20straw%20bristles%20on%20a%20thick%20wooden%20handle%20about%20as%20long%20as%20his%20arm.%20He%20should%20look%20like%20a%20real%20animatronic%20film%20costume%20photographed%20on%20a%20set%2C%20not%20a%20cartoon.%20Use%20this%20image%20as%20the%20reference%20for%20every%20other%20picture%20of%20him.%0A%0ASTEP%202%3A%20MAKE%20THE%20OTHER%20IMAGES%0AScenes%20with%20MANI%2C%202K%2C%20photoreal%2C%20no%20readable%20text%3A%0A-%20Hero%20(3%3A2)%3A%20MANI%20front-on%20and%20centred%20from%20the%20knees%20up%20on%20a%20dark%20stage%20at%20night%2C%20smiling%20at%20camera.%20He%27s%20big%20in%20the%20frame%2C%20with%20his%20head%20near%20the%20top.%20He%20holds%20two%20paste%20brushes%2C%20one%20resting%20on%20each%20shoulder%2C%20so%20the%20bristle%20heads%20stick%20up%20either%20side%20of%20his%20head%20in%20a%20V.%20His%20fists%20are%20at%20shoulder%20height%2C%20out%20to%20the%20sides%2C%20so%20his%20chest%20and%20belly%20are%20clear.%20Directly%20behind%20him%2C%20one%20wide%2C%20plain%20violet%20billboard%20(%237B2FF7)%20with%20a%20soft%2C%20dusky%20glow%20and%20nothing%20on%20it.%20One%20stage%20spotlight%20on%20the%20floor%20at%20the%20far%20left%20and%20one%20at%20the%20far%20right%2C%20beams%20angled%20up%20through%20haze.%20He%27s%20the%20brightest%20thing%20in%20the%20picture.%20Everything%20else%20falls%20away%20into%20deep%20grape%20purple%2C%20with%20a%20dark%20stage%20floor%20either%20side%20of%20him.%20Then%20make%20a%20cut-out%20of%20MANI%20and%20his%20brushes%20from%20this%20exact%20image.%0A-%20Street%20(3%3A2)%3A%20dusk%20on%20a%20New%20York%20street.%20MANI%20sits%20on%20the%20roof%20of%20a%20yellow%20taxi%2C%20waving%2C%20with%20a%20paste%20brush%20in%20his%20lap.%20Behind%20him%2C%20a%20brick%20wall%20covered%20in%20torn%20violet%20and%20lime%20posters.%20Real%20people%20around%20the%20taxi%20laugh%20and%20film%20him.%20In%20the%20near%20foreground%2C%20out%20of%20focus%2C%20two%20people%20hold%20up%20phones%20with%20him%20on%20the%20screens.%20The%20taxi%20bonnet%20and%20everything%20below%20it%20fall%20into%20shadow.%0A-%20Skyline%20(4%3A3)%3A%20Manhattan%20at%20night.%20MANI%20sits%20on%20top%20of%20a%20skyscraper%20in%20the%20centre%2C%20brush%20over%20his%20shoulder%2C%20tail%20hanging%20down.%20A%20ribbon%20of%20violet%20and%20lime%20posters%20winds%20round%20his%20building%20and%20a%20few%20others.%20He%27s%20about%20a%20third%20of%20the%20picture%27s%20height%2C%20in%20the%20lower%20half%2C%20with%20the%20ribbon%20clearly%20visible%20below%20his%20feet.%20The%20top%20half%20is%20empty%2C%20dark%20blue-purple%20sky.%0A-%20Rooftops%20(21%3A9%2C%20transparent%20background)%3A%20a%20dark%20row%20of%20brick%20rooftops%20with%20a%20wooden%20water%20tower%20at%20each%20end%20and%20a%20low%20gap%20in%20the%20middle.%0A%0AClient%20work%20for%20made-up%20brands%2C%203%3A4%2C%201K%2C%20bright%20and%20realistic%3A%0A-%20VOLTA%3A%20a%20huge%20city%20billboard%20at%20dusk%2C%20orange%20running%20shoe%20on%20electric%20blue%2C%20with%20the%20word%20VOLTA%0A-%20HALCYON%3A%20a%20laughing%20blonde%20woman%20in%20a%20cream%20shirt%20with%20an%20iced%20coffee%20on%20a%20sunny%20street%0A-%20BRUTE%3A%20three%20energy%20drink%20cans%20in%20black%2C%20hot%20pink%20and%20yellow%20on%20a%20pink%20background%0A-%20Creator%3A%20a%20dark-haired%20woman%20in%20a%20bright%20VOLTA%20jacket%20filming%20herself%20with%20a%20ring%20light%20at%20home%0A-%20NOVA%2FTV%3A%20a%20glowing%20violet%20bus-shelter%20poster%20on%20a%20wet%20street%20at%20night%0A-%20BRUTE%3A%20a%20skater%20in%20an%20acid-yellow%20BRUTE%20hoodie%20holding%20a%20can%2C%20blue%20sky%0A-%20A%20black%20and%20red%20drinks%20can%20as%20tall%20as%20the%20skyscrapers%20around%20it%0A-%20A%20white%20trainer%20the%20size%20of%20a%20bus%20on%20a%20wet%20street%20at%20night%2C%20with%20traffic%20cones%0A%0ASTEP%203%3A%20STYLE%0AColours%3A%20deep%20grape%20%231A0630%20for%20the%20page%2C%20mid%20grape%20%233A1E6E%2C%20violet%20%237B2FF7%2C%20lime%20%23C6F432%20as%20the%20one%20accent%2C%20light%20grey%20%23E9E9E9%20for%20one%20section%2C%20white%20text.%0AType%3A%20Anton%20for%20headlines%2C%20always%20capitals%2C%2096px%20with%20a%2096px%20line%20height.%20Geist%20for%20everything%20else%2C%2016px%20with%20a%2024px%20line%20height%2C%20and%2014px%20for%20the%20menu%20and%20small%20print.%0AHighlight%3A%20where%20I%20say%20%22lime%20block%22%2C%20put%20a%20solid%20lime%20rectangle%20behind%20the%20words%2C%20tilted%20by%20about%20half%20a%20degree%2C%20with%2024px%20of%20padding%20at%20the%20sides%20and%204px%20above%20and%20below.%20The%20words%20on%20it%20are%20dark%20grape.%0AButtons%3A%2048px%20tall%2C%20fully%20rounded.%20The%20main%20one%20is%20solid%20lime%20with%20dark%20text%20and%20a%20small%20round%20dark%20arrow%20icon.%20The%20second%20has%20a%20thin%20outline.%20%22Let%27s%20Work%22%20has%20a%20lime%20outline%20and%20a%20small%20round%20lime%20icon%20with%20a%20dark%20diagonal%20arrow.%0ALogo%3A%20two%20round%20eyes%20side%20by%20side%2C%20drawn%20as%20one%20lime%20outline%2C%2048%20%C3%97%2032px.%20The%20outlines%20join%20where%20the%20circles%20meet%2C%20so%20the%20shape%20is%20open%20in%20the%20middle%20and%20no%20line%20crosses%20inside%20it.%20Line%20weight%203px.%20Each%20eye%20has%20a%20solid%2012px%20dot%20for%20a%20pupil%2C%20the%20left%20one%20slightly%20higher%20than%20the%20right.%0AMargins%20are%2064px.%20Use%20steps%20of%208px%20for%20spacing%20unless%20I%20give%20a%20number.%20Backgrounds%20run%20the%20full%20width%20of%20any%20screen%2C%20and%20content%20stays%20inside%201400px.%20Load%20Anton%20and%20Geist%20from%20Google%20Fonts.%0ANo%20small%20labels%20above%20headlines%2C%20no%20numbered%20sections%2C%20no%20letterspaced%20text%2C%20no%20divider%20lines%2C%20no%20extra%20copy.%20Use%20only%20the%20words%20below.%0A%0ASTEP%204%3A%20BUILD%20THE%20PAGE%0A1.%20Hero%2C%200%20to%20982.%20Layers%20from%20back%20to%20front%3A%20the%20hero%20image%2C%20filling%20the%20section%20with%20MANI%27s%20head%20just%20under%20the%20menu%3B%20the%20word%20MANIA%20on%20the%20billboard%20in%20black%20Anton%20at%2020%25%20opacity%2C%20as%20wide%20and%20tall%20as%20the%20billboard%3B%20the%20cut-out%20of%20MANI%2C%20lined%20up%20exactly%20with%20the%20image%20beneath%2C%20so%20the%20word%20is%20behind%20him%3B%20then%20fades%20to%20%231A0630%20at%20the%20top%20and%20bottom%2C%20with%20the%20bottom%20one%20covering%20his%20legs%3B%20then%20the%20text.%20Tint%20the%20image%27s%20blacks%20towards%20%231A0630.%20Menu%3A%20logo%20on%20the%20left%2C%20%22Work%22%2C%20%22Services%22%2C%20%22Creators%22%20and%20%22About%22%20in%20the%20centre%2C%20and%20a%20%22Let%27s%20Work%22%20button%20with%20a%20lime%20outline%20on%20the%20right.%20The%20headline%20is%20centred%20over%20MANI%27s%20belly%2C%20below%20his%20fists%2C%20about%20632px%20from%20the%20top%3A%20%22WE%20HELP%20BRANDS%22%20in%20white%2C%20then%20%22STAND%20OUT.%22%20on%20a%20lime%20block.%20Below%20it%2C%20two%20buttons%3A%20%22See%20how%20we%20work%22%20in%20lime%20and%20%22Watch%20the%20reel%22%20with%20an%20outline%20and%20a%20lime%20play%20icon.%0A2.%20Statement%2C%20982%20to%201964.%20The%20background%20fades%20from%20%231A0630%20at%20the%20top%20to%20%233A1E6E%20at%20the%20bottom.%20At%20the%20top%2C%20a%20centred%20fan%20of%20six%20client%20images%2C%20each%20about%20170%20%C3%97%20225px%20with%20small%20rounded%20corners%2C%20slightly%20overlapping%20and%20tilted%20between%201%20and%207%20degrees%20in%20different%20directions.%20Order%3A%20VOLTA%2C%20HALCYON%2C%20BRUTE%20cans%2C%20creator%2C%20NOVA%2FTV%2C%20skater.%20Below%2C%20centred%3A%20%22PEOPLE%20SCROLL%20PAST%20%2F%20THOUSANDS%20OF%20ADS%20A%20DAY.%22%20in%20white%20at%2050%25%2C%20%22WE%20MAKE%20THE%20ONE%20%2F%20THEY%22%20in%20white%20and%20%22STOP%20FOR.%22%20in%20lime.%20At%20the%20bottom%2C%20one%20row%20of%20made-up%20client%20names%2C%20each%20in%20a%20different%20typeface%2C%20white%20at%2050%25%2C%2036px%20with%2088px%20gaps.%20The%20row%20is%20wider%20than%20the%20page%20and%20cut%20off%20at%20both%20edges%3A%20VOLTA%2C%20halcyon%2C%20BRUTE%2C%20Lumen%26Co%2C%20OKAY%20CHAOS%2C%20parlour%2C%20NOVA%2FTV%2C%20kinfolk%20club.%0A3.%20Services%2C%201964%20to%202946.%20The%20street%20image%20fills%20the%20section%2C%20with%20a%20strong%20fade%20to%20%231A0630%20over%20the%20bottom%2040%25%20so%20the%20text%20is%20easy%20to%20read%2C%20and%20a%20light%20one%20at%20the%20top.%20Bottom%20left%2C%20in%20white%20on%20three%20lines%3A%20%22MANIA%20%2F%20HELPS%20%2F%20YOU%22.%20Bottom%20centre%3A%20%22STAY%20TALKED%20ABOUT%22%20at%2040px%20on%20a%20lime%20block%2C%20then%20%22Stunts%2C%20drops%20and%20creator%20collabs%20that%20turn%20a%20campaign%20into%20a%20conversation%20people%20keep%20having.%22%20on%20two%20lines%2C%20then%20three%20short%20progress%20bars%20with%20the%20third%20one%20lit%20in%20lime.%20Bottom%20right%2C%20a%20%22Let%27s%20Work%22%20button%20with%20a%20lime%20outline.%0A4.%20Work%2C%202946%20to%203928%2C%20on%20light%20grey%20%23E9E9E9.%20Centred%20headline%20in%20dark%20grape%3A%20%22WORK%20THAT%20%2F%20BROKE%20THE%20FEED.%22%20Below%20it%2C%20seven%20client%20images%20in%20one%20row%2C%20as%20if%20you%27re%20standing%20inside%20a%20curved%20ring.%20The%20centre%20card%20is%20flat%20and%20the%20smallest%2C%20180%20%C3%97%20256px%20with%2020px%20corners.%20Cards%20get%20taller%20towards%20the%20edges%20and%20turn%20in%20perspective%20to%20face%20the%20middle%2C%20and%20the%20first%20and%20last%20run%20off%20the%20page.%20Build%20it%20with%20CSS%203D%20transforms%3A%20a%20ring%20with%20a%20radius%20of%20454px%2C%2024.7%20degrees%20between%20cards%2C%20perspective%20872px.%20Let%20people%20drag%20it%20sideways%2C%20and%20repeat%20the%20cards%20so%20it%20never%20runs%20out.%20Order%3A%20VOLTA%20billboard%2C%20NOVA%2FTV%2C%20BRUTE%20cans%2C%20creator%20in%20the%20centre%2C%20giant%20can%2C%20giant%20trainer%2C%20skater.%20Under%20them%2C%20a%20dark%20grape%20%22All%20work%20%E2%86%92%22%20button%2C%20then%20four%20captions%20in%20one%20row%2C%20each%20one%20centred%20on%20these%20points%20across%20the%20page%3A%20312px%2C%20552px%2C%20960px%20and%201196px.%20Each%20has%20a%20grey%20client%20name%2C%20a%20bold%20title%20and%20a%20violet%20result%3A%20NOVA%2FTV%2C%20Something%27s%20watching%2023rd%20St%2C%20%231%20trending%20in%20the%20US.%20Halcyon%2C%20Unbothered%2C%20SS27%2C%203.1M%20watch%20hours.%20Brute%20Energy%2C%20A%20can%20taller%20than%20Midtown%2C%20%2B31%25%20sales.%20Volta%20Running%2C%20The%20shoe%20that%20fell%20on%20SoHo%2C%20212M%20views.%0A5.%20Split%2C%203928%20to%204910%2C%20with%20no%20gaps.%20The%20left%20652px%20is%20a%20fade%20from%20dark%20grape%20to%20%233A1E6E%2C%20with%20the%20eyes%20logo%20blown%20up%20to%20about%201750px%20wide%20in%20solid%20lime.%20Place%20it%20so%20the%20left%20eye%27s%20pupil%20sits%20near%20the%20left%20edge%20and%20the%20point%20where%20the%20two%20eyes%20join%20shows%20on%20the%20right.%20It%27s%20fine%20for%20the%20lime%20to%20run%20into%20the%20lime%20block%20next%20to%20it.%20The%20right%20860px%20is%20two%20equal%20blocks%3A%20violet%20on%20top%20with%20%22FOR%20CREATORS%22%20in%20white%2C%20lime%20below%20with%20%22FOR%20BRANDS%22%20in%20dark%20grape.%20The%20words%20start%20128px%20into%20each%20block%2C%20with%20a%20solid%20diagonal%20arrow%2C%20about%2072px%2C%20right%20after%20them.%0A6.%20Closing%20and%20footer%2C%204910%20to%206221.%20The%20skyline%20image%20fills%20the%20top%20985px%2C%20with%20the%20rooftops%20layer%20low%20across%20the%20front%2C%20about%20250px%20tall%2C%20so%20a%20water%20tower%20frames%20each%20side%20and%20the%20city%20and%20the%20ribbon%20stay%20visible.%20Centred%20near%20the%20top%3A%20%22READY%20TO%20TAKE%20%2F%20OVER%20THE%20FEED%3F%22%20in%20white%2C%20then%20a%20lime%20%22Start%20a%20project%22%20button%20and%20an%20outlined%20%22contact%40mania.studio%22%20button.%20MANI%20sits%20below%20the%20buttons%2C%20fully%20visible.%20The%20scene%20fades%20into%20near-black%20%230A0212.%20Over%20the%20fade%2C%20874px%20from%20the%20top%20of%20this%20section%2C%20four%20equal%20boxes%20in%20a%20row%2C%20334%20%C3%97%20118px%20with%2016px%20corners%2C%20each%20with%20a%20small%20label%2C%20a%2024px%20value%20and%20a%20diagonal%20arrow%3A%20Instagram%2C%20%40mania.studio.%20TikTok%2C%20%40mania.studio.%20LinkedIn%2C%20MANIA%20Creative.%20Say%20hello%2C%20contact%40mania.studio.%20The%20first%20three%20are%20dark%20with%20a%20thin%20outline%20and%20a%20lime%20arrow.%20The%20last%20is%20solid%20lime.%20Below%20them%2C%20the%20word%20MANIA%20in%20giant%20Anton%20across%20the%20full%20width%2C%20white%20fading%20to%20nothing%20and%20very%20faint%2C%20cropped%20by%20the%20bottom%20of%20the%20page.%20On%20top%20of%20it%2C%20one%20line%20of%2014px%20small%20print%3A%20%22%C2%A9%202026%20MANIA%20Creative%20Ltd.%22%20on%20the%20left%2C%20%22New%20York%20%C2%B7%20London%20%C2%B7%20Los%20Angeles%22%20in%20the%20centre%2C%20%22Privacy%20Terms%20Cookies%22%20on%20the%20right.%0A%0AOn%20phones%2C%20stack%20everything%20in%20one%20column%2C%20keep%2016px%20margins%2C%20shrink%20the%20headlines%20to%20fit%20and%20keep%20every%20button%20easy%20to%20tap.%20Keep%20motion%20light%3A%20content%20fades%20up%20as%20it%20scrolls%20in%2C%20and%20the%20client%20names%20drift%20slowly%20sideways.%20Turn%20both%20off%20for%20people%20who%20prefer%20reduced%20motion.%0A%0ADon%27t%20stop%20to%20ask%20me%20between%20steps.%20When%20it%27s%20done%2C%20open%20the%20page%20in%20a%20browser%20at%201512px%20and%20at%20phone%20width%2C%20take%20full-page%20screenshots%2C%20compare%20them%20with%20this%20brief%20line%20by%20line%2C%20fix%20what%20doesn%27t%20match%20and%20check%20again.%20Then%20show%20me%20the%20page%20and%20tell%20me%20anything%20that%27s%20still%20off.&model=claude-fable-5-2>

### How I got there, step by step

By this point six scene images had been made with characters I then dropped. The next request put a stop to that. I attached a reference image for the shape and the fur.

Request to Claude:

It should look a little closer to this, and the robot isn't right either. Let's nail the characters before we do all the shots.

Nano Banana 3 prompt (4:5, 2K):

~~~text
High-end stylised 3D character render, feature-animation quality, of an ORIGINAL friendly monster mascot called MANI, full body, standing, on a soft pale sky-blue studio gradient background. Body: one tall soft rounded bean or capsule shape with no neck and no ears, slightly wider at the bottom, covered in very long, soft, fluffy, groomed sky-blue fur (bright cyan-leaning blue), short stubby legs with big fluffy feet, two fluffy arms, and a long thick fluffy tail that curls up behind it. Face high on the body: two big separate round white googly eyes with small black pupils and heavy fluffy brows, and a small mouth. A small messy tuft of bright signal-orange fur on the very top of its head. Expression: cheeky, confident grin with one eyebrow raised, fists on hips, ready for a fight. Soft studio lighting, subtle shadow. No text.
~~~



Second version: simpler shape, stronger silhouette

### The idea that fixed the story

The shape was right. The villain wasn't, even after three more robot options, so I dropped the fight.

Request to Claude:

What about if it's our mascot adding billboards across the town, and not a fight?

Now the hero shows what the agency does. The city is beige and dull, and MANI covers it in loud posters.

Nano Banana 3 prompt (16:9, 2K, with both MANI renders as references):

~~~text
Cinematic wide film still, Times Square style intersection in Manhattan at blue-hour dusk. The giant fluffy sky-blue monster from the references (bean-shaped body, long soft fur, big googly eyes, curly tail, small orange tuft on top) is as tall as a ten-storey building, standing in the street with a huge dripping paste brush in one paw and a giant paste bucket at its feet, cheekily slapping an enormous fresh poster onto the side of a skyscraper. Every billboard it has already covered blazes with bold flat graphic shapes in vivid purple, violet and acid lime green, some showing giant googly eyes. Every billboard it hasn't reached yet is dull, beige and grey, blank and corporate. Paste drips, a few torn beige poster scraps fluttering down. Tiny crowds and yellow taxis far below, people filming on phones. The monster is centre-right; the lower-left of the frame is calmer, darker street. Stylised fluffy 3D character integrated into a photoreal city, feature-film quality, rich colour, crisp, high contrast. No readable text or logos.
~~~



- Works: the concept, and the colours. I'd asked for purples and greens that felt playful but punchy and clean, and this deep grape and lime became the palette for the whole site.
- To fix: MANI looks like a cartoon dropped into a real street.

### Making him real

Request to Claude:

It's the right idea. Our mascot needs to be more furry though, less cartoony and more realistic. And remove the orange tuft.

Nano Banana 3 prompt (4:5, 2K, with the previous MANI as a reference):

~~~text
Live-action film creature still, like a high-end practical animatronic suit from a family feature film, photographed on set. A friendly original monster with the reference's silhouette: tall rounded bean-shaped body with no neck, short legs, big furry feet, long arms, long curling tail. Very furry and realistic: thick, long, layered, shaggy blue fur (deep cobalt with sky-blue highlights) that moves and clumps naturally, real hair texture, slightly matted in places. NO orange tuft; all fur is blue. Face: two large expressive glassy eyes with realistic irises and moist lids, peering out from long fringe fur, a wide mouth with a mischievous grin showing a few small blunt teeth and a dark pink tongue. Leathery dark-blue fingertips and foot pads. Pose: mid-step, holding a big wet wheat-paste brush over one shoulder. Background: blurred night city street with bokeh. Cinematic lighting, 35mm film grain, photoreal, not cartoon, no text.
~~~



Three options. The one in the middle became the main reference

The prompt describes MANI as a practical film costume photographed on a real set, so the fur, eyes and lighting all follow from that. From here on, MANI's finished renders were attached as references, so he stays the same character across the whole site.

## Checkpoint 3: a hero that reads like a poster

With MANI locked, the hero scene still had a street, a crowd and dozens of billboards in it. It needed one clear thing to look at.

Request to Claude:

We need to dial in our first hero image. It needs to be simplified, more focused, as if it's a poster design. It should look eye-catching in a YouTube thumbnail, have character, and read very easily.

Nano Banana 3 prompt (16:9, 2K, with two MANI references):

~~~text
Iconic, simple poster shot with ONE focal point. Use the reference creature exactly: shaggy blue fur, big round eyes, cheeky grin, curly tail, no orange hair. The giant blue creature stands on top of a dark Manhattan skyscraper on the right third of the frame, a giant paste brush resting on its shoulder, looking pleased with itself straight at camera. Directly behind it, one single enormous glowing acid-lime billboard with a bold graphic of two giant cartoon eyes backlights the creature, making a strong clean silhouette with glowing rim light through the fur. The rest of the city below is simplified into dark purple silhouettes. The left half of the frame is clean, deep grape-purple night sky with soft haze: empty negative space for a headline. Strict limited palette: deep grape purple, violet, acid lime, the creature's blue. High contrast, graphic, uncluttered, no crowds, no other billboards. Reads instantly at thumbnail size. Live-action creature with realistic fur, photoreal cinematic key art. No text or logos.
~~~



Three poster options. The rooftop in the middle was the pick

I then asked for centred versions, so the headline and buttons could sit around MANI.



Centred options: standing, peeking over a ledge, and at street level

### Lighting him so he pops

The centred composition worked, but MANI was too dark against the night sky.

Request to Claude:

I'd like to try a few versions just like this, but with brighter lighting that really makes our mascot pop.

The first relight prompts asked for "the exact same composition" with new light, and some came back almost unchanged. The next round said the lighting must be "DRAMATICALLY different" and "at least two stops brighter", and the change was finally visible. I picked one image for its spotlights and another for its bright fur, and asked for a mix.

Request to Claude:

A mix of 1 and 2, with the spotlights but a brighter mascot.

Nano Banana 3 prompt (16:9, 2K, with both lighting tests and MANI as references):

~~~text
Keep the exact composition, framing, creature pose, brush, billboard and rooftop of the first image, including the two stage spotlights on the rooftop at the far left and far right with their soft visible beams. Now make the creature MUCH brighter, like the second image but even more: the spotlights blast the creature with bright cool-white light, so its fur is luminous, glossy, highly saturated cyan-blue, two stops brighter than the background, with silky highlights on every tuft, face fully lit, bright sparkling catchlights in both eyes, teeth bright. A crisp acid-lime rim light from the billboard outlines the whole silhouette. Beam haze glows around the creature. Sky stays deep grape purple and the roof dark so the creature is by far the brightest, most vivid thing in frame. Premium campaign key art, crisp, punchy, high contrast. Live-action creature with realistic fur, photoreal. No text or logos.
~~~



Left to right: before, spotlights added, spotlights and brighter fur

- Works: the spotlights frame MANI, and he's the brightest thing on the page.
- To fix: he's holding two brush handles but only one has a head.
- To try: a purple billboard behind him.

### Small edits, one at a time

For the fixes, the prompt lists everything that must stay the same and then names the changes.

Request to Claude:

We need to fix one of the brush heads, as only one is showing right now and he's holding two. Can we also try a variation where the billboard in the back is purple?

Nano Banana 3 prompt (edit of the previous image):

~~~text
Edit this image. Keep everything exactly the same — composition, creature, pose, lighting, spotlights, sky, rooftop — with two changes. 1) The creature is holding TWO separate paste brushes, one in each paw, resting on its shoulders and angled outward like a V; give the right brush a matching bristle head at its top right end so both brushes have visible heads. 2) The billboard behind is now a glowing electric violet-purple (#7B2FF7) instead of lime: the two giant cartoon eyes stay but are drawn with acid-lime outlines and pupils on the purple. The billboard casts a violet glow and violet rim light on the creature's back edges, while the creature stays brightly lit cyan-blue from the front by the spotlights. No text or logos.
~~~



Left to right: both brushes fixed, violet billboard, plain billboard ready for the logo

One last edit removed the eyes, leaving a plain glowing panel. Higgsfield's background remover cut MANI out, and the MANIA logo went between the two layers as real text. That keeps the lettering sharp and easy to change.

The final hero still: billboard, logo, then MANI on top

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32Q74y5oIEEW1pwNjdDh0dpMrvE%2Fee694bf5-573a-476c-ad66-0cec28a0c39b.jpg&w=1280&q=85>)

## Checkpoint 4: the rest of the page

Before adding more images, the layout itself needed a clear-out. This one request changed the page more than any image did.

Request to Claude:

We need to make it look less AI. No letterspaced eyebrow text that's numbered, etc. Make it cleaner and more simple. Only useful information, no text or lines that aren't needed. Let's simplify this down to what really matters.

Claude removed 48 elements: numbered labels, monospace captions, dots, dividers and filler copy.

### Example client work

The agency needed a portfolio, so Claude invented the clients: VOLTA running shoes, BRUTE energy drinks, HALCYON coffee and NOVA/TV. These are small cards, so 1K was enough.

Request to Claude:

Where we have these cards, can we have them be example client work? Some graphic brand design things, billboard images, lifestyle images, etc.

Nano Banana 3 prompt, billboard (3:4, 1K):

~~~text
Portrait photo of a huge vertical billboard on the side of a city building at dusk advertising a fictional running shoe brand called VOLTA: a giant close-up of a neon-orange running shoe mid-stride on a clean electric-blue background with the bold word VOLTA. Shot from street level looking up, people walking below, cinematic, vivid, premium advertising photography.
~~~

Nano Banana 3 prompt, packaging (3:4, 1K):

~~~text
Brand identity product shot for a fictional energy drink called BRUTE: three matte aluminium cans in bold hot pink, acid yellow and black with a chunky, playful BRUTE wordmark and graphic stripes, standing on a pink seamless studio background with hard shadows and a splash of liquid. Clean, punchy packaging design photography.
~~~



Client work for brands that don't exist, at half a credit each

### Three street scenes

The services section has three tabs, and each one gets its own full-screen scene. These stills matter twice, because they become the first frames of the videos later.

Request to Claude:

One per card. They need to feel like real life in a way.

Nano Banana 3 prompt, taxi (16:9, 2K, with the final hero as a reference):

~~~text
Use the exact same blue furry monster from the reference image. Real-life over-the-shoulder photo at dusk on a city sidewalk: in the foreground, slightly out of focus, several people hold up their phones filming, and the phone screens clearly show the monster. In sharp focus in the middle distance, the monster sits on top of a parked yellow taxi waving, holding a paste brush, with a freshly pasted violet and acid-lime poster wall behind him. A small crowd is gathering, someone taking a selfie with him. Warm street lights and shop windows, realistic colours, candid documentary feel, slight grain, like a viral moment caught on the street. Keep the bottom third of the frame darker.
~~~

The last line leaves room for the text that sits over the image.



The subway and taxi scenes

The third scene, on a scissor lift, came back in daylight and stood out against the dark page. An edit moved it to night and kept the composition.

Nano Banana 3 prompt (edit of the daytime image):

~~~text
Edit this photo: keep the exact same composition, monster, scissor lift, billboard poster, buildings, street and people, but change the time to late night. Deep dark navy-purple night sky, the street lit by sodium street lamps and glowing shop windows, traffic lights and the bus headlights glowing, wet road reflections. A work light on the scissor lift lights up the monster and the fresh violet and lime poster so they pop against the dark. Keep it a candid, real-life documentary photo with natural grain, not glossy. Keep the top and bottom of the frame dark.
~~~



The same scene, day and night

### More sky for the footer

The closing section needed a taller image than the one we had. Two passes of Higgsfield's Outpaint added the sky. The extended version came back at a lower resolution, so Claude laid the sharp original back over the city.

Original on the left, extended sky on the right

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32Q74y5oIEEW1pwNjdDh0dpMrvE%2Fbd895065-adb1-4701-a347-2f95e853ff0a.jpg&w=1280&q=85>)

The first design and the final one, side by side

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32Q74y5oIEEW1pwNjdDh0dpMrvE%2Feb837b8c-a654-458f-acbf-5c1bcf3ce82a.jpg&w=1280&q=85>)

## Checkpoint 5: from design to a working site

The build starts with a short request. Claude takes the approved design and the original images and writes plain HTML, CSS and JavaScript, with no framework.

Request to Claude:

~~~text
Generate this design as a static HTML and CSS site. It needs to be responsive, and give it tasteful animations.
~~~

<https://claude.ai/new?q=Generate%20this%20design%20as%20a%20static%20HTML%20and%20CSS%20site.%20It%20needs%20to%20be%20responsive%2C%20and%20give%20it%20tasteful%20animations.&model=claude-fable-5-2>

The first build matched the design. The rest was feedback from looking at it on real screens:

- "Let's have a max width wrapper for content at 1400px."
- "Each area should be min height 100vh."
- "The last CTA into the footer can be a combined 100vh section. I also want a parallax effect on the front houses with the water towers, that moves left and right slightly on mouse hover."
- "For creators and brands, reduce the height to max 100vh. It's too big on a big monitor."

The work section: a ring of cards you can drag round forever

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32Q74y5oIEEW1pwNjdDh0dpMrvE%2Fe5a68367-9d40-456e-b3e5-61812100cf78.jpg&w=1280&q=85>)

Some of these problems only showed up on a large monitor, so check there as well as on a phone.

## Checkpoint 6: the looping hero

Only now, with the hero approved and running in the browser, does video come in.

Request to Claude:

~~~text
Use the Higgsfield MCP and turn our hero image into a looping Happy Wan video of our monster. He jumps up and lands back down in place, has subtle idle movement, and looks around a little. The spotlights on each side move up and down every so often. The smoke moves slightly. It should be a perfect loop to the image we have right now.
~~~

<https://claude.ai/new?q=Use%20the%20Higgsfield%20MCP%20and%20turn%20our%20hero%20image%20into%20a%20looping%20Happy%20Wan%20video%20of%20our%20monster.%20He%20jumps%20up%20and%20lands%20back%20down%20in%20place%2C%20has%20subtle%20idle%20movement%2C%20and%20looks%20around%20a%20little.%20The%20spotlights%20on%20each%20side%20move%20up%20and%20down%20every%20so%20often.%20The%20smoke%20moves%20slightly.%20It%20should%20be%20a%20perfect%20loop%20to%20the%20image%20we%20have%20right%20now.&model=claude-fable-5-2>

Claude flattened the hero's layers into one image and used it as both the start frame and the end frame. That tells Happy Wan to finish where it began.

Happy Wan prompt (8 seconds, 1080p, 16:9, no audio, same start and end image):

~~~text
Seamless looping website hero animation. Locked-off static camera, fixed framing, no zoom, no pan. The same scene throughout: a fluffy blue monster stands centre stage on a night rooftop in front of a glowing purple billboard with faint MANIA lettering, two wooden brooms resting across his shoulders, held in both hands. Two floor spotlights at the far left and far right shine beams up through light purple haze.

0-1.5s: calm idle. Gentle breathing, fur sways softly, eyes glance left then right.
1.5-3.5s: he bends his knees and does one happy hop straight up in place, brooms stay on his shoulders, then lands back on exactly the same spot with a soft squash and a bounce of fur.
3.5-6.5s: calm idle again, he looks around curiously, head turns slightly to his left, then slightly to his right, one happy blink.
6.5-8s: he settles back into the exact starting pose, facing the camera with the same grin.

Throughout: the two spotlights slowly tilt their beams up and down a little, subtle and occasional. The haze drifts slowly. All motion is subtle and smooth.

Keep the billboard, lettering, lighting, colours and composition identical to the first frame. The final frame matches the first frame exactly for a perfect loop.
~~~



- Works: one take was enough. The hop lands on the same spot, and the camera stays still.
- To fix: the last frame is close to the first but not identical, so there's a small jump when it repeats.

The fix didn't need another 32 credits. Claude cross-faded the last 12 frames, half a second, into the clip's own first frame, and the jump disappeared. On the site, the still shows first and the video fades in over it once it starts playing.

## Checkpoint 7: three street clips with sound

The three scenes from checkpoint 4 become the start frames. These don't loop, so the camera and the crowd are free to move.

Request to Claude:

~~~text
Let's turn these three images into three Happy Wan videos, 10 seconds each. These ones don't need to loop. Lots of exciting movement and real-life expressions of people. Cinematic camera movements. No cuts, but make it feel alive. With sound.
~~~

<https://claude.ai/new?q=Let%27s%20turn%20these%20three%20images%20into%20three%20Happy%20Wan%20videos%2C%2010%20seconds%20each.%20These%20ones%20don%27t%20need%20to%20loop.%20Lots%20of%20exciting%20movement%20and%20real-life%20expressions%20of%20people.%20Cinematic%20camera%20movements.%20No%20cuts%2C%20but%20make%20it%20feel%20alive.%20With%20sound.&model=claude-fable-5-2>

Each prompt follows the same order: one line for the scene, the camera move, the action second by second, how people behave, then the audio.

Happy Wan prompt, scissor lift (10 seconds, 1080p, with audio):

~~~text
One continuous cinematic shot, no cuts. Night on a wet New York street corner. A big fluffy blue monster stands on a scissor lift, pasting a giant purple and lime poster onto a red brick wall with a long-handled paste brush.

Camera: starts wide at street level, then a smooth slow crane up and push in toward the monster on the lift, drifting gently to the right with subtle handheld life.

0-3s: the monster sweeps the brush up and down with big energetic strokes, fur bouncing, wet paste glistening and dripping down the poster. Traffic and a city bus roll through the intersection behind, a cyclist pedals past, headlights streak across the wet road.
3-6s: pedestrians crossing the street slow down, look up and point. A couple stops and laughs, one pulls out a phone to film.
6-10s: the monster slaps the final corner flat, spins round on the lift and gives a big proud wave to the crowd below with a huge grin. People wave back, laughing and cheering.

Real, natural human expressions and body language, lively and joyful. Steam drifts from a street grate, street lights flicker on wet tarmac. Keep the poster artwork and the monster's look consistent with the first frame.

Audio: busy night city ambience, distant car horns, a bus hissing past, the wet slap and swish of the paste brush, the hum of the lift, people laughing and a cheer at the end. No music, no speech.
~~~

Media unavailable

Happy Wan prompt, taxi (10 seconds, 1080p, with audio):

~~~text
One continuous cinematic shot, no cuts. Dusk on a lively New York street. A big fluffy blue monster sits on the roof of a yellow taxi holding a paste brush, in front of a brick wall layered with purple and lime posters. A crowd surrounds the taxi filming on their phones.

Camera: starts over the shoulder of the man in the right foreground holding up his phone, then a slow cinematic arc around him and push through the crowd toward the taxi, with gentle handheld life and shallow depth of field.

0-3s: the monster waves his big furry hand at the crowd, bounces on the taxi roof and swings the brush like a conductor. Phones are held high, screens glowing.
3-6s: the monster stands up on the taxi roof and does a goofy happy dance. People in the crowd laugh out loud, a woman in a hood throws her head back laughing, a young man grins and points, friends nudge each other.
6-10s: the monster strikes a big pose with the brush raised high and the crowd cheers, someone whistles, a guy high-fives his friend. Headlights and street lights glow, traffic moves behind.

Real, natural human expressions and body language, lively and joyful. Keep the posters, taxi and the monster's look consistent with the first frame.

Audio: excited crowd cheering and laughing, a whistle, phone camera shutter clicks, car horns and city traffic. No music, no speech.
~~~

Media unavailable

### The take that went wrong

The first subway prompt had this in its last few seconds:

6-10s: a subway train rushes into the station behind the crowd, wind blowing coats and the monster's fur.

The start frame has a tiled wall behind MANI, so there was nowhere for a train to arrive. Happy Wan dissolved the wall, and the poster with it, into a train.



Request to Claude:

The subway one shouldn't have the wall disappearing.

The second prompt says the wall is solid, removes the train, and keeps all the action on the platform.

Happy Wan prompt, subway take 2 (10 seconds, 1080p, with audio):

~~~text
One continuous cinematic shot, no cuts, no transitions. A busy New York subway platform under flickering fluorescent tubes. A big fluffy blue monster with a paste brush is slapping a purple and lime poster onto a backlit ad panel on the white tiled wall, a metal paste bucket at his feet. The tiled wall and the ad panel stay solid and fixed in place for the entire shot.

Camera: smooth tracking dolly sliding gently from left to right along the platform and slowly pushing in toward the monster, subtle handheld energy, commuters in the foreground parallaxing past the lens.

0-3s: the monster scrubs the brush across the poster with big wild strokes, smoothing the last peeling corner flat, fur shaking, wet paste dripping down the panel. A man in headphones holding a coffee walks by, does a double take and breaks into a big grin.
3-6s: on the left the crowd of commuters films on their phones. A small kid in a beanie jumps up and down pointing and laughing, a woman covers her mouth laughing, two friends nudge each other.
6-10s: the monster steps back from the finished poster, turns to the crowd, throws his arms up and does a little happy dance with the brush. The crowd bursts into laughter and applause, people walking past slow down and smile.

Real, natural human expressions and body language, lively and joyful. Keep the poster artwork, the tiled wall and the monster's look consistent with the first frame. No train.

Audio: echoing subway platform ambience, footsteps, a distant rumble from the tunnel, wet brush swishes and slaps, a kid giggling, crowd laughter and applause. No music, no speech.
~~~

Media unavailable

On the site, each clip plays when its tab is active and a bar shows the ten seconds passing. Browsers only let videos start on their own when they're muted, so there's a Sound button in the corner.

The finished section in the browser

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_32Q74y5oIEEW1pwNjdDh0dpMrvE%2F5a43b250-0b69-412e-bc99-371ca0517371.jpg&w=1280&q=85>)

## Checkpoint 8: make it light and put it online

Request to Claude:

~~~text
Compress all assets so it's light and ready for web, then upload this to Higgsfield so we can get a live link.
~~~

<https://claude.ai/new?q=Compress%20all%20assets%20so%20it%27s%20light%20and%20ready%20for%20web%2C%20then%20upload%20this%20to%20Higgsfield%20so%20we%20can%20get%20a%20live%20link.&model=claude-fable-5-2>

Claude made two versions of every video: a small AV1 file for browsers that support it, and an H.264 file for the rest.

Video

	

Before

	

After (AV1)




Hero loop

	

5.2 MB

	

0.9 MB




Scissor lift

	

6.3 MB

	

2.3 MB




Subway

	

6.1 MB

	

2.2 MB




Taxi

	

5.3 MB

	

2.0 MB

The hero video loads first. The first street clip loads when you reach that section, and each later clip loads just before its turn.

Higgsfield hosts websites too, so the finished files went to the same place the images and videos came from: mania-agency.higgsfield.app.

<https://mania-agency.higgsfield.app/>

## What to reuse on your next project

The 77 images cost about 54 credits. The five videos cost 192. Here's what kept that second number low:

- Lock the character before making scenes. Six scenes were thrown away because the character changed after they were made.
- Solve the look in stills. The hero went through 23 images for about 17 credits. One take of the hero video costs 32.
- When an edit comes back too subtle, use stronger words. "Dramatically different" and "two stops brighter" worked where "relight" didn't.
- For small fixes, list what stays before what changes. That's how the second brush and the purple billboard were added without losing the pose.
- Use the same image as the first and last frame for a loop. Then hide any leftover jump with a short cross-fade.
- Check the start frame before writing the action. If there's a wall behind your character, nothing can arrive from behind it. Say what has to stay solid.
- Write video prompts in timed beats, and describe the sound. Scene, camera, action by the second, people, audio.



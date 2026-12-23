# Make Your Own AI Anime in 5 Minutes: The Workflow

https://higgsfield.ai/@davidho/blogs/make-your-own-ai-anime-in-5-minutes-the-workflow

Here's the full setup from my Anime Studio video: the skill, the character and location prompts, and the scene prompt behind the example. Watch the video first, then follow the workflow below.

---

## Before You Start

Build your characters, locations and props first. They appear in every scene, so building them once keeps the whole anime consistent. Everything here is made in Anime Studio.

Connect Higgsfield to Claude through MCP, then install the skill. The skill comes up with story ideas, builds the storyboard and writes the scene prompts for you.

CONNECT HIGGSFIELD MCP IN CLAUDE

Then recreate the workflow

Connect MCP

CONNECT HIGGSFIELD MCP IN CLAUDE

Then recreate the workflow

Connect MCP

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/be2c4.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/54ec6.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/39792.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/07bf8.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/be2c4.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/54ec6.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/39792.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/07bf8.svg>)

Heads up: unlimited works only on higgsfield.ai. Generations through Claude and MCP use credits. To stay on unlimited, let Claude plan the story and write the prompts, then paste them into Anime Studio on the web.

anime_workflow.md
MD

---

## Stage 1 — The Assets

### You — Character Sheet



What it does: turns your photo into an anime character sheet (front, back and portrait) that every scene uses as a reference. In Anime Studio pick the Realistic Seinen style for every asset and attach an Attack on Titan still as a style reference: the sunset light and painted backgrounds come from it.

~~~text
Attack on Titan style anime: clean thin line art, soft cel shading, warm golden light. Anime character sheet, three panels on one flat light background: full-body front, full-body back, close-up portrait. David: a slim young man, the face, hairline, haircut and glasses of the reference. Round thin metal-rimmed glasses, very short black buzz cut. Navy bomber jacket with orange lining over a white tee, black cargo pants, white sneakers. A thin scar through the left eyebrow. Empty hands. Calm, slightly amused expression. Voice: calm, low, slightly amused. Identical design in all three panels. No text, no labels.
~~~

<https://claude.ai/new?q=Attack%20on%20Titan%20style%20anime%3A%20clean%20thin%20line%20art%2C%20soft%20cel%20shading%2C%20warm%20golden%20light.%20Anime%20character%20sheet%2C%20three%20panels%20on%20one%20flat%20light%20background%3A%20full-body%20front%2C%20full-body%20back%2C%20close-up%20portrait.%20David%3A%20a%20slim%20young%20man%2C%20the%20face%2C%20hairline%2C%20haircut%20and%20glasses%20of%20the%20reference.%20Round%20thin%20metal-rimmed%20glasses%2C%20very%20short%20black%20buzz%20cut.%20Navy%20bomber%20jacket%20with%20orange%20lining%20over%20a%20white%20tee%2C%20black%20cargo%20pants%2C%20white%20sneakers.%20A%20thin%20scar%20through%20the%20left%20eyebrow.%20Empty%20hands.%20Calm%2C%20slightly%20amused%20expression.%20Voice%3A%20calm%2C%20low%2C%20slightly%20amused.%20Identical%20design%20in%20all%20three%20panels.%20No%20text%2C%20no%20labels.&model=claude-fable-5-2>

---

### Taro — Character Sheet



What it does: builds your sparring partner, using your approved sheet as the style reference so the whole cast looks drawn by one hand.

~~~text
In exactly the same art style as the reference: Attack on Titan style anime, clean thin line art, soft cel shading. Anime character sheet, three panels on one flat light background: full-body front, full-body back, close-up portrait. Taro: a tall, heavy-shouldered young man, a head taller than David. Messy brown hair, lazy half-closed eyes, no glasses. Charcoal grey hoodie with the sleeves pushed up, dark jeans, black trainers. Holds a wooden sword in one hand, resting on his shoulder. Voice: low, slow, unbothered. Identical design in all three panels. No text, no labels.
~~~

<https://claude.ai/new?q=In%20exactly%20the%20same%20art%20style%20as%20the%20reference%3A%20Attack%20on%20Titan%20style%20anime%2C%20clean%20thin%20line%20art%2C%20soft%20cel%20shading.%20Anime%20character%20sheet%2C%20three%20panels%20on%20one%20flat%20light%20background%3A%20full-body%20front%2C%20full-body%20back%2C%20close-up%20portrait.%20Taro%3A%20a%20tall%2C%20heavy-shouldered%20young%20man%2C%20a%20head%20taller%20than%20David.%20Messy%20brown%20hair%2C%20lazy%20half-closed%20eyes%2C%20no%20glasses.%20Charcoal%20grey%20hoodie%20with%20the%20sleeves%20pushed%20up%2C%20dark%20jeans%2C%20black%20trainers.%20Holds%20a%20wooden%20sword%20in%20one%20hand%2C%20resting%20on%20his%20shoulder.%20Voice%3A%20low%2C%20slow%2C%20unbothered.%20Identical%20design%20in%20all%20three%20panels.%20No%20text%2C%20no%20labels.&model=claude-fable-5-2>

---

### The Rooftop — Location



What it does: an empty plate of the location with a readable entrance and one landmark, so the viewer always knows where they are.

~~~text
Background art painted exactly in the style of the reference: Attack on Titan style anime, richly painted semi-realistic background, golden-hour sun low on the horizon, warm volumetric haze, big glowing clouds in orange, pink and violet. Empty wide establishing shot of a city rooftop at sunset, windy. A chain-link fence around the edge, a concrete stairwell door on the left as the entrance, and a tall rusted water tank on steel legs on the right as the landmark. Tokyo skyline fading into warm haze behind. Long soft shadows across the concrete, a few loose leaves blowing. No people, no text.
~~~

<https://claude.ai/new?q=Background%20art%20painted%20exactly%20in%20the%20style%20of%20the%20reference%3A%20Attack%20on%20Titan%20style%20anime%2C%20richly%20painted%20semi-realistic%20background%2C%20golden-hour%20sun%20low%20on%20the%20horizon%2C%20warm%20volumetric%20haze%2C%20big%20glowing%20clouds%20in%20orange%2C%20pink%20and%20violet.%20Empty%20wide%20establishing%20shot%20of%20a%20city%20rooftop%20at%20sunset%2C%20windy.%20A%20chain-link%20fence%20around%20the%20edge%2C%20a%20concrete%20stairwell%20door%20on%20the%20left%20as%20the%20entrance%2C%20and%20a%20tall%20rusted%20water%20tank%20on%20steel%20legs%20on%20the%20right%20as%20the%20landmark.%20Tokyo%20skyline%20fading%20into%20warm%20haze%20behind.%20Long%20soft%20shadows%20across%20the%20concrete%2C%20a%20few%20loose%20leaves%20blowing.%20No%20people%2C%20no%20text.&model=claude-fable-5-2>

---

### The Bokken — Prop



What it does: locks the wooden sword as its own asset, so it looks the same in every shot.

~~~text
In exactly the same art style as the reference: Attack on Titan style anime, clean thin line art, soft cel shading. A single wooden practice sword (bokken), pale worn oak with dark grip tape wrapped around the handle and a small chip near the tip. Shown whole, side view, centred on a flat light-grey background. No hands, no text.
~~~

<https://claude.ai/new?q=In%20exactly%20the%20same%20art%20style%20as%20the%20reference%3A%20Attack%20on%20Titan%20style%20anime%2C%20clean%20thin%20line%20art%2C%20soft%20cel%20shading.%20A%20single%20wooden%20practice%20sword%20(bokken)%2C%20pale%20worn%20oak%20with%20dark%20grip%20tape%20wrapped%20around%20the%20handle%20and%20a%20small%20chip%20near%20the%20tip.%20Shown%20whole%2C%20side%20view%2C%20centred%20on%20a%20flat%20light-grey%20background.%20No%20hands%2C%20no%20text.&model=claude-fable-5-2>

---

## Stage 2 — The Prompting Framework

Install the skill in Claude and save your assets under these exact names. The scene prompts reference them by name.

anime_workflow.md
MD

@char_me_v1 — you, the main character
@char_taro_v1 — Taro
@loc_rooftop_v1 — the city rooftop with the water tank
@asset_bokken_v1 — the wooden practice sword

### Pick the Story

What it does: Claude gives you five premises to choose from before anything is generated.

~~~text
Give me five ideas for a 30–45 second anime short starring me. For each one, write: the premise in one sentence, what I want, what stands in my way, the turn, and what the viewer must understand in the final shot. Make them different in genre: one fight, one comedy, one emotional story, one story about my work, and one wildcard.
~~~

<https://claude.ai/new?q=Give%20me%20five%20ideas%20for%20a%2030%E2%80%9345%20second%20anime%20short%20starring%20me.%20For%20each%20one%2C%20write%3A%20the%20premise%20in%20one%20sentence%2C%20what%20I%20want%2C%20what%20stands%20in%20my%20way%2C%20the%20turn%2C%20and%20what%20the%20viewer%20must%20understand%20in%20the%20final%20shot.%20Make%20them%20different%20in%20genre%3A%20one%20fight%2C%20one%20comedy%2C%20one%20emotional%20story%2C%20one%20story%20about%20my%20work%2C%20and%20one%20wildcard.&model=claude-fable-5-2>

---

### Build the Storyboard

What it does: turns the idea you picked into a scene-by-scene storyboard for you to approve, then generates the video in Anime Studio.

~~~text
Turn the idea I selected into a short anime story starring me. Use my uploaded photos as character references. Create a scene-by-scene storyboard for me to approve, then use Anime Studio through Higgsfield MCP to generate the video.
~~~

<https://claude.ai/new?q=Turn%20the%20idea%20I%20selected%20into%20a%20short%20anime%20story%20starring%20me.%20Use%20my%20uploaded%20photos%20as%20character%20references.%20Create%20a%20scene-by-scene%20storyboard%20for%20me%20to%20approve%2C%20then%20use%20Anime%20Studio%20through%20Higgsfield%20MCP%20to%20generate%20the%20video.&model=claude-fable-5-2>

---

## Stage 3 — The Scenes

### Scene 1 — The Rooftop Spar



What it does: a three-shot sparring match. David knocks the sword out of Taro's hands.

Style header: the top of the prompt (SOUND and LOOK) locks the look of the series: no music, Attack on Titan style line art, painted backgrounds, warm sunset haze. Every scene reuses it word for word, and only the shots change. The skill writes every scene in this order: SOUND → REFERENCES → premise → CHARACTERS → EDITING → LOOK → SHOTS → TALK.

~~~text
SOUND. No music. Rooftop wind, wooden swords clacking, one sharp crack, then silence.
REFERENCES. @Image 1 David. @Image 2 Taro. @Image 3 the city rooftop at sunset with the rusted water tank. @Image 4 the wooden sword.
12-second anime sparring match. David must knock the sword out of Taro's hands; Taro is bigger and stronger, David is faster and calm.
CHARACTERS. David: slim, very short black buzz cut, round thin metal glasses, navy bomber jacket with orange lining, white tee, black cargos, the wooden sword in both hands. Taro: tall, heavy-shouldered, messy brown hair, charcoal hoodie, holds his wooden sword in one hand.
EDITING. Exactly 3 shots at these times. Match on action. David stays screen-left, Taro screen-right.
LOOK. Attack on Titan style anime: clean thin line art, soft cel shading, richly painted semi-realistic background, sun low on the horizon, warm volumetric haze, soft rim light on hair and shoulders, glowing orange and violet clouds. Impact frames and smear frames only on the fastest swings.
SHOTS.
1 (0-4s) LOW WIDE by the water tank. Taro swings down hard; David ducks under it and steps inside his reach.
2 (4-8s) CLOSE on the swords, camera arcing, the sun flaring between the blades. David hooks his blade under Taro's guard and twists. Taro's grip slips.
3 (8-12s) MEDIUM. Taro's sword spins up past the tank and clatters down. David points his sword at Taro's chest, sun glinting on his glasses, a small smile. DAVID: 「一本。」
TALK. Japanese, only the line written, lips in sync. No subtitles.
~~~

<https://claude.ai/new?q=SOUND.%20No%20music.%20Rooftop%20wind%2C%20wooden%20swords%20clacking%2C%20one%20sharp%20crack%2C%20then%20silence.%0AREFERENCES.%20%40image1%20David.%20%40image2%20Taro.%20%40image3%20the%20city%20rooftop%20at%20sunset%20with%20the%20rusted%20water%20tank.%20%40image4%20the%20wooden%20sword.%0A12-second%20anime%20sparring%20match.%20David%20must%20knock%20the%20sword%20out%20of%20Taro%27s%20hands%3B%20Taro%20is%20bigger%20and%20stronger%2C%20David%20is%20faster%20and%20calm.%0ACHARACTERS.%20David%3A%20slim%2C%20very%20short%20black%20buzz%20cut%2C%20round%20thin%20metal%20glasses%2C%20navy%20bomber%20jacket%20with%20orange%20lining%2C%20white%20tee%2C%20black%20cargos%2C%20the%20wooden%20sword%20in%20both%20hands.%20Taro%3A%20tall%2C%20heavy-shouldered%2C%20messy%20brown%20hair%2C%20charcoal%20hoodie%2C%20holds%20his%20wooden%20sword%20in%20one%20hand.%0AEDITING.%20Exactly%203%20shots%20at%20these%20times.%20Match%20on%20action.%20David%20stays%20screen-left%2C%20Taro%20screen-right.%0ALOOK.%20Attack%20on%20Titan%20style%20anime%3A%20clean%20thin%20line%20art%2C%20soft%20cel%20shading%2C%20richly%20painted%20semi-realistic%20background%2C%20sun%20low%20on%20the%20horizon%2C%20warm%20volumetric%20haze%2C%20soft%20rim%20light%20on%20hair%20and%20shoulders%2C%20glowing%20orange%20and%20violet%20clouds.%20Impact%20frames%20and%20smear%20frames%20only%20on%20the%20fastest%20swings.%0ASHOTS.%0A1%20(0-4s)%20LOW%20WIDE%20by%20the%20water%20tank.%20Taro%20swings%20down%20hard%3B%20David%20ducks%20under%20it%20and%20steps%20inside%20his%20reach.%0A2%20(4-8s)%20CLOSE%20on%20the%20swords%2C%20camera%20arcing%2C%20the%20sun%20flaring%20between%20the%20blades.%20David%20hooks%20his%20blade%20under%20Taro%27s%20guard%20and%20twists.%20Taro%27s%20grip%20slips.%0A3%20(8-12s)%20MEDIUM.%20Taro%27s%20sword%20spins%20up%20past%20the%20tank%20and%20clatters%20down.%20David%20points%20his%20sword%20at%20Taro%27s%20chest%2C%20sun%20glinting%20on%20his%20glasses%2C%20a%20small%20smile.%20DAVID%3A%20%E3%80%8C%E4%B8%80%E6%9C%AC%E3%80%82%E3%80%8D%0ATALK.%20Japanese%2C%20only%20the%20line%20written%2C%20lips%20in%20sync.%20No%20subtitles.&model=claude-fable-5-2>

---

## Ready To Make Your Own?

Connect Higgsfield to Claude, install the skill, and pick one of your five ideas. Generate 3–4 takes of every scene and keep only the best one.

anime_workflow.md
MD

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
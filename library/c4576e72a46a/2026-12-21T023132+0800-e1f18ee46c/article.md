# Kling 4.5 Preview prompt guide

https://higgsfield.ai/@dash_directed/blogs/kling-4-5-preview-prompt-guide

Kling 4.5 Preview makes up to 45 seconds of video with sound from one text prompt: lines, music and effects. I run it here → Kling 4.5 Preview on Higgsfield

<https://higgsfield.ai/ab/nyjzxt>

Pipeline:

Write the prompt in blocks, test it as a 480p draft and only then render in 1080p → just follow me step by step

# 01 / THE BLOCKS

Kling 4.5 Preview has no reference mode, so the text carries everything. I write every prompt in the same 13 blocks, in this order

- SCENE CONTEXT — the length in seconds, the look, the one idea of the scene, the cast by name, three words of tone
- CHARACTERS — a name in capitals, age, hair, the outfit from top to shoes, one detail that never changes
- LOCATION MAP — one place: what stands where, with counts and metres
- FIRST FRAME — the opening picture as a still: camera height, lens, tilt, who sits on which third
- OPTICS — one lens for each kind of shot, in degrees
- CAMERA LIFE — fights only: a handheld operator inside the fight
- SHOTS — the timeline: one line per shot, with its seconds
- PHYSICS — what is heavy, what is light, what breaks and how
- LIGHTING — one line that starts with “Lock:”
- AUDIO — one instrument tied to the action, then the sound effects
- STYLE — the drawing look and the timing of the animation
- QUALITY — stable faces, hair, outfits, hands and colours
- POSITIVE CONSTRAINTS — composition, look, on-screen text, language, cuts

The look is not the usual anime? Move STYLE up, right after SCENE CONTEXT

---

# 02 / THE TEMPLATE

This is my blank, not a finished prompt → adapt it to your scene

Easy way: ask Claude. Put your idea in the square brackets at the top of this request and Claude fills in the rest

~~~text
Turn my idea into a finished Kling 4.5 Preview video prompt. Use the template below.

My idea: [YOUR SCENE IN ONE OR TWO SENTENCES]
Length: [FROM 3 TO 45] seconds
Look: [FOR EXAMPLE hand-drawn 2D anime, live action, claymation]
Spoken lines: [THE LANGUAGE, OR none]

Rules:
- Keep every block name and the order of the blocks.
- Replace everything in square brackets. Leave no square brackets in the answer.
- Write counts, distances, camera height, lens angle and tilt as numbers.
- Describe every character from head to shoes. The model gets no reference picture, only this text.
- SHOTS: one line per shot, timecodes with no gaps, ending exactly at my length. Start every line with where the camera is and how it moves.
- AUDIO: one instrument only, and say where the silence is.
- Rewrite STYLE and QUALITY for my look. If my scene has no fight, take out CAMERA LIFE, the line about blood and the fight words.
- Keep the finished prompt under 6,000 characters.
- Answer with the finished prompt only, as plain text.

TEMPLATE

SCENE CONTEXT
[LENGTH]-second hand-drawn 2D anime [KIND OF SCENE]. [THE ONE IDEA OF THE SCENE, ONE OR TWO SENTENCES]. Exactly [NUMBER] characters: [NAME] and [NAME]. Tone: [THREE WORDS].

CHARACTERS
[NAME]: [man or woman] about [AGE], [BUILD], [HAIR], [OUTFIT FROM TOP TO SHOES], [ONE DETAIL THAT NEVER CHANGES]. [NAME]: [THE SAME FOR THE SECOND CHARACTER].

LOCATION MAP
[ONE PLACE]. [WHAT STANDS WHERE, WITH COUNTS AND METRES]. [WHERE THE CHARACTERS STAND].

FIRST FRAME
COMPOSITION: the message is [WHAT THE FRAME SAYS]. Camera [WHERE] at [HEIGHT] m, [NUMBER]° FOV, tilted [NUMBER]°. [WHO IS ON WHICH THIRD]; [THE BIG MASS]; [THE SMALL MASS]; [WHAT RUNS ON A DIAGONAL]. Lit pocket: [THE BRIGHTEST SPOT]. Contrast pair: [FOR EXAMPLE big vs small].

OPTICS
[KIND OF SHOT] at 100°. [KIND OF SHOT] at 84°. Macro at 47°. Final shot at 63°.

CAMERA LIFE
The camera is a living operator inside the fight: handheld shake in every shot, a hard jolt of the frame on every impact, whip pans that overshoot and snap back, crash zooms on reactions, late focus pulls, the lens getting splashed, dusted and knocked sideways. It runs, falls and flies with the fighters. Impact frames are the one moment it holds perfectly still.

SHOTS
0:00–0:02 Camera [WHERE], handheld. [THE FIRST FRAME AS AN ACTION].
0:02–0:06 Camera [WHERE AND HOW IT MOVES]. [ONE CHAIN OF ACTIONS, WITH COUNTS].
0:06–0:10 Camera [WHERE AND HOW IT MOVES]. [THE NEXT CHAIN OF ACTIONS].
0:10–0:14 A burst of [NUMBER] micro-shots, each from a new tilted position: [IMAGE]; [IMAGE]; [IMAGE]; [IMAGE].
0:14–0:18 Camera [WHERE]. [THE WIND-UP]. [NAME] says in [LANGUAGE]: "[ONE SHORT LINE]"
0:18–0:20 Camera macro on [ONE SMALL THING], held still, total silence. [WHAT HAPPENS TO IT].
0:20–0:26 Camera static, then shaking hard. [THE BIG MOMENT]. [NUMBER] impact frames with a still camera: [COLOUR] screen with black silhouettes, [COLOUR] screen with black silhouettes, white negative. [WHAT IS LEFT AFTER IT].
0:26–0:30 Camera handheld, low, [AN OBJECT] blurred in the foreground. [NAME] on the left third [A SMALL ACTION] and says in [LANGUAGE]: "[ONE SHORT LINE]"

PHYSICS
[WHAT IS HEAVY AND HOW IT MOVES]. [WHAT IS LIGHT AND HOW IT MOVES]. [WHAT BREAKS AND HOW].

LIGHTING
Lock: [ONE MAIN LIGHT], [THE SHADOWS], [THE COLOUR ACCENTS]; [HOW THE LIGHT CHANGES AT THE END].

AUDIO
The only music is [ONE INSTRUMENT]: [HOW IT FOLLOWS THE ACTION], total silence at 0:18–0:20, [HOW IT COMES BACK]. [SOUND EFFECTS, ONE FOR EACH EVENT].

STYLE
Hand-drawn 2D anime action with clean confident line art, cel shading in two tones and painted backgrounds with real depth. Fight animation with bold smears, after-images, hand-drawn debris, dust and effects, strong poses and clear silhouettes. Animated on twos at 12 drawings per second with snappy timing. Every action is fast and decisive.

QUALITY
4K, crisp lines, stable faces, hair and outfits from the first frame to the last, well-drawn hands and feet, consistent colours, consistent screen direction, every hit readable.

POSITIVE CONSTRAINTS
Every frame is asymmetric: the subject sits on a third, the action line runs on a diagonal, and a blurred foreground object gives depth in every shot outside macro range. Each character keeps exactly the described look in every shot. All blood is glossy ink-black liquid with a thin white highlight. All signs, screens and labels show abstract colour blocks and simple pictograms. Every spoken line is in [LANGUAGE]. Shots are joined by hard cuts unless a move is described as continuous.
~~~

<https://claude.ai/new?q=Turn%20my%20idea%20into%20a%20finished%20Kling%204.5%20Preview%20video%20prompt.%20Use%20the%20template%20below.%0A%0AMy%20idea%3A%20%5BYOUR%20SCENE%20IN%20ONE%20OR%20TWO%20SENTENCES%5D%0ALength%3A%20%5BFROM%203%20TO%2045%5D%20seconds%0ALook%3A%20%5BFOR%20EXAMPLE%20hand-drawn%202D%20anime%2C%20live%20action%2C%20claymation%5D%0ASpoken%20lines%3A%20%5BTHE%20LANGUAGE%2C%20OR%20none%5D%0A%0ARules%3A%0A-%20Keep%20every%20block%20name%20and%20the%20order%20of%20the%20blocks.%0A-%20Replace%20everything%20in%20square%20brackets.%20Leave%20no%20square%20brackets%20in%20the%20answer.%0A-%20Write%20counts%2C%20distances%2C%20camera%20height%2C%20lens%20angle%20and%20tilt%20as%20numbers.%0A-%20Describe%20every%20character%20from%20head%20to%20shoes.%20The%20model%20gets%20no%20reference%20picture%2C%20only%20this%20text.%0A-%20SHOTS%3A%20one%20line%20per%20shot%2C%20timecodes%20with%20no%20gaps%2C%20ending%20exactly%20at%20my%20length.%20Start%20every%20line%20with%20where%20the%20camera%20is%20and%20how%20it%20moves.%0A-%20AUDIO%3A%20one%20instrument%20only%2C%20and%20say%20where%20the%20silence%20is.%0A-%20Rewrite%20STYLE%20and%20QUALITY%20for%20my%20look.%20If%20my%20scene%20has%20no%20fight%2C%20take%20out%20CAMERA%20LIFE%2C%20the%20line%20about%20blood%20and%20the%20fight%20words.%0A-%20Keep%20the%20finished%20prompt%20under%206%2C000%20characters.%0A-%20Answer%20with%20the%20finished%20prompt%20only%2C%20as%20plain%20text.%0A%0ATEMPLATE%0A%0ASCENE%20CONTEXT%0A%5BLENGTH%5D-second%20hand-drawn%202D%20anime%20%5BKIND%20OF%20SCENE%5D.%20%5BTHE%20ONE%20IDEA%20OF%20THE%20SCENE%2C%20ONE%20OR%20TWO%20SENTENCES%5D.%20Exactly%20%5BNUMBER%5D%20characters%3A%20%5BNAME%5D%20and%20%5BNAME%5D.%20Tone%3A%20%5BTHREE%20WORDS%5D.%0A%0ACHARACTERS%0A%5BNAME%5D%3A%20%5Bman%20or%20woman%5D%20about%20%5BAGE%5D%2C%20%5BBUILD%5D%2C%20%5BHAIR%5D%2C%20%5BOUTFIT%20FROM%20TOP%20TO%20SHOES%5D%2C%20%5BONE%20DETAIL%20THAT%20NEVER%20CHANGES%5D.%20%5BNAME%5D%3A%20%5BTHE%20SAME%20FOR%20THE%20SECOND%20CHARACTER%5D.%0A%0ALOCATION%20MAP%0A%5BONE%20PLACE%5D.%20%5BWHAT%20STANDS%20WHERE%2C%20WITH%20COUNTS%20AND%20METRES%5D.%20%5BWHERE%20THE%20CHARACTERS%20STAND%5D.%0A%0AFIRST%20FRAME%0ACOMPOSITION%3A%20the%20message%20is%20%5BWHAT%20THE%20FRAME%20SAYS%5D.%20Camera%20%5BWHERE%5D%20at%20%5BHEIGHT%5D%20m%2C%20%5BNUMBER%5D%C2%B0%20FOV%2C%20tilted%20%5BNUMBER%5D%C2%B0.%20%5BWHO%20IS%20ON%20WHICH%20THIRD%5D%3B%20%5BTHE%20BIG%20MASS%5D%3B%20%5BTHE%20SMALL%20MASS%5D%3B%20%5BWHAT%20RUNS%20ON%20A%20DIAGONAL%5D.%20Lit%20pocket%3A%20%5BTHE%20BRIGHTEST%20SPOT%5D.%20Contrast%20pair%3A%20%5BFOR%20EXAMPLE%20big%20vs%20small%5D.%0A%0AOPTICS%0A%5BKIND%20OF%20SHOT%5D%20at%20100%C2%B0.%20%5BKIND%20OF%20SHOT%5D%20at%2084%C2%B0.%20Macro%20at%2047%C2%B0.%20Final%20shot%20at%2063%C2%B0.%0A%0ACAMERA%20LIFE%0AThe%20camera%20is%20a%20living%20operator%20inside%20the%20fight%3A%20handheld%20shake%20in%20every%20shot%2C%20a%20hard%20jolt%20of%20the%20frame%20on%20every%20impact%2C%20whip%20pans%20that%20overshoot%20and%20snap%20back%2C%20crash%20zooms%20on%20reactions%2C%20late%20focus%20pulls%2C%20the%20lens%20getting%20splashed%2C%20dusted%20and%20knocked%20sideways.%20It%20runs%2C%20falls%20and%20flies%20with%20the%20fighters.%20Impact%20frames%20are%20the%20one%20moment%20it%20holds%20perfectly%20still.%0A%0ASHOTS%0A0%3A00%E2%80%930%3A02%20Camera%20%5BWHERE%5D%2C%20handheld.%20%5BTHE%20FIRST%20FRAME%20AS%20AN%20ACTION%5D.%0A0%3A02%E2%80%930%3A06%20Camera%20%5BWHERE%20AND%20HOW%20IT%20MOVES%5D.%20%5BONE%20CHAIN%20OF%20ACTIONS%2C%20WITH%20COUNTS%5D.%0A0%3A06%E2%80%930%3A10%20Camera%20%5BWHERE%20AND%20HOW%20IT%20MOVES%5D.%20%5BTHE%20NEXT%20CHAIN%20OF%20ACTIONS%5D.%0A0%3A10%E2%80%930%3A14%20A%20burst%20of%20%5BNUMBER%5D%20micro-shots%2C%20each%20from%20a%20new%20tilted%20position%3A%20%5BIMAGE%5D%3B%20%5BIMAGE%5D%3B%20%5BIMAGE%5D%3B%20%5BIMAGE%5D.%0A0%3A14%E2%80%930%3A18%20Camera%20%5BWHERE%5D.%20%5BTHE%20WIND-UP%5D.%20%5BNAME%5D%20says%20in%20%5BLANGUAGE%5D%3A%20%22%5BONE%20SHORT%20LINE%5D%22%0A0%3A18%E2%80%930%3A20%20Camera%20macro%20on%20%5BONE%20SMALL%20THING%5D%2C%20held%20still%2C%20total%20silence.%20%5BWHAT%20HAPPENS%20TO%20IT%5D.%0A0%3A20%E2%80%930%3A26%20Camera%20static%2C%20then%20shaking%20hard.%20%5BTHE%20BIG%20MOMENT%5D.%20%5BNUMBER%5D%20impact%20frames%20with%20a%20still%20camera%3A%20%5BCOLOUR%5D%20screen%20with%20black%20silhouettes%2C%20%5BCOLOUR%5D%20screen%20with%20black%20silhouettes%2C%20white%20negative.%20%5BWHAT%20IS%20LEFT%20AFTER%20IT%5D.%0A0%3A26%E2%80%930%3A30%20Camera%20handheld%2C%20low%2C%20%5BAN%20OBJECT%5D%20blurred%20in%20the%20foreground.%20%5BNAME%5D%20on%20the%20left%20third%20%5BA%20SMALL%20ACTION%5D%20and%20says%20in%20%5BLANGUAGE%5D%3A%20%22%5BONE%20SHORT%20LINE%5D%22%0A%0APHYSICS%0A%5BWHAT%20IS%20HEAVY%20AND%20HOW%20IT%20MOVES%5D.%20%5BWHAT%20IS%20LIGHT%20AND%20HOW%20IT%20MOVES%5D.%20%5BWHAT%20BREAKS%20AND%20HOW%5D.%0A%0ALIGHTING%0ALock%3A%20%5BONE%20MAIN%20LIGHT%5D%2C%20%5BTHE%20SHADOWS%5D%2C%20%5BTHE%20COLOUR%20ACCENTS%5D%3B%20%5BHOW%20THE%20LIGHT%20CHANGES%20AT%20THE%20END%5D.%0A%0AAUDIO%0AThe%20only%20music%20is%20%5BONE%20INSTRUMENT%5D%3A%20%5BHOW%20IT%20FOLLOWS%20THE%20ACTION%5D%2C%20total%20silence%20at%200%3A18%E2%80%930%3A20%2C%20%5BHOW%20IT%20COMES%20BACK%5D.%20%5BSOUND%20EFFECTS%2C%20ONE%20FOR%20EACH%20EVENT%5D.%0A%0ASTYLE%0AHand-drawn%202D%20anime%20action%20with%20clean%20confident%20line%20art%2C%20cel%20shading%20in%20two%20tones%20and%20painted%20backgrounds%20with%20real%20depth.%20Fight%20animation%20with%20bold%20smears%2C%20after-images%2C%20hand-drawn%20debris%2C%20dust%20and%20effects%2C%20strong%20poses%20and%20clear%20silhouettes.%20Animated%20on%20twos%20at%2012%20drawings%20per%20second%20with%20snappy%20timing.%20Every%20action%20is%20fast%20and%20decisive.%0A%0AQUALITY%0A4K%2C%20crisp%20lines%2C%20stable%20faces%2C%20hair%20and%20outfits%20from%20the%20first%20frame%20to%20the%20last%2C%20well-drawn%20hands%20and%20feet%2C%20consistent%20colours%2C%20consistent%20screen%20direction%2C%20every%20hit%20readable.%0A%0APOSITIVE%20CONSTRAINTS%0AEvery%20frame%20is%20asymmetric%3A%20the%20subject%20sits%20on%20a%20third%2C%20the%20action%20line%20runs%20on%20a%20diagonal%2C%20and%20a%20blurred%20foreground%20object%20gives%20depth%20in%20every%20shot%20outside%20macro%20range.%20Each%20character%20keeps%20exactly%20the%20described%20look%20in%20every%20shot.%20All%20blood%20is%20glossy%20ink-black%20liquid%20with%20a%20thin%20white%20highlight.%20All%20signs%2C%20screens%20and%20labels%20show%20abstract%20colour%20blocks%20and%20simple%20pictograms.%20Every%20spoken%20line%20is%20in%20%5BLANGUAGE%5D.%20Shots%20are%20joined%20by%20hard%20cuts%20unless%20a%20move%20is%20described%20as%20continuous.&model=claude-fable-5-2>

Paste the prompt Claude gave you over the template and run it in Kling 4.5 Preview

Or fill in every square bracket yourself. No fight in your scene? Take out CAMERA LIFE, the line about blood and the fight words in STYLE and QUALITY

~~~text
SCENE CONTEXT
[LENGTH]-second hand-drawn 2D anime [KIND OF SCENE]. [THE ONE IDEA OF THE SCENE, ONE OR TWO SENTENCES]. Exactly [NUMBER] characters: [NAME] and [NAME]. Tone: [THREE WORDS].

CHARACTERS
[NAME]: [man or woman] about [AGE], [BUILD], [HAIR], [OUTFIT FROM TOP TO SHOES], [ONE DETAIL THAT NEVER CHANGES]. [NAME]: [THE SAME FOR THE SECOND CHARACTER].

LOCATION MAP
[ONE PLACE]. [WHAT STANDS WHERE, WITH COUNTS AND METRES]. [WHERE THE CHARACTERS STAND].

FIRST FRAME
COMPOSITION: the message is [WHAT THE FRAME SAYS]. Camera [WHERE] at [HEIGHT] m, [NUMBER]° FOV, tilted [NUMBER]°. [WHO IS ON WHICH THIRD]; [THE BIG MASS]; [THE SMALL MASS]; [WHAT RUNS ON A DIAGONAL]. Lit pocket: [THE BRIGHTEST SPOT]. Contrast pair: [FOR EXAMPLE big vs small].

OPTICS
[KIND OF SHOT] at 100°. [KIND OF SHOT] at 84°. Macro at 47°. Final shot at 63°.

CAMERA LIFE
The camera is a living operator inside the fight: handheld shake in every shot, a hard jolt of the frame on every impact, whip pans that overshoot and snap back, crash zooms on reactions, late focus pulls, the lens getting splashed, dusted and knocked sideways. It runs, falls and flies with the fighters. Impact frames are the one moment it holds perfectly still.

SHOTS
0:00–0:02 Camera [WHERE], handheld. [THE FIRST FRAME AS AN ACTION].
0:02–0:06 Camera [WHERE AND HOW IT MOVES]. [ONE CHAIN OF ACTIONS, WITH COUNTS].
0:06–0:10 Camera [WHERE AND HOW IT MOVES]. [THE NEXT CHAIN OF ACTIONS].
0:10–0:14 A burst of [NUMBER] micro-shots, each from a new tilted position: [IMAGE]; [IMAGE]; [IMAGE]; [IMAGE].
0:14–0:18 Camera [WHERE]. [THE WIND-UP]. [NAME] says in [LANGUAGE]: "[ONE SHORT LINE]"
0:18–0:20 Camera macro on [ONE SMALL THING], held still, total silence. [WHAT HAPPENS TO IT].
0:20–0:26 Camera static, then shaking hard. [THE BIG MOMENT]. [NUMBER] impact frames with a still camera: [COLOUR] screen with black silhouettes, [COLOUR] screen with black silhouettes, white negative. [WHAT IS LEFT AFTER IT].
0:26–0:30 Camera handheld, low, [AN OBJECT] blurred in the foreground. [NAME] on the left third [A SMALL ACTION] and says in [LANGUAGE]: "[ONE SHORT LINE]"

PHYSICS
[WHAT IS HEAVY AND HOW IT MOVES]. [WHAT IS LIGHT AND HOW IT MOVES]. [WHAT BREAKS AND HOW].

LIGHTING
Lock: [ONE MAIN LIGHT], [THE SHADOWS], [THE COLOUR ACCENTS]; [HOW THE LIGHT CHANGES AT THE END].

AUDIO
The only music is [ONE INSTRUMENT]: [HOW IT FOLLOWS THE ACTION], total silence at 0:18–0:20, [HOW IT COMES BACK]. [SOUND EFFECTS, ONE FOR EACH EVENT].

STYLE
Hand-drawn 2D anime action with clean confident line art, cel shading in two tones and painted backgrounds with real depth. Fight animation with bold smears, after-images, hand-drawn debris, dust and effects, strong poses and clear silhouettes. Animated on twos at 12 drawings per second with snappy timing. Every action is fast and decisive.

QUALITY
4K, crisp lines, stable faces, hair and outfits from the first frame to the last, well-drawn hands and feet, consistent colours, consistent screen direction, every hit readable.

POSITIVE CONSTRAINTS
Every frame is asymmetric: the subject sits on a third, the action line runs on a diagonal, and a blurred foreground object gives depth in every shot outside macro range. Each character keeps exactly the described look in every shot. All blood is glossy ink-black liquid with a thin white highlight. All signs, screens and labels show abstract colour blocks and simple pictograms. Every spoken line is in [LANGUAGE]. Shots are joined by hard cuts unless a move is described as continuous.
~~~

---

# 03 / THE RULES

## 001 / Say it in numbers

- Start with the length: “30-second hand-drawn 2D anime fight”
- The camera in numbers: height in metres, lens in degrees, tilt in degrees
- The place in numbers: “Twelve stone pillars stand in a ring 14 m across”, “The two stand 12 m apart”
- Count the cast and the action: “Exactly two characters”, “a chain of six straight punches”, “Four impact frames”

## 002 / Lock the character with words

- One sentence per character: man or woman, age, build, hair, the outfit from top to shoes
- Add one small detail that never changes: a red cord on the wrist, a white ribbon, a golden bell
- Write the name in capitals and use it in every shot
- Name the detail again in every shot where it is seen

## 003 / Open on a designed frame

- Start FIRST FRAME with “COMPOSITION: the message is…” and say it in one sentence
- Put the subject on a third and the action on a diagonal
- Name the big mass and the small mass of the frame
- End with “Lit pocket:” for the brightest spot and “Contrast pair:” for the idea, like “big vs small” or “hide vs show”

## 004 / Write the timeline

- One line per shot: the seconds, then the camera, then the action
- No gaps: the last timecode ends on the length of the video
- 5 to 9 shots for 16 to 35 seconds, most of them 2 to 5 seconds long
- Make the first shot 2 seconds: the first frame as an action
- Pack fast images into one line: “A burst of five micro-shots, each from a new tilted position”
- Before the peak, 2 seconds of “total silence” on a still macro shot
- Write the peak of a fight as impact frames, each with its colour: “white screen with black silhouettes”
- End quiet: one character on a third and one short line

## 005 / One instrument, one silence

- Start AUDIO with “The only music is…” and name one instrument
- Tie it to the picture: “one hit on every pillar wipe”, “one kick drum per stride”
- Write the silence twice with the same seconds: in SHOTS and in AUDIO
- Then list the sound effects, one for each event
- Put a spoken line inside its shot: the name, “says in Japanese:”, then the words
- Lock the language again in the last block: “Every spoken line is in Japanese”

## 006 / Keep three blocks the same

- STYLE, QUALITY and POSITIVE CONSTRAINTS are the same in all my prompts: copy them from the template
- STYLE gives the timing of the drawing: “Animated on twos at 12 drawings per second”
- QUALITY holds the character: “stable faces, hair and outfits from the first frame to the last”
- POSITIVE CONSTRAINTS keeps signs and screens as “abstract colour blocks and simple pictograms” and joins the shots by hard cuts
- Write what should be in the frame. None of my prompts has a list of things to avoid

---

# 04 / QUIET SCENE, CHASE OR FIGHT

## 001 / Quiet scene

- A few shots of about 3 seconds each, macro and a still camera
- Small exact actions: “a drop of sweat runs down his temple”
- The music is a sound of the place: “the rhythm of the wheels on the rails”

## 002 / Chase

- The camera travels with the runner: “runs beside her”, “runs backward ahead of her”
- Fix the direction once: “always runs left to right, always on the left third, always at the same size”
- Cut on the body: “Match cut on her arm swing”
- Lock the music to the steps: “one kick drum per stride”

## 003 / Fight

- Add CAMERA LIFE: a handheld camera that jolts on every impact and holds still only on impact frames
- Give each fighter a way of moving: heavy and slow against light and exact
- Build it as long handheld shots, one burst of micro-shots, the silence, the impact frames and a quiet last shot
- Count the blows and say what each one does: “a chain of six straight punches”, “steel dents and keeps the dent”
- Give blood one line in the last block: “All blood is glossy ink-black liquid with a thin white highlight”

## 004 / One take

- Say it in SCENE CONTEXT: “filmed as ONE continuous handheld shot”
- Give OPTICS one lens: “One lens for the whole shot”
- Start every line with the same camera going on: “The same shot backs up the stairs”, “The camera swings round”

---

# 05 / DRAFT FIRST

- Run the prompt as a 480p draft
- Check the order of the shots, the cuts, the lines and the silence
- Fix the text and run the draft again
- Render the same clip in 1080p

Good to know:

One generation is 3 to 45 seconds
A 480p draft or a 1080p final
A text prompt, with an optional start frame and end frame
Sound comes with the picture: dialogue, singing, music and sound effects
A 45-second clip is 45 credits as a draft and 112.5 credits in 1080p
# How I Made ORIGAMI POP with Kling 4.5

https://higgsfield.ai/@agrooo/blogs/how-i-made-origami-pop-with-kling-4-5

How I Made ORIGAMI POP: a Papercraft Pop Music Video Built on the Song First

This article reflects Higgsfield as of December 20, 2026. Screens, models and credit costs may change.
I made ORIGAMI POP, an 89-second papercraft pop music video, for the Higgsfield RUN:TIME Sakuga hackathon. At midnight an old pop-up book opens on a desk, a golden origami crane folds itself out of a flat sheet, and a paper band (a red fox, a teal frog and a paper airplane) performs an original pop song across three paper worlds. When the song ends, the book slams shut and only the crane flies out of the window.
Tools: Nano Banana 3 for every image, Kling 4.5 for the animation (both on Higgsfield), Flow Music for the song, DaVinci Resolve for the edit.
Here is exactly how I made it, step by step, with the full prompts at the end.




[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IDsZPtBZSAz02OhcIfeysdtEPe%2Ff09e1d18-851a-47bf-8828-89d57839e32e.png&w=1280&q=85>)

# Step 1. Lock the look with one style frame

Before any character sheet, I made one cinematic still that answers every style question at once: material, lighting, color and energy.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IDsZPtBZSAz02OhcIfeysdtEPe%2F4a436137-0d73-4076-9bd8-8ef7f4c52e80.png&w=1280&q=85>)

## 1-1 Describe the material, not just the subject

"Papercraft" alone gives you smooth illustration. I described the paper itself: visible paper fibers, crisp folded edges, layered cut-out depth, soft paper shadows, "like a high-end stop-motion paper diorama". That one line carried the whole film.

## 1-2 Pick one color and protect it

The golden-yellow crane is the only yellow in the film. That makes it read as the lead singer in every shot, even in a crowded frame. But the model loves to sneak yellow in, so I closed every door:
- The stage light and the desk lamp are white, not warm (warm light turns the whole image yellow).
- The confetti is red, teal, blue and white only.
- The moon and the stars are white.

Write it as a rule and as negatives: "The golden-yellow crane is the ONLY yellow thing in the whole image" plus "no yellow confetti, no yellow lights, no warm yellow lighting".

## 1-3 No mouths

All characters have dot eyes and no mouths. In a music video this is a gift: no lip sync to fail, and the "singing" is done with head and wing movements.




# Step 2. Make the song first

This is the most important decision in the whole film. I wrote the lyrics and made the song **before** any video, then wrote every shot to the song's exact seconds.This is the most important decision in the whole film. I wrote the lyrics and made the song **before** any video, then wrote every shot to the song's exact seconds.

## 2-1 Write the structure in seconds

In Flow Music I gave the lyrics with section tags, and a style prompt with a timed structure: intro 0–6 s, verse 6–18, pre-chorus 18–24, chorus 24–36, chant 36–42, and so on. The result landed almost to the second.

## 2-2 Put a silence in the song

One full beat of silence right before the final chorus (60–61 s) became the strongest moment in the film: the whole band freezes at the top of a paper wave, and the final chorus explodes after it. A hole in the music is a hook.

## 2-3 Measure the result

I asked for 118 BPM and it came out at 120 BPM. That turned out perfect: one beat is exactly 0.5 s and one bar is exactly 2 s, so every cut and every move is easy to place. Measure your song before you write the video prompts, because the real timings are the ones that matter.

## 2-4 Check the exported lyric timings

Flow Music exported the lyrics as an SRT file, but its timings were about 6 seconds early (the singing really starts at 6.1 s). Check the subtitle file against the audio before you build captions on it.

# Step 3. One reference board with everything



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IDsZPtBZSAz02OhcIfeysdtEPe%2F3937dd9b-a07b-4842-a400-5f402d919790.png&w=1280&q=85>)

Kling 4.5 gets one image: a single board that holds every character, prop and location, all in the style of the style frame.

- **Top row:** the crane from three angles, the fox and the frog from two angles each, the plane.
- **Middle row:** the paper crowd, the book closed and half open, the confetti, a paper spotlight.
- **Bottom row:** the three pop-up worlds, one for each part of the song: the paper city, the paper ocean, paper outer space.
- **Right side:** the whole room at night, with the window **slightly open**, because the crane escapes through it in the last shot.

Check the board for color leaks before you use it. The moon and stars are the first things to turn yellow.

# Step 4. Two 45-second videos timed to the song

The song is 84 seconds, so I split it into two Kling 4.5 generations of 45 seconds each, and split them at a natural seam: a giant page flip. V1 ends with the page starting to turn; V2 starts on the ocean page.

## 4-1 Song seconds become shot seconds

Every beat in the prompt is a time range that matches the song:
- 0.5–6 s (intro): the camera cranes down to the book, it opens, the city pops up "layer by layer on the beat", spotlights click on one per beat.
- 6–12 s: the flat yellow sheet folds itself into the crane, crease by crease.
- 24–36 s (chorus): "THE DROP. The confetti cannons explode."
- 36–42 s (the "Pop!" chant): "four hard freezes, one on each pop accent".
In V2, clip time 0.5 s equals song time 45 s, and the freeze sits exactly on the silence.

## 4-2 Tell the model the tempo

"All dance moves hit hard on a steady pop beat at 120 BPM: a move every half second, a big accent every two seconds." The model won't hit the beat perfectly, but most of the cuts landed on the beat or within a few frames of it, and the rest are easy to nudge in the edit.

## 4-3 Give the band signature moves

A music video needs moves people remember. I named three and described each one: **FOLD** (fold in half and snap open), **FLIP** (flip over like a turning page), **POP**

(drop flat into the page and pop up again). They come back in both choruses, the same way a hook comes back in a song.

## 4-4 A visual hook for every musical hook

Every chorus turns the page to a new world: city, then ocean, then space. The song repeats, the picture never does.

## 4-5 Name the camera moves

Without camera directions you get a flat front view. I named a move for almost every beat: crane shot, 180° and 360° orbits, whip pans between entrances, a top-down star formation, a POV ride on the paper airplane between the buildings, a freeze frame, and a dolly zoom on the crane at the climax.

## 4-6 The board for half a second, then cut

Each prompt opens with "0–0.5s: Display the complete reference board from @Image 1, held perfectly still. Hard cut into the animated story." This keeps the board from morphing into the film. Trim those frames in the edit.

## 4-7 No music in the clips

I asked for paper sound effects only: page flips, folding, clicks, confetti pops, whooshes, "total silence during the freeze". No music, no singing. The real song goes on top in the edit, and the paper sounds sit under it.

## Step 5. The ending and the edit



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IDsZPtBZSAz02OhcIfeysdtEPe%2F9d16a958-154c-44d2-9b84-58b703987487.png&w=1280&q=85>)

### 5-1 A still title card

The title card is a still image from Nano Banana 3: the closed book, the crane taking a small bow on top of it, the title folded from golden paper. No animation needed. In the edit, an iris closes on the crane.

### 5-2 Cut on the bar

At 120 BPM every bar is 2 seconds, so I moved the cuts that were a few frames off onto the beat, and lined the freeze up with the silence.

### 5-3 Karaoke lyrics in gold

The lyrics are on screen as karaoke captions: each word fills from white to the crane's gold as it is sung. The film works on mute, and people can sing the chorus along.

### 5-4 End on the hook

Under the title card I reused the "Pop! Pop! Origami pop!" chant and faded it out over 5 seconds, so the last thing you hear is the hook.

## What I learned

- Song first, picture second. When the music is locked, every prompt has a clock.
- One color, protected everywhere. Say it as a rule and close every door with negatives: lights, confetti, moon, stars.
- No mouths = no lip-sync problems.
- A silence is a hook. The freeze on the silent beat is the moment people remember.
- One board, two long clips, split at a natural seam.

## Step 6. The prompts I used (full text)

### Style frame (Nano Banana 3, 16:9, no reference)

A cinematic still from a handmade papercraft pop musical: everything is made of real folded and cut paper, like a high-end stop-motion paper diorama, with visible paper fibers, crisp folded edges, layered cut-out depth and soft paper shadows.
Scene: at night, an old open pop-up book lies on a dark wooden desk. Its pages rise up into a small concert stage: a pop-up paper city skyline with tiny lit windows folds up behind the stage, paper spotlights on folded paper stands, and a layered paper crowd of tiny cut-out silhouettes at the front edge of the page.
On the stage, an origami pop band freezes mid-dance in a big synchronized pose:
- in the center, the lead singer: a GOLDEN-YELLOW origami crane standing upright like a performer, wings spread wide, neck lifted, simple dot eyes and no mouth;
- on the left, a red origami fox with a sharp folded tail, mid-spin;
- on the right, a teal origami frog mid-jump;
- behind them, a white-and-blue paper airplane character hovering like a backup dancer.
Paper confetti in red, teal, blue and white bursts through the air around them. Dramatic low camera angle close to the page, shallow depth of field, the background city slightly out of focus. Cool white stage light and soft blue moonlight from a window; the desk lamp gives neutral white light, not warm.
The golden-yellow crane is the ONLY yellow thing in the whole image: no yellow confetti, no yellow lights, no yellow paper anywhere else.
Characters have simple dot eyes and NO mouths.
Clean image with NO typography of any kind: no text, no letters, no printed words on the book pages, no watermark.
Negatives: no other yellow objects, no warm yellow lighting, no mouths, no humans, no photoreal animals, no plastic, no 3D CGI shine, no famous characters.

### Song: lyrics (Flow Music)

[Intro - page flip, finger snaps, music box hook]

[Verse 1 - bright female pop vocal]
Midnight on the desk, the lights go low,
one little crease and the paper starts to glow,
lift up the page and watch it unfold,
a city made of paper and a heart of gold.

[Pre-Chorus - building]
One fold, two fold, flip it on the beat,
paper on the floor and paper on my feet!

[Chorus - big hook]
Fold it, flip it, pop it up!
Spin it, stack it, never stop!
Every page a brand-new stage,
fold it, flip it, pop it up!

[Post-Chorus - group chant]
Pop! Pop! Origami pop!
Pop! Pop! Origami pop!

[Verse 2]
Turn the page, now we're out at sea,
paper waves are dancing next to me,
cut a star and pin it to the sky,
fold a pair of wings and let it fly.

[Pre-Chorus]
One fold, two fold, flip it on the beat,
paper on the floor and paper on my feet!

[Silence - one beat]

[Final Chorus - key change, everyone]
Fold it, flip it, pop it up!
Spin it, stack it, never stop!
Every page a brand-new stage,
fold it, flip it, pop it up!

[Outro - group chant, then whisper]
Pop! Pop! Origami pop!
...pop.

### Song: style prompt (Flow Music)

Original upbeat modern pop song, 118 BPM, exactly 84 seconds, catchy and bright like a dance music video, sung in clear American English. Lead vocal: a bright, playful young female pop voice. Group vocals and crisp shouted chants on the post-chorus. Production: punchy drums, handclaps and finger snaps, bouncy synth bass, plucky synths, a music box melody as the main hook, paper-rustle and page-flip sound textures used as percussion, big risers and drops.
Structure with exact timing:
0–6 s: intro, a page-flip sound, finger snaps and the music box hook.
6–18 s: verse 1, light and groovy.
18–24 s: pre-chorus, building with a riser.
24–36 s: chorus, full drop, the big "Fold it, flip it, pop it up!" hook.
36–42 s: post-chorus chant "Pop! Pop! Origami pop!" with hard stops on every "Pop!".
42–54 s: verse 2, groovier with a dance beat.
54–60 s: pre-chorus, building higher.
60–61 s: one beat of total silence.
61–75 s: final chorus with a key change, biggest energy, extra layers.
75–82 s: outro chant, music pulls back.
82–84 s: a soft whispered "pop" and a final page-flip sound, then silence.
No in-the-style-of any real artist.

### Reference board B01 (Nano Banana 3, 16:9, image 1 = style frame)

One single character, prop and location reference board for a handmade papercraft pop musical, 16:9, laid out in clean separate panels on a plain light grey paper background. Everything is made of real folded and cut paper exactly like image 1: visible paper fibers, crisp folds, layered cut-out depth, soft paper shadows, stop-motion diorama look. Use image 1 for every design (identity only). The ONLY yellow anywhere on the board is the golden-yellow origami crane.
TOP ROW, left to right: THE CRANE, the lead singer: a golden-yellow origami crane standing upright like a performer, front view with wings spread wide, side view, and a three-quarter view mid-spin with wings folded up; simple dot eyes, NO mouth. Then THE FOX: a red origami fox with a sharp folded tail, front view and mid-spin. Then THE FROG: a teal origami frog, front view and mid-jump. Then THE PLANE: a white-and-blue paper airplane character with dot eyes on its nose, flying.
MIDDLE ROW: a row of the tiny grey cut-out paper crowd silhouettes with raised hands; the old pop-up book CLOSED on the dark wooden desk; the same book HALF OPEN with paper starting to rise; a burst of paper confetti in red, teal, blue and white; a small folded paper spotlight on a truss stand.
BOTTOM ROW, three larger pop-up page worlds, all made of paper and all without people: 1) the pop-up PAPER CITY at night with tiny lit windows (from image 1); 2) a pop-up PAPER OCEAN with layered folded paper waves, a paper moon and a little paper boat; 3) a pop-up PAPER SPACE with cut-out planets, folded paper stars on threads and a crescent paper moon, in blues and whites.
RIGHT SIDE, a large panel: the whole room at night, the dark wooden desk with the open pop-up book stage glowing under white light, pencils in a cup, a tall window with blue moonlight, slightly open.
Characters always have simple dot eyes and NO mouths.
Clean image with NO typography of any kind: no text, no letters, no labels, no numbers, no printed words on the book pages, no watermark.
Negatives: no other yellow objects, no yellow stars, no yellow moon, no warm yellow lighting, no mouths, no humans, no photoreal animals, no plastic, no 3D CGI shine, no famous characters.

### V1: the opening and the first chorus (Kling 4.5, 45 s, 16:9, image 1 = B01, song 0–45 s)

A handmade papercraft pop music video: at night an old pop-up book opens on a desk, a paper city rises into a concert stage, and an origami pop band led by a golden-yellow crane performs a high-energy dance number with signature moves and a big chorus drop.

CHARACTERS AND OBJECTS, matching the supplied reference board in @Image 1:
THE CRANE: the golden-yellow origami crane lead singer, top-left panels. Stands upright like a performer, dot eyes, NO mouth. The only yellow thing in the film.
THE FOX: the red origami fox with a sharp folded tail. THE FROG: the teal origami frog. THE PLANE: the white-and-blue paper airplane character with dot eyes.
THE CROWD: the tiny grey cut-out paper silhouettes with raised hands.
THE BOOK: the old pop-up book on the dark wooden desk, closed and opening; the paper spotlights on truss stands; the red, teal, blue and white paper confetti.
THE WORLDS: the pop-up PAPER CITY page; the room at night with the tall window and blue moonlight.
Everything is real folded and cut paper: visible fibers, crisp folds, layered depth, stop-motion diorama feel.

All dance moves hit hard on a steady pop beat at 120 BPM: a move every half second, a big accent every two seconds.

0–0.5s: Display the complete reference board from @Image 1, held perfectly still. Hard cut into the animated story.

0.5–6s: Slow crane shot descending from the moonlit window down to the closed pop-up book on the dark desk. The cover flips open by itself. The paper city pops up layer by layer on the beat, building after building, and four paper spotlights unfold and switch on one by one with a click on each beat.

6–12s: In the center of the empty stage, a flat golden-yellow sheet of paper folds itself up into the crane in a fast sakuga-style origami transformation, crease by crease. The crane opens its wings in the spotlight. Slow 180-degree orbit around the crane as it "sings" with head and wing movements, no mouth.

12–18s: Quick whip pans between entrances, one on each accent: the paper crowd pops up along the front edge of the page with hands raised; the fox slides in from the left riding a curling page corner; the frog lands from a huge jump on the right; the plane loops overhead leaving a dotted paper trail.

18–24s: Build-up: the band lines up behind the crane in formation, stepping in sync, steps getting faster and faster. Low dolly push-in toward them. Paper confetti cannons fold out at the edges of the stage, ready. Tension rising.

24–36s: THE DROP. The confetti cannons explode. The band performs the three signature moves together, perfectly on the beat: FOLD (all four fold in half and snap open), FLIP (they flip over like a turning page), POP (they drop flat into the page and pop up again). Camera: a top-down overhead shot of the band forming a star shape; a fast 360-degree orbit; the crane leaps high and spins with its wings out in a brief slow motion; then a POV shot riding on the paper plane, flying fast between the paper city buildings and swooping back over the cheering crowd to the stage.

36–42s: Four hard freezes, one on each "pop" accent, each a different bold group pose with a camera snap-zoom on the crane; between the freezes, quick shuffles; the paper crowd jumps.

42–45s: The crane points one wing up to the sky. The whole page under the band begins to turn like a giant page flip, lifting the stage into the air. Hard cut.

VISUAL STYLE:
High-end handmade papercraft stop-motion look: real folded and cut paper, visible paper fibers, crisp folds, layered cut-out depth, soft paper shadows, slight stop-motion texture. Bold music-video energy: snappy synchronized choreography, sakuga-style transformation and impact moments, confetti bursts, fast whip pans, orbits, crane shots, a POV fly-through and brief slow motion on the big moments. Characters have dot eyes and no mouths. No long static moments.

STRICT COLOR CONTINUITY:
Full color paper world: red fox, teal frog, white-and-blue plane, grey crowd, cream book pages, dark wood, cool white stage light and blue moonlight.
Golden yellow ONLY on the crane. No yellow confetti, no yellow lights, no warm yellow lighting, no yellow moon, no yellow stars, no yellow paper anywhere else.

SOUND:
Paper sound effects only, synchronized with the action: page flips, paper folding and crinkling, spotlight clicks, confetti pops, paper whooshes, the crowd's paper rustle. No music, no singing, no voices, no narration, no subtitles.

RULES:
Use @Image 1 as the single visual reference. The board appears only for the first half-second; never show panels or split screens after that.
Exactly one crane, one fox, one frog, one plane.
Characters never have mouths. Everything stays paper. No humans, no hands, no text on the pages, no watermarks, no on-screen text.
Total duration: 45 seconds. Cinematic 16:9.

### V2: the ocean, the silence, space and the ending (Kling 4.5, 45 s, 16:9, image 1 = B01, clip 0.5 s = song 45 s)

The second half of a handmade papercraft pop music video: the pop-up book turns to a paper ocean where the origami band keeps dancing, everything freezes in one beat of silence, the page flips to paper outer space for the biggest final chorus, then the book slams shut and only the golden crane escapes through the window.

CHARACTERS AND OBJECTS, matching the supplied reference board in @Image 1:
THE CRANE: the golden-yellow origami crane lead singer, dot eyes, NO mouth. The only yellow thing in the film.
THE FOX: the red origami fox. THE FROG: the teal origami frog. THE PLANE: the white-and-blue paper airplane character with dot eyes.
THE CROWD: the tiny grey cut-out paper silhouettes.
THE BOOK: the old pop-up book on the dark wooden desk; the paper spotlights; the red, teal, blue and white paper confetti.
THE WORLDS: the pop-up PAPER OCEAN page with folded paper waves, a white paper moon and a paper boat; the pop-up PAPER SPACE page with cut-out planets, white folded paper stars on threads and a white crescent moon; the room at night with the tall window slightly open and blue moonlight.
Everything is real folded and cut paper: visible fibers, crisp folds, layered depth, stop-motion diorama feel.

All dance moves hit hard on a steady pop beat at 120 BPM: a move every half second, a big accent every two seconds.

At the start the page has just flipped: the band now stands on the PAPER OCEAN page.

0–0.5s: Display the complete reference board from @Image 1, held perfectly still. Hard cut into the animated story.

0.5–9.5s: The paper ocean: layered folded waves roll in rhythm like a stage floor. The band dances on top of the waves: the frog surfs a paper wave, the fox does spins on the paper boat, the plane skims low over the water, and the crane leads in the center with big wing moves. Camera: a low tracking shot gliding along the waves, then a whip pan to a side angle, then a fast crane shot rising above the ocean page.

9.5–15.5s: Build-up: the band climbs a growing paper wave together, stepping in sync, faster and faster, the wave rising higher and higher behind them like a wall. Slow dolly push-in on the crane at the crest of the wave.

15.5–17s: EVERYTHING FREEZES in total stillness: the band mid-leap at the top of the wave, confetti hanging motionless in the air, the camera completely still. One beat of silence.

17–18.5s: The page flips over in one fast whoosh, and the band lands on the PAPER SPACE page.

18.5–30.5s: THE FINAL CHORUS in paper outer space, the biggest moment: the band repeats the three signature moves together, perfectly on the beat: FOLD (fold in half and snap open), FLIP (flip over like a page), POP (drop flat into the page and pop up). The crane flies a loop around a cut-out planet, the frog jumps from planet to planet, the fox rides the white crescent moon like a swing, the plane loops around a ringed planet. Camera: a fast 360-degree orbit, a top-down shot of the band forming a star shape among the paper stars, and a dramatic dolly-zoom on the crane at the climax as a huge confetti burst explodes.

30.5–36.5s: The outro: the band takes a bow together, the paper crowd cheers, the energy pulls back. The book slowly begins to close around them while they wave. The camera pulls up and out of the book.

36.5–40s: The book slams shut with a soft "pop" puff of paper dust. A beat of stillness on the closed book on the dark desk. Then the golden-yellow crane slips out between the pages, unfolds its wings and flies across the dark room and out through the open window into the blue moonlight.

40–45s: Wide shot of the window: a tiny golden crane silhouette crossing the white moon. Hold.

VISUAL STYLE:
High-end handmade papercraft stop-motion look: real folded and cut paper, visible paper fibers, crisp folds, layered cut-out depth, soft paper shadows, slight stop-motion texture. Bold music-video energy: snappy synchronized choreography, sakuga-style impact moments, confetti bursts, fast whip pans, orbits, crane shots, a dolly-zoom, one dramatic freeze frame. Characters have dot eyes and no mouths. No long static moments except the freeze and the final hold.

STRICT COLOR CONTINUITY:
Full color paper world: red fox, teal frog, white-and-blue plane, grey crowd, deep-blue paper ocean and space, white moon and stars, cream pages, dark wood, cool white light and blue moonlight.
Golden yellow ONLY on the crane. No yellow moon, no yellow stars, no yellow planets, no yellow confetti, no warm yellow lighting, no yellow paper anywhere else.

SOUND:
Paper sound effects only, synchronized with the action: paper waves rustling, page flips, folding and crinkling, confetti pops, a whoosh, total silence during the freeze, a soft book slam, a paper wing flutter. No music, no singing, no voices, no narration, no subtitles.

RULES:
Use @Image 1 as the single visual reference. The board appears only for the first half-second; never show panels or split screens after that.
Exactly one crane, one fox, one frog, one plane.
Characters never have mouths. Everything stays paper. No humans, no hands, no text on the pages, no watermarks, no on-screen text.
Total duration: 45 seconds. Cinematic 16:9.

### Title card (Nano Banana 3, 16:9 still, image 1 = B01, image 2 = style frame)

End title card for a handmade papercraft pop musical, 16:9, still image. Use image 1 for the designs and image 2 for the lighting and mood (identity only). Everything is real folded and cut paper: visible paper fibers, crisp folds, soft paper shadows.
Composition: the old pop-up book lies CLOSED on the dark wooden desk at night, lit by soft blue moonlight from the window and one gentle white spotlight. Standing on top of the closed book, the golden-yellow origami crane takes a small bow, wings folded, dot eyes, no mouth. A few red, teal, blue and white paper confetti pieces rest on the desk around the book. Calm, quiet, the show is over.
Above the book, centered, the title "ORIGAMI POP" in big bold rounded letters that look cut and folded from golden-yellow paper, with crisp paper folds, a thin dark edge and a soft paper shadow, like a paper sign floating on thin threads.
Under the title, small clean white capitals: "A FILM BY MAHMOUD ABDELSATTAR".
Leave clear dark space around the text so it reads easily.
Spell the text exactly: "ORIGAMI POP" and "A FILM BY MAHMOUD ABDELSATTAR". No other text, no printed words on the book cover, no logos, no watermark.
Negatives: no other yellow objects except the title and the crane, no warm yellow lighting, no mouths, no humans, no misspelled text, no extra words, no plastic, no 3D CGI shine.

# Thanks for reading! If you try the song-first method, tag me: I'd love to see what you make. 💛
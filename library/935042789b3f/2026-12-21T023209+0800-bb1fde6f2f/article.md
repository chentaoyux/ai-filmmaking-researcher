# ONE BUTTON: how I made a 48-hour film where pixels turn real

https://higgsfield.ai/@rozaliyaka/blogs/one-button-pixels-turn-real

## Made for the Higgsfield Runtime hackathon · 48 hours · Nano Banana 3 + HappyWan Prime

### The idea

In this world, everything people make is pixel art: the furniture, the tea set, even the houseplant. Only nature grown by itself is real. A grandmother waters her pixel flower and sighs: "Just once… I'd like to smell it."

Her grandson drops off a new TV remote with a single green button: "Gran, it's one button. You can't get it wrong." She presses it, and the room starts turning real.

The whole film rests on one visual rule: photoreal people inside a pixel world. Every prompt below protects that rule.

#### Step 1. Character sheet

Before any video, I made one reference sheet of the grandmother: a close portrait, a front view and a back view on a neutral background. That one image kept her face and wardrobe stable across every shot.


PROMPT · Nano Banana 2.1

A straight-on triptych studio shot shows three photographs of the same 70-year-old Uzbek grandmother side by side in a horizontal frame, against a plain seamless mid-gray background. Each panel is crisp and clean, separated by narrow gutters. In the left panel, a close three-quarter portrait shows her soft, round Central Asian face: full cheeks, deep crow's feet, heavily creased forehead, deep nasolabial folds and a small mouth with a faint mischievous upturn at the corners. Her warm brown eyes look just past the lens with a kind, slightly sly gaze. Grey hair is tucked under a light cream cotton headscarf, wrapped loosely around her neck below the chin, never covering the chin or mouth. Her skin is warm, sun-weathered, with visible pores, age spots and natural redness on the cheeks. In the central panel, her full body is shown from the front, cropped at the neck. She is short and soft-bodied with slightly rounded shoulders, hands loosely clasped in front of her. She wears a terracotta hand-knitted cardigan with a chunky rib texture, unbuttoned, over a long loose dress in a muted plum-and-cream ikat pattern reaching her ankles, thick grey wool socks and soft brown felt house slippers. The right panel shows the same body from behind, cropped at the neck. Across all three panels, a single soft daylight source from camera-left lights the subject, with gentle falloff and no hard-edged shadows. No retouching and no makeup, every wrinkle and mark shown objectively. The overall look is clinical and observational, with a warm, quietly playful mood.

Tip: "headscarf below the chin, never covering the chin or mouth" matters for lip-sync later. A covered mouth breaks it.

@grandson

Character

@grandma

Character

#### Step 2. Pixel props

Each pixel object got its own clean product shot, so the video model sees exactly one object and nothing else.

PROMPT · Nano Banana 2.1

a single potted houseplant made entirely of tiny voxel cubes like low-resolution pixel art, flat bright acid lime-green leaves, flat terracotta pixel pot, hard cube edges, no texture, centered on a plain seamless light grey background, soft even studio light, product shot


I made the remote the same way: a grey voxel remote with one round glowing green button. For the grandson's sneakers I used Nano Banana Pro with a simple prompt: plain white sneakers, no logos, no text, no brand marks. Brand marks in the frame are a problem in a contest.

@pixelflower

Prop

#### Step 3. One room, two states

The trick that made the transformation work: two references of the same room. One is the pixel living room, the other is the same room overgrown with real flowers and vines. The prompt tells the model to switch from the first to the second at a specific stage and to "carry this geometry identically." The window stays on the left and the doorway on the right, so the room doesn't jump between shots.

@room

Location

@greenroom

Location

#### Step 4. Voices first, video second

I prepared every line as a separate audio file before generating video, with the emotion written into the file name: [sighs] Just once… I'd like to smell it, [distracted] Gran, it's one button, [suspicious] Hm. Then each clip got its recording attached as audio_1 with a strict rule: speak exactly this recording, lips in sync, mouth closed at all other times.

#### Step 5. Video prompts

All clips were made in HappyWan Prime (the first test clip in HappyWan). Every prompt follows the same structure: references → [Blocking] → [Stages] → [Maintain consistency] → [Lighting] → [Style] → [Audio]. Here is the transformation shot:

PROMPT · HappyWan Prime

<<<grandma>>> defines <GRANDMA>'s face one-to-one and wardrobe: cream headscarf below the chin, terracotta knitted cardigan, plum-and-cream ikat dress. Ignore background.
<<<remote>>> defines <REMOTE>: grey voxel TV remote with one single round glowing green button. Exactly one remote.
<<<pixel room>>> defines the room's geometry and its state at the start: pixel furniture, pixel tea set on the table, window at camera-left, doorway at camera-right. Ignore any people and the cat.
<<<real room>>> defines how the room looks after the transformation, from Stage 3 on: real flowers and vines covering the walls and ceiling, real soft armchair and sofa, real porcelain tea set, the potted flower on the sill still pixel. Carry this geometry identically. Ignore any people.
<<<audio_1>>> is <GRANDMA>'s spoken line: she whispers exactly this recording in English, lips in sync, at the end of Stage 3. Use this voice only.

[Stages]
Stage 1 | Camera: tight detail, static. Her thumb presses the green button again, impatiently.
Stage 2 | Camera: medium shot, static. The green beam sweeps across the table, the armchair and the sofa; pixel cubes crumble and fall away, revealing a real white-and-blue porcelain tea set, a real soft upholstered armchair and sofa; steam bursts from the teapot spout.
Stage 3 | Camera: wide shot from the corner opposite the window, slow push-in. The room is overgrown with real flowers and living green vines, leaves glowing in the sunbeams. <GRANDMA> stands in the middle, closes her eyes, inhales deeply, a slow smile spreading, and whispers her line in wonder.

[Maintain consistency]
Only one person: <GRANDMA>. The cat is gone: no cat anywhere in the room or on the windowsill. The dresser, door, remote and the potted flower on the sill stay voxel pixel art. Every shot is a different size and angle from the one before it. Faces never morph. No slow motion, no on-screen text.

[Lighting]
Warm late-afternoon sun from the window at camera-left, filtered through leaves into dappled green-gold patches on her face and the room.

[Style]
Photoreal live action, 35mm spherical lens, real cinema camera, shallow focus, natural motion blur, fine film grain. Pixel objects are crisp flat-colored voxel cubes. No CGI look.

[Audio]
Dialogue comes only from the attached recording; generate no other voice. No music. <A click as she presses>. <A bright chime as the beam fires>. <Tinkling pixel cubes falling and a porcelain clink as the tea set turns real>. <A steam hiss>. <Rustling leaves and real birds in the wide shot>. <A deep inhale before she whispers>.

#### What kept it consistent

- "Exactly one" for every object: one remote, one flower, one cat. Without it, models love to duplicate things.
- Fixed blocking: grandma always on the window side, grandson always in the doorway. "They never cross the room, never touch, never swap sides."
- The rule in every prompt: "Pixel objects stay voxel pixel art, faces and skin stay photoreal." If you say it once, the model forgets it by the next clip.
- "Every shot is a different size and angle from the one before it" gives the edit rhythm without extra prompting.
- Sound in angle brackets: tinny music leaking from his pixel headphones, then cutting out when he pulls them down. Small sounds sell the world.


#### Tools

- Characters and props: Nano Banana 2.1, Nano Banana Pro
- Tested and dropped: Seedream 5.5, Kling Image 4.0 for stills, Magi 2 for video
- Video: HappyWan, HappyWan Prime
- Voices: Voices: Seed Audio 1.5, with the emotion written as a tag in each line ([sighs], [whispers, in awe])
- Edit: DaVinci Resolve

#### Watch the film: https://higgsfield.ai/@rozaliyaka/projects/@id__db316a13-4335-405e-aa99-176af60f1d41

<https://higgsfield.ai/@rozaliyaka/projects/@id__db316a13-4335-405e-aa99-176af60f1d41>



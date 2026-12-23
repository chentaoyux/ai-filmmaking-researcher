# Laptop struggling with Blender? How I planned shots with ChatGPT on my phone

https://higgsfield.ai/@jawidiqbalanwar/blogs/laptop-struggling-with-blender-how-i-planned-shots-with-chatgpt-on-my-phone

Have you ever had a really good idea for a cinematic shot, but your laptop had other plans?

Blender’s free, mate. The computer you need to run it comfortably? That’s another story.

I wanted to see how the camera and the characters would move together before I spent credits on AI video. Would the timing work? Would the physics make sense? Could I try it on a smaller laptop?

So I tried something a little different.

I used ChatGPT and Codex to build rough animations in C++, then used those clips as movement references in Happy Wan on Higgsfield.

And the funny thing? I was at work, directing most of these scenes through my phone. My PC made the rough clips. I’d watch them on my phone and talk through what needed fixing.

I’ll show you how I did it, what went wrong and how we fixed it. We even tried running the same animation in the cloud.

It all started with a dog who somehow knew a spaceship was coming.

In FETCH, Mina throws a yellow disc and her dog, Biscuit, takes off after it. Halfway through the chase, the disc clips a tiny spaceship.

On one of the early takes I kept saying, “More energy, mate. Go harder with the camera.” Then I watched it again. The camera’s flying all over the place and Biscuit’s standing there waiting for the ship to hit him.

Hang on. How does he know it’s coming?

Here’s the version we kept. Play C++ vs final first. The rough animation’s on the left and the finished shot’s on the right. Watch what Biscuit does when the disc drops.

FETCH · The chase and the smoke repair
C++ vs final
Before vs fixed
C++
Before
Fixed
0:00 / 0:00

Help me make FETCH. Write a small C++ program and FFmpeg commands for a silent 15-second motion guide at 24 fps, 21:9. Mina throws a yellow disc across a sunny park. Biscuit, a corgi in a red harness, tears after it as it curves round the trees. Only then does a tiny white saucer cross from Mina’s blind side. Around 8s the disc clips the orange-striped rear engine and drops. Biscuit plants his paws, changes direction and chases the smoking ship. Give me a matching 2D anime prompt for Happy Wan. No music.

Connect MCP
Copy prompt
Recreate in ChatGPT

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3AlZ6qYQ238KjLencHhEMfvvjBK/54947401-1d16-43ce-922a-efa626add5aa.mp4>)

<https://chatgpt.com/?q=%40Higgsfield%0A%0AHelp%20me%20make%20FETCH.%20Write%20a%20small%20C%2B%2B%20program%20and%20FFmpeg%20commands%20for%20a%20silent%2015-second%20motion%20guide%20at%2024%20fps%2C%2021%3A9.%20Mina%20throws%20a%20yellow%20disc%20across%20a%20sunny%20park.%20Biscuit%2C%20a%20corgi%20in%20a%20red%20harness%2C%20tears%20after%20it%20as%20it%20curves%20round%20the%20trees.%20Only%20then%20does%20a%20tiny%20white%20saucer%20cross%20from%20Mina%E2%80%99s%20blind%20side.%20Around%208s%20the%20disc%20clips%20the%20orange-striped%20rear%20engine%20and%20drops.%20Biscuit%20plants%20his%20paws%2C%20changes%20direction%20and%20chases%20the%20smoking%20ship.%20Give%20me%20a%20matching%202D%20anime%20prompt%20for%20Happy%20Wan.%20No%20music.>

He leaves it there. Mate, you had one job.

## How did 15 seconds feel faster than 11?

That little change of mind was the whole joke. In the first 11-second version, Mina barely lets go of the disc and the ship’s already there. It looked like she was aiming at the poor bloke.

I wanted the disc to travel a fair way, swing around the trees and hit a ship coming from an angle Mina couldn’t see. Biscuit’s flat out chasing the disc. Then it drops. The ship keeps going. Now he’s got a choice.

So after all that carry-on about making it faster, what did we do? We gave it another four seconds.

We cut it down to nine shots and let the throw play out. Funny enough, that’s when the chase started feeling quick.

Now try this. Open each tab below and pause at F 154, just over six seconds in. Where’s the pilot?

FETCH · Watch from 6 seconds
C++ guide
Happy Wan
0:00 / 0:00

Write a C++ motion guide for a silent 15-second park chase at 24 fps. Mina throws a yellow disc. Biscuit the corgi chases it around the trees. Stay wide as a tiny saucer crosses the park at frame 154. Cut to its startled pilot at 177. At 193 the disc clips the orange-striped rear engine and drops. Only then does Biscuit chase the saucer. Give me the source and FFmpeg export command.

Connect MCP
Copy prompt
Recreate in ChatGPT

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3AlZ6qYQ238KjLencHhEMfvvjBK/9a404c30-0015-49a4-b2c3-3a54f0ed7746.mp4>)

<https://chatgpt.com/?q=%40Higgsfield%0A%0AWrite%20a%20C%2B%2B%20motion%20guide%20for%20a%20silent%2015-second%20park%20chase%20at%2024%20fps.%20Mina%20throws%20a%20yellow%20disc.%20Biscuit%20the%20corgi%20chases%20it%20around%20the%20trees.%20Stay%20wide%20as%20a%20tiny%20saucer%20crosses%20the%20park%20at%20frame%20154.%20Cut%20to%20its%20startled%20pilot%20at%20177.%20At%20193%20the%20disc%20clips%20the%20orange-striped%20rear%20engine%20and%20drops.%20Only%20then%20does%20Biscuit%20chase%20the%20saucer.%20Give%20me%20the%20source%20and%20FFmpeg%20export%20command.>




In my guide you’re still looking across the park. Happy Wan’s already put you in the cockpit. My close-up comes at frame 177, nearly a second later. Both versions get to the hit around frame 193.

I can live with the camera cutting a second earlier. I can’t have the dog knowing the ending before we do.

## Hang on, what’s C++ got to do with animation?

I’d seen people use Blender and Three.js to plan a shot. What I wanted to know was, could I just tell ChatGPT, “Move the ship back a bit, mate,” and see the difference before I paid for another take?

<https://higgsfield.ai/@mat_consultinglab/blogs/higgsfield-ai-filmmaking-pipeline-the-masterclass-breakdown>

In Blender you can move the ship on screen and save the scene as a .blend file. Three.js lets you build that scene in a browser with JavaScript. Unreal Engine has a timeline called Sequencer for lining up the action and the camera.

C++ is a programming language. Codex wrote a little program called fetch.cpp that described where the ship, the disc and Biscuit should be. We compiled it, ran it and used FFmpeg to turn the frames into an MP4. That’s the file I gave Happy Wan.

## So was it actually quicker?

We gave Biscuit the day off and just flew the disc across the park. Same camera, same flight, 15 seconds at 24 fps. I wanted to see how long it took to save all 360 frames at 560 × 240.

Watch the yellow disc in the first three rows. The last column shows the total export time for the full 15-second clip. I’ve put the Unreal estimate underneath so you can see how it was worked out.

FETCH · The 15-second disc test
Full 15s timings
Disc only
0:00 / 0:00

Each row covers all 360 frames. Gold shows the time to render and save them. Green includes MP4 encoding. The purple row is an estimate for real-time capture in Unreal Engine.

Time a full 360-frame disc test at 560 × 240, 24 fps. Report render and save time, then total time including FFmpeg. Use the same H.264 settings. Label any estimates separately from measured runs.

Connect MCP
Copy prompt
Recreate in ChatGPT

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3AlZ6qYQ238KjLencHhEMfvvjBK/53dbd89f-5a50-4dbd-a315-9fef031325aa.mp4>)

<https://chatgpt.com/?q=%40Higgsfield%0A%0ATime%20a%20full%20360-frame%20disc%20test%20at%20560%20%C3%97%20240%2C%2024%20fps.%20Report%20render%20and%20save%20time%2C%20then%20total%20time%20including%20FFmpeg.%20Use%20the%20same%20H.264%20settings.%20Label%20any%20estimates%20separately%20from%20measured%20runs.>




I know what you’re thinking. “Hang on, mate. Did you time one second of that, or the whole thing?”

The whole 15 seconds. All 360 frames. We timed how long each tool took to draw and save the frames, then added the time FFmpeg took to turn them into a playable MP4.

C++ took 0.228 seconds to render and save, plus 0.269 to encode. That’s 0.497 seconds total once compiled. Compiling the code took another 1.61 seconds, so the first export came to about 2.11 seconds.

Three.js took 2.641 seconds to render and save, plus 0.265 to encode. That’s 2.906 seconds total. Drawing and collecting the frames took 0.83 seconds of that. Most of the wait was getting them out of the browser and onto disk.

Blender Workbench took 2.775 seconds to render and save, plus 0.265 to encode. That’s 3.040 seconds total.

Unreal Engine is an estimate. We didn’t run it here. If you capture in real time at 24 fps, recording the shot takes 15 seconds. Allow another 0.27 seconds for the same MP4 encode and you get about 15.27 seconds total. That tells you how long the recording would take. It doesn’t tell you how fast Unreal could render it offline.

<https://dev.epicgames.com/documentation/unreal-engine/movie-render-pipeline-in-unreal-engine>

For the three tests on my i9-13900H laptop, the scenes were already loaded. We ran each step three times and added the middle times. These numbers are for one simple, flat-colour shot.

Here’s what surprised me. All three MP4s came out at about 0.74 MB with the same H.264 settings. Only 454 bytes between the smallest and the biggest. I’d expect a similar size from Unreal if the frames and settings matched.

The editable files came to 54 KB for C++, 56 KB for Three.js and 166 KB for Blender. That’s the code and scene data, or the compressed Blender project. I left out the installed tools. The compiled C++ program added another 577 KB. The loose frames? About 145 MB each time.

Now put Biscuit, the ship and all that detail back in. My actual 1680 × 720 FETCH guide was 18.7 MB. Still 15 seconds. Still C++. What I liked was how quickly I could try another throw.

## Your turn. How low can you throw it?

Let’s leave Biscuit out of this one. I’ve put the yellow disc and the park in a little C++ example so you can try the same throw twice.

Download the C++ disc starter ZIP (22 KB)

<https://d2ol7oe51mr4n9.cloudfront.net/user_3AlZ6qYQ238KjLencHhEMfvvjBK/6f045975-588c-45af-b155-cd21c8f964a5.zip>

Attach the ZIP to a Codex chat on your computer or in a ready Codex Cloud environment. Copy the prompt below and paste it into the same chat. You won’t need any Higgsfield credits for this bit.

Open the attached ZIP in a fresh folder. Check the
source and run render.py with Python 3. Give me
both playable MP4s. Keep the camera, timing and
park identical. In the second take, let the disc
fly 50 pixels lower halfway through, with the same
start and finish. Check both clips are silent, 15
seconds at 24 fps. If a tool is missing, tell me
which one. No paid generation.

Pause both clips at 7.5 seconds. Look at the disc against the tree. Same camera, same timing. Only the height changes. Now try asking, “Halfway between those two, mate. Leave everything else alone.”

Running it yourself? Unzip the folder and run python3 render.py on macOS or Linux, or py -3 render.py on Windows. The README lists the tools you’ll need.

## So how was I doing this from work?

I talked to ChatGPT on my phone. Codex wrote the C++ and ran it on my PC. If you want to try it, start with one shot.

1. Get the PC ready. Open Codex on your computer and ask it to check for a C++ compiler and FFmpeg. Leave the computer awake and online. Open Remote in the ChatGPT app on your phone, follow the QR pairing steps if needed and pick your project.

2. Talk through the shot. I’d say something like, “Leave Mina’s throw alone, mate. Move the ship further back. Let the disc swing around the trees first.”

3. Make a rough video. Ask Codex to put the action and the camera in one C++ scene, run it and use FFmpeg to make a silent MP4. On a smaller laptop I’d try 560 × 240 at 24 fps first. The 15-second preview in the C++ tab of the first FETCH player is 4.1 MB.

4. Watch it on your phone. I got links to the clips. You can also ask Codex to save the MP4 in a synced folder you can open on your phone. Watch it once all the way through. Then go back to the bit that feels off.

5. Give Happy Wan the movement. Once the timing felt right, I used the larger 1680 × 720 version as my video reference in Higgsfield. I added separate pictures of the characters and the park. That’s where I spent the generation credits.

## What if the laptop can’t keep up?

While we were writing this, I thought, hang on. If I’m already watching everything on my phone, do I even need my PC running to make the preview?

For this test we went back to the full FETCH chase, dog and all. We asked Codex to zip up that C++ scene and a little Python script to run it. That was a separate 15 KB ZIP. No video in there.

I opened Codex Cloud on the web, chose Default environment, attached the ZIP and asked it to run the script and send back the MP4. Once you’ve got an environment set up on desktop or web, you can start a Cloud task from your phone too.

It took 11.2 seconds to render. I watched all 15 seconds on my phone. We only tested the rough preview in Cloud. The finished Happy Wan shot used the guide from my PC.

Look at the trees behind the disc. A little different, yeah? Now pause at frame 193. Same hit. Same frame. And guess what else made it across?

FETCH · My PC vs Codex Cloud
PC vs Cloud
Cloud only
0:00 / 0:00

PC on the left, Codex Cloud on the right. Watch the trees at three seconds and the hit at eight.

Give me one portable C++ program I can run on my PC and in Codex Cloud. Animate a yellow disc curving past trees, a corgi chasing it and a tiny saucer crossing from behind the trees. The disc must hit the rear engine at frame 193, then drop as the dog turns after the ship. Drive the motion from frame numbers and use a fixed random seed for the trees. Include build commands and an FFmpeg export for a silent 360-frame MP4 at 24 fps.

Connect MCP
Copy prompt
Recreate in ChatGPT

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3AlZ6qYQ238KjLencHhEMfvvjBK/4864c965-94e1-4196-ad1c-74a9a532ea64.mp4>)

<https://chatgpt.com/?q=%40Higgsfield%0A%0AGive%20me%20one%20portable%20C%2B%2B%20program%20I%20can%20run%20on%20my%20PC%20and%20in%20Codex%20Cloud.%20Animate%20a%20yellow%20disc%20curving%20past%20trees%2C%20a%20corgi%20chasing%20it%20and%20a%20tiny%20saucer%20crossing%20from%20behind%20the%20trees.%20The%20disc%20must%20hit%20the%20rear%20engine%20at%20frame%20193%2C%20then%20drop%20as%20the%20dog%20turns%20after%20the%20ship.%20Drive%20the%20motion%20from%20frame%20numbers%20and%20use%20a%20fixed%20random%20seed%20for%20the%20trees.%20Include%20build%20commands%20and%20an%20FFmpeg%20export%20for%20a%20silent%20360-frame%20MP4%20at%2024%20fps.>




## “Mate, the smoke’s moving.”

Yeah, so’s the ship. Pick one puff above Biscuit’s ears and follow it. It’s doing the whole trip with him.

I thought Happy Wan had done that. Then we opened the C++ file. Every puff had a different age, but none of them ever got any older. I’d taken a cloud for a drive.

We’d given Happy Wan a video reference with the same mistake in it. Have a look at frame 344 below. You’ll see it three times. On the second pass you can see the pond where the smoke used to be.

FETCH · Inside the 50-frame repair
How we fixed it
Side by side
0:00 / 0:00

Help me show the last 50 frames in three passes at half speed. Start with the original smoke, show the clean pond, then reveal the new trail. Pause each pass on frame 344.

Connect MCP
Copy prompt
Recreate in ChatGPT

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3AlZ6qYQ238KjLencHhEMfvvjBK/d6af865c-e9e6-443d-8823-99a85227b983.mp4>)

<https://chatgpt.com/?q=%40Higgsfield%0A%0AHelp%20me%20show%20the%20last%2050%20frames%20in%20three%20passes%20at%20half%20speed.%20Start%20with%20the%20original%20smoke%2C%20show%20the%20clean%20pond%2C%20then%20reveal%20the%20new%20trail.%20Pause%20each%20pass%20on%20frame%20344.>




I liked the way Biscuit changed his mind. Was I going to risk losing that for two seconds of smoke? No chance.

So we kept the shot. We masked out the old trail in the last 50 frames, lined up bits of grass, trees and pond from nearby frames, then traced around Biscuit’s ears so the new smoke could pass behind him.

The question was, where was the engine a second ago? That’s where the older puff belongs. The ship moves on. The puff rises, spreads and fades.

We did that on my PC with Python, OpenCV and FFmpeg. Zero extra generation credits. There’s a soft patch near the pond. I can live with that.

## Then I made the mistake of looking at the water

You know when you spot something and suddenly you’re seeing it everywhere? I went back to the speedboat. The hull’s in the air. What’s making fresh spray underneath it?

I could fix Biscuit’s smoke and keep the chase. Here, the boat itself was jumping around between shots. Fixing the spray wouldn’t help that.

So we rebuilt the C++ guide as one continuous shot. The boat turns, the hull leans a fraction later and the old wake spreads along the route it took.

I gave Happy Wan three Nano Banana 3 images. One for the orange boat, one for the harbour and one just for how the foam breaks around a buoy. That last one mattered.

The new 15-second take cost 30 credits at 21:9 and 720p. I left audio on for the engine, wind and water. I put “no background music” at the beginning and the end of the prompt.

Tap Before vs fixed to see the two runs. Then open Fixed and watch the gap under the hull at 12 seconds.

Under the Bridge · The landing
C++ vs final
Before vs fixed
C++
Before
Fixed
0:00 / 0:00

Write a silent 15-second C++ motion guide at 24 fps, 21:9. Chase an orange race boat from water level. Duck under a blue bridge at 3.2s, rise overhead at 6.55s as it carves an S between red and green buoys, then drop back to the same side at 9.17s. Clear a second bridge, launch off a swell around 11.56s and land at 12.4s. Cut fresh spray while airborne. Let the old wake spread. Give me the code, FFmpeg command and a matching photoreal Happy Wan prompt without music.

Connect MCP
Copy prompt
Recreate in ChatGPT

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3AlZ6qYQ238KjLencHhEMfvvjBK/613ec623-d049-4e66-9725-1fe31b39027d.mp4>)

<https://chatgpt.com/?q=%40Higgsfield%0A%0AWrite%20a%20silent%2015-second%20C%2B%2B%20motion%20guide%20at%2024%20fps%2C%2021%3A9.%20Chase%20an%20orange%20race%20boat%20from%20water%20level.%20Duck%20under%20a%20blue%20bridge%20at%203.2s%2C%20rise%20overhead%20at%206.55s%20as%20it%20carves%20an%20S%20between%20red%20and%20green%20buoys%2C%20then%20drop%20back%20to%20the%20same%20side%20at%209.17s.%20Clear%20a%20second%20bridge%2C%20launch%20off%20a%20swell%20around%2011.56s%20and%20land%20at%2012.4s.%20Cut%20fresh%20spray%20while%20airborne.%20Let%20the%20old%20wake%20spread.%20Give%20me%20the%20code%2C%20FFmpeg%20command%20and%20a%20matching%20photoreal%20Happy%20Wan%20prompt%20without%20music.>

There. At about 12.4 seconds you get that big slap of water. I’m happy with the landing. The foam still looks a bit too neat from above, around six to eight seconds.

## Would I rebuild the car chase as well?

Nah. Have a look at the teal car passing the red one. I could see the whole overtake. There was just one problem.

Mate, they look like they’re both on the way to pick up the kids.

We tried 1.5× and matched the sound. Fifteen seconds became ten. We kept the shot.

Tap Before vs fixed. When the right side freezes, keep watching the left. That’s how much time we took out.

Last Lane · The overtake
C++ vs final
Before vs fixed
Before
Fixed
0:00 / 0:00

Write a lightweight C++ motion guide for a 15-second car chase at 24 fps, 21:9. On a wet coastal bridge at dusk, a red coupe with gold wheels leads. Start low behind a teal car with black stripes. Track alongside as teal draws level at 3s. Cut overhead at 6.4s. Teal clears red before changing lanes. At 9.5s follow red’s rear wheel as it takes the lead back. By 12.5s look back from ahead of both cars. Use FFmpeg to export a silent MP4 and a 10-second cut at 1.5×. Give me the code and commands.

Connect MCP
Copy prompt
Recreate in ChatGPT

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3AlZ6qYQ238KjLencHhEMfvvjBK/e5e14a79-2d89-43a6-8aa1-faf253bb0005.mp4>)

<https://chatgpt.com/?q=%40Higgsfield%0A%0AWrite%20a%20lightweight%20C%2B%2B%20motion%20guide%20for%20a%2015-second%20car%20chase%20at%2024%20fps%2C%2021%3A9.%20On%20a%20wet%20coastal%20bridge%20at%20dusk%2C%20a%20red%20coupe%20with%20gold%20wheels%20leads.%20Start%20low%20behind%20a%20teal%20car%20with%20black%20stripes.%20Track%20alongside%20as%20teal%20draws%20level%20at%203s.%20Cut%20overhead%20at%206.4s.%20Teal%20clears%20red%20before%20changing%20lanes.%20At%209.5s%20follow%20red%E2%80%99s%20rear%20wheel%20as%20it%20takes%20the%20lead%20back.%20By%2012.5s%20look%20back%20from%20ahead%20of%20both%20cars.%20Use%20FFmpeg%20to%20export%20a%20silent%20MP4%20and%20a%2010-second%20cut%20at%201.5%C3%97.%20Give%20me%20the%20code%20and%20commands.>

## How many cockpits does one jet need?

I sped the cars up. The jets? I had to go down to quarter speed to work out what was bothering me.

At 7.2 seconds the white jet’s got a cockpit on both sides. We patched that bit. Great. Now the stripes change halfway through the roll.

So we tracked the canyon, filled in the rock and river behind the old plane and used one 3D jet for all 115 frames of the overhead shot. The surface looks a little smoother. This time, when the jet rolls over, you see the belly.

Tap Before vs fixed and follow the canopy. Then put the sound on for Fixed. Getting that roar right was a whole other story.

Needle Rock · The white jet
C++ vs final
Before vs fixed
Before
Fixed
0:00 / 0:00

Write a lightweight C++ motion guide for a 15-second canyon chase at 24 fps, 21:9. Follow a white jet with orange wing bands leading a navy jet with cyan stripes over a river through a sandstone arch. Go overhead. White climbs and rolls in one direction while navy cuts inside and passes safely below around 8s. Navy reaches the second arch first and pulls up. Give me the source, a silent FFmpeg export command and a photoreal Happy Wan prompt with jet roar and no music.

Connect MCP
Copy prompt
Recreate in ChatGPT

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3AlZ6qYQ238KjLencHhEMfvvjBK/3064d47d-6765-4851-82c4-4ef538276e09.mp4>)

<https://chatgpt.com/?q=%40Higgsfield%0A%0AWrite%20a%20lightweight%20C%2B%2B%20motion%20guide%20for%20a%2015-second%20canyon%20chase%20at%2024%20fps%2C%2021%3A9.%20Follow%20a%20white%20jet%20with%20orange%20wing%20bands%20leading%20a%20navy%20jet%20with%20cyan%20stripes%20over%20a%20river%20through%20a%20sandstone%20arch.%20Go%20overhead.%20White%20climbs%20and%20rolls%20in%20one%20direction%20while%20navy%20cuts%20inside%20and%20passes%20safely%20below%20around%208s.%20Navy%20reaches%20the%20second%20arch%20first%20and%20pulls%20up.%20Give%20me%20the%20source%2C%20a%20silent%20FFmpeg%20export%20command%20and%20a%20photoreal%20Happy%20Wan%20prompt%20with%20jet%20roar%20and%20no%20music.>

I wanted that F-16 roar. The first time I played it back on my phone, all I could hear was a waterfall.

I kept asking for more intensity. You know what I got?

A louder waterfall.

We ended up making four 30-second effects in ElevenLabs for a 15-second chase. Why so long? I wanted room to pick the exact bit where the roar lined up with the flyby. We kept one turbine sound running under the cuts.

## So, was it worth it?

Honestly, mate, I’m still learning. Some of these shots took more attempts than I’d like to admit. Some we fixed without spending another credit. Some we had to start all over again.

But what surprised me most was how much I could do while I was away from my computer.

I was at work, talking to ChatGPT through my phone, watching the clips come back and directing everything from there. Then we tried running the animation in the cloud as well.

Imagine what you could do with a little more time and patience.

If you’re sitting there thinking you need a better laptop, a bigger budget or years of experience before you can start making something cinematic, give this a go first.

Start with one shot. One character. One simple movement.

See where it takes you.

And if you get stuck, share it here. I’d love to see what you come up with. Maybe we can figure it out together.

Just make sure your dog doesn’t know the spaceship is coming.
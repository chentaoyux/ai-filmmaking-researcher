# How I built a playable online MMO with 49 billion AI tokens

https://higgsfield.ai/@stefan_3d_ai/blogs/how-i-built-a-playable-online-mmo-with-49-billion-ai-tokens

This is World of Oldcraft: The Broken Sky, an online MMO you can download and play.

You start in a farming village, ride up to a city on a plateau and jump off the edge with a glider. There are 37 quests and a secret demon, and it runs on a real server, so other people can be in there with you.

It's an Unreal Engine 5.9 project, and AI agents did nearly all the work inside it. They went through about 49.5 billion tokens, which is over $21,000 at API prices.

The heroes, their armour, the icons, the painted loading screens and the logo all started as images on Higgsfield. We made more than 600 of them there. This is the story of how the game got from its first version to the one you can play now, one fix at a time.

<https://higgsfield.ai/>

0:00 / 0:00

The current build, filmed in the game.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/aee67e1d-8972-4bb2-ba49-f3738126436e.mp4>)

- Play the game · itch.io, Windows
- Build, report and wiki · Patreon
- The Unreal project · GitHub
- The video · YouTube

<https://witnesstodark.itch.io/the-broken-sky>

<https://www.patreon.com/Stefan3DAI/posts/world-of-broken-178420416?utm_medium=clipboard_copy&utm_source=copyLink&utm_campaign=postshare_creator&utm_content=join_link>

<https://github.com/witnesstodark/broken-sky>

<https://youtu.be/q_KPwp2OXBM>

## Version one: I let Claude work alone

In November I wanted to find out how far Claude Fable 5.2 could get without me. I wrote a brief, gave it a cloud PC and a target of 10 billion tokens, and mostly stayed out of the way. Opus 5.5 worked alongside it.

A big part of the brief was pictures. Before there was any code, I generated the view I wanted to stand in front of, with a white city above the waterfalls. The agents built towards that picture.

Left: the key art from the brief. Right: the first playable build, about a billion tokens in.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2Fd640a73e-64fb-4271-8b4b-2fecd1a4778e.jpg&w=1280&q=85>)

After eight days it stopped at 12.66 billion tokens, about $6,528. It had five races, 16 quests and six mounts, and you could fly down from the city. It also had fields with almost nothing in them, shade so dark that you lost your own character, and armour that was fused to the body.

Version one, at 12.66 billion tokens.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/d59873aa-7433-42e8-9036-5b2733449772.mp4>)

I published the video anyway, and this became the top comment:

<https://youtu.be/19bPFaUszM0>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F716d61ae-a421-4aa9-a735-3c5e649eaeb8.png&w=1280&q=85>)

So I kept going.

## Version two: one thing at a time

This time I joined in, together with a friend from my team. We played every build and picked the thing that bothered us most. The agents worked on it until it looked right, and then we took the next one.

That went on for a bit more than two weeks. All the clips below flip between the two versions, on the same route and with the same camera.

12.6 billion tokens, then 49.5 billion.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/d2aca069-7d84-48f6-bba6-df7fefbb4d25.mp4>)

### Light

Version one had pale sun and almost black shade, so in the city's gate court you could lose sight of your own hero. We went through the zone place by place and opened up the shadows. The inn glows at dusk now, and you can finally see the smith's face.

The gate court, the inn, the forge and the city gate.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/9d4650a3-5966-4dd1-9175-699d78918b96.mp4>)

### The road and the woods

The main road was a wide yellow strip across an empty plain. It got wheel ruts, long grass along its edges and woods on both sides. The whole zone had 8,339 trees before, and now it has 26,074.

The Riftway.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/3051b8b5-7b29-49a0-9a1a-bc6553f2505e.mp4>)

### The river and the rift

The water was flat and grey, and the banks looked unfinished. Now there are reeds and lilies in it and a path of bare earth along the edge. The rift got a rope bridge, because there's a new hamlet on the far side.

The Crownwater, then the Rope Bridge.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/1651c81c-247d-4b1a-9d96-2247baa12a8e.mp4>)

### Three new hamlets

These places were empty meadows. Hewnwood, Fleecefold and Sheafton have their own houses, people and quests, which took the game from 16 quests to 37.

Three meadows that became hamlets, and the ride into Hewnwood.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/d7068f07-161f-4526-a26b-90616141cf9a.mp4>)

### Heroes and armour

In version one every hero was a single mesh with the clothes baked in. We drew all the bodies again on Higgsfield and added a sixth race, the War Pigs. The first round was 240 images in Nano Banana Pro. Then we tried the same sheets in Seedream 5.5, kept that version and made another 190.

Six races, drawn as body sheets in Seedream 5.5.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F0aec27e6-e165-49e4-aab4-996b86126d4c.jpg&w=1280&q=85>)

Armour got its own sheets. The ones we kept went to Tripo for the 3D model, then through Blender into Unreal. A person still does a lot at this step, because 12 different bodies have to wear every set without anything poking through.

Armour sheets. Sixteen full sets are in the game.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F9f1f0a3c-2d9c-489e-9f22-fe39204456ea.jpg&w=1280&q=85>)

Every piece you put on now shows up on your hero.

The old Knight, the new one, and the same armour on an elf, an orc and a War Pig.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/9e92f445-3bed-4850-94bf-138b839293a0.mp4>)

### Loading screens

This is my favourite part. Every loading screen is a real place in the game. We took a screenshot, and Seedream 5.0 Pro painted over it, kept the camera exactly where it was and let the edges fade into pencil.

Game screenshots turning into loading screens.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/31757673-b5a4-4db6-9ba6-178e4fe05b72.mp4>)

### Faces, icons and menus

The round portraits next to the health bar began as renders of the heroes' heads, and Nano Banana 3 painted over them. The icons came from GPT Image 2.6 in sheets of 16, so a whole sheet shares one style.

Renders from the game on top, paintings below.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2Fe04859b8-61da-4923-8aea-890ef14abdd5.jpg&w=1280&q=85>)

Half of one icon sheet. A single generation makes all 16.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F628d3db9-1a2d-44d6-8a6c-c151f7270cb8.jpg&w=1280&q=85>)

The title screen, the New Hero page and the map.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/19bdc853-8b76-4cc5-97dc-2d5f1e110da2.mp4>)

### Fights

A special attack used to look like any other swing. Now you can tell them apart by the light they leave behind.

Three skills before and after, then a party of four against the Cragback.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/5c8af831-718f-422c-8283-f8f36447b945.mp4>)

The demon got eight notes in one go. His ring of fire started before his foot touched the ground. His sword kept shaking after he had dropped it. He also hit far too hard, so we cut his strength and his health in half.

The demon after those notes. If you want to see him properly, go and find him.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KvCvjVCmKVok8u7Nk1jREeH9Nv/b429b931-32b3-4e41-8329-5694f196f4e3.mp4>)

### Going online

This was the biggest job. Version one was built as a single-player game, so fights, loot, quests and parties all had to move to a server. It took almost 6 billion tokens, more than any other part.

## Which tool did what

- Higgsfield for the 2D art. Seedream 5.5 drew the races and the armour, Seedream 5.0 Pro painted the loading screens, GPT Image 2.6 made the icons. Nano Banana 3 did the portraits and added detail to 37 armour textures.
- Tripo turned the sheets into 3D models, and Blender is where we fitted and rigged them.
- Claude Fable 5.2 and Opus 5.5 wrote the code, built the level and ran the tests in Unreal.
- GPT-6.2 Astra looked at the pictures and the code before anything went in. It did that 659 times in two weeks. For the final polish we brought in GPT-6.3 Astra, with 12 agents at once.
- One cloud PC with an NVIDIA L4 ran all of it around the clock.

By 13 December the agents had put in 926 hours and finished 126 tasks.

## What it cost

The dollars are what the same tokens would cost at API list prices. I ran all of this on Claude and ChatGPT subscriptions, so my own bill was lower.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F1efe420b-f183-4da4-a86e-e83d46414a99.png&w=1280&q=85>)

### Where version two's tokens went

Moving the game to a server was the most expensive part. Light and land came second, and the heroes third.

Billions of tokens, and the same tokens at API list prices.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KvCvjVCmKVok8u7Nk1jREeH9Nv%2F98a91308-4670-4eb8-9d22-5ff84cdc1e08.png&w=1280&q=85>)

### The art on Higgsfield

The concept art, the portraits and the painted screens of version two took 577 generations. That came to 1,592 credits, or about $78, less than half a percent of the whole budget.

Model

	

Used for

	

Images

	

Credits




Nano Banana Pro

	

Race and armour sheets, the War Pigs

	

240

	

952




Seedream 5.5

	

Race and mount concepts

	

190

	

475




Nano Banana 3

	

Armour textures, shields, painted portraits

	

103

	

73.5




Seedream 5.0 Pro

	

Title and loading screens, New Hero backdrops

	

24

	

56.25




GPT Image 2.6

	

Logo and item icons

	

20

	

35.5




Total

	




	

577

	

1,592.25

Tripo turned those sheets into 12 hero bodies, 16 armour sets, 56 weapons, 10 cloaks and 9 shields. The cloud PC cost about $750 for version two.

## Where it still falls short

It's one zone and it ends at level 10. Most of the people you meet on the road are simulated players that run on ordinary game code. The online server is an early test, so something will break, and I'd like to hear about it when it does.

## Play it, take it apart, build on it

Play · The game on itch.io

Build 3.14 for Windows. Make an account and join the others online, or play alone on your PC. 

Play on itch.io →

<https://witnesstodark.itch.io/the-broken-sky>

Look inside · Everything else on Patreon

The full report with every before and after, the game wiki, and a build with the admin panel, where you can jump to any place, change the time of day and try every weapon. 

Get the files →

<https://www.patreon.com/Stefan3DAI>

Join in · The project on GitHub

The whole Unreal project, with the same instruction files our agents read. Pick something, point your own agent at it and send me a pull request. I'd love to build this together. 

Open the project →

<https://github.com/witnesstodark/broken-sky>

And if you want to try this way of working on your own game, start with a loading screen. Take a screenshot and have it painted over. It's a single generation, and you'll see straight away whether it suits your project.

TRY THIS WAY OF WORKING ON YOUR OWN GAME.
Try it on Higgsfield

<https://higgsfield.ai/>
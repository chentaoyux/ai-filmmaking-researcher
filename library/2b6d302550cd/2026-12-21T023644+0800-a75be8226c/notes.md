# How to build an animated agency website with Claude and Higgsfield

[在线原文](https://higgsfield.ai/@kyleslyf/blogs/how-to-build-an-animated-agency-website-with-claude-and-higgsfield) · [归档正文](article.md) · [结构化数据](cases.json)

以下时间轴、动作和运镜来自提示词。标签由关键词辅助提取，未做逐帧鉴定。参数来自 Recreate 链接，未提供的参考图或种子均为未知。

[采集核对记录、展示版本与正文候选](check.md)

中文研读待补充。

## 01 · Checkpoint 1: the first design from one brief

[提示词](prompts/01.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

The first request covers the size, the grid, the hero idea and the order of the sections. Video is left for later on purpose.

Request to Claude:

## 02 · Checkpoint 1: the first design from one brief

[提示词](prompts/02.txt) · nano_banana_3 · 16:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 2k

The first request covers the size, the grid, the hero idea and the order of the sections. Video is left for later on purpose.

Request to Claude:

Nano Banana 3 prompt, hero image (16:9, 2K):

## 03 · Checkpoint 1: the first design from one brief

[提示词](prompts/03.txt) · nano_banana_3 · 21:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 2k

The first request covers the size, the grid, the hero idea and the order of the sections. Video is left for later on purpose.

Request to Claude:

Nano Banana 3 prompt, hero image (16:9, 2K):

Nano Banana 3 prompt, rooftops for the footer parallax (21:9, 2K):

## 04 · Checkpoint 2: design the mascot first / The shortcut: one prompt to the finished design

[提示词](prompts/04.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I got from this first MANI to the final page by hand, one change at a time. Once it was done, I wrote everything I'd learned into a single prompt. Attach the MANI image above, and Claude builds the whole page around him.

One prompt for Claude:

## 05 · Checkpoint 2: design the mascot first / How I got there, step by step

[提示词](prompts/05.txt) · nano_banana_3 · 4:5 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 2k

By this point six scene images had been made with characters I then dropped. The next request put a stop to that. I attached a reference image for the shape and the fur.

Request to Claude:

It should look a little closer to this, and the robot isn't right either. Let's nail the characters before we do all the shots.

Nano Banana 3 prompt (4:5, 2K):

## 06 · Checkpoint 2: design the mascot first / The idea that fixed the story

[提示词](prompts/06.txt) · nano_banana_3 · 16:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 2k

The shape was right. The villain wasn't, even after three more robot options, so I dropped the fight.

Request to Claude:

What about if it's our mascot adding billboards across the town, and not a fight?

Now the hero shows what the agency does. The city is beige and dull, and MANI covers it in loud posters.

Nano Banana 3 prompt (16:9, 2K, with both MANI renders as references):

## 07 · Checkpoint 2: design the mascot first / Making him real

[提示词](prompts/07.txt) · nano_banana_3 · 4:5 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 2k

Request to Claude:

It's the right idea. Our mascot needs to be more furry though, less cartoony and more realistic. And remove the orange tuft.

Nano Banana 3 prompt (4:5, 2K, with the previous MANI as a reference):

## 08 · Checkpoint 3: a hero that reads like a poster

[提示词](prompts/08.txt) · nano_banana_3 · 16:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 2k

With MANI locked, the hero scene still had a street, a crowd and dozens of billboards in it. It needed one clear thing to look at.

Request to Claude:

We need to dial in our first hero image. It needs to be simplified, more focused, as if it's a poster design. It should look eye-catching in a YouTube thumbnail, have character, and read very easily.

Nano Banana 3 prompt (16:9, 2K, with two MANI references):

## 09 · Checkpoint 3: a hero that reads like a poster / Lighting him so he pops

[提示词](prompts/09.txt) · nano_banana_3 · 16:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 2k

The centred composition worked, but MANI was too dark against the night sky.

Request to Claude:

I'd like to try a few versions just like this, but with brighter lighting that really makes our mascot pop.

The first relight prompts asked for "the exact same composition" with new light, and some came back almost unchanged. The next round said the lighting must be "DRAMATICALLY different" and "at least two stops brighter", and the change was finally visible. I picked one image for its spotlights and another for its bright fur, and asked for a mix.

Request to Claude:

A mix of 1 and 2, with the spotlights but a brighter mascot.

Nano Banana 3 prompt (16:9, 2K, with both lighting tests and MANI as references):

## 10 · Checkpoint 3: a hero that reads like a poster / Small edits, one at a time

[提示词](prompts/10.txt) · nano_banana_3 · 16:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 2k

For the fixes, the prompt lists everything that must stay the same and then names the changes.

Request to Claude:

We need to fix one of the brush heads, as only one is showing right now and he's holding two. Can we also try a variation where the billboard in the back is purple?

Nano Banana 3 prompt (edit of the previous image):

## 11 · Checkpoint 4: the rest of the page / Example client work

[提示词](prompts/11.txt) · nano_banana_3 · 3:4 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 1k

The agency needed a portfolio, so Claude invented the clients: VOLTA running shoes, BRUTE energy drinks, HALCYON coffee and NOVA/TV. These are small cards, so 1K was enough.

Request to Claude:

Where we have these cards, can we have them be example client work? Some graphic brand design things, billboard images, lifestyle images, etc.

Nano Banana 3 prompt, billboard (3:4, 1K):

## 12 · Checkpoint 4: the rest of the page / Example client work

[提示词](prompts/12.txt) · nano_banana_3 · 3:4 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 1k

The agency needed a portfolio, so Claude invented the clients: VOLTA running shoes, BRUTE energy drinks, HALCYON coffee and NOVA/TV. These are small cards, so 1K was enough.

Request to Claude:

Where we have these cards, can we have them be example client work? Some graphic brand design things, billboard images, lifestyle images, etc.

Nano Banana 3 prompt, billboard (3:4, 1K):

Nano Banana 3 prompt, packaging (3:4, 1K):

## 13 · Checkpoint 4: the rest of the page / Three street scenes

[提示词](prompts/13.txt) · nano_banana_3 · 16:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 2k

The services section has three tabs, and each one gets its own full-screen scene. These stills matter twice, because they become the first frames of the videos later.

Request to Claude:

One per card. They need to feel like real life in a way.

Nano Banana 3 prompt, taxi (16:9, 2K, with the final hero as a reference):

## 14 · Checkpoint 4: the rest of the page / Three street scenes

[提示词](prompts/14.txt) · nano_banana_3 · 16:9 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 2k

The services section has three tabs, and each one gets its own full-screen scene. These stills matter twice, because they become the first frames of the videos later.

Request to Claude:

One per card. They need to feel like real life in a way.

Nano Banana 3 prompt, taxi (16:9, 2K, with the final hero as a reference):

The last line leaves room for the text that sits over the image.

The subway and taxi scenes

The third scene, on a scissor lift, came back in daylight and stood out against the dark page. An edit moved it to night and kept the composition.

Nano Banana 3 prompt (edit of the daytime image):

## 15 · Checkpoint 5: from design to a working site

[提示词](prompts/15.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

The build starts with a short request. Claude takes the approved design and the original images and writes plain HTML, CSS and JavaScript, with no framework.

Request to Claude:

## 16 · Checkpoint 6: the looping hero

[提示词](prompts/16.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

Only now, with the hero approved and running in the browser, does video come in.

Request to Claude:

## 17 · Checkpoint 6: the looping hero

[提示词](prompts/17.txt) · happy_wan · 16:9 · 链接时长 8 秒 · 页面 无时长标注 · 分辨率 1080p

Only now, with the hero approved and running in the browser, does video come in.

Request to Claude:

Claude flattened the hero's layers into one image and used it as both the start frame and the end frame. That tells Happy Wan to finish where it began.

Happy Wan prompt (8 seconds, 1080p, 16:9, no audio, same start and end image):

提示词共 4 个时间段，止于 8 秒。

- **0–1.5s**　　calm idle. Gentle breathing, fur sways softly, eyes glance left then right

- **1.5–3.5s**　　he bends his knees and does one happy hop straight up in place, brooms stay on his shoulders, then lands back on exactly the same spot with a soft squash and a bounce of fur

- **3.5–6.5s**　　calm idle again, he looks around curiously, head turns slightly to his left, then slightly to his right, one happy blink

- **6.5–8s**　　he settles back into the exact starting pose, facing the camera with the same grin.

## 18 · Checkpoint 7: three street clips with sound

[提示词](prompts/18.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

The three scenes from checkpoint 4 become the start frames. These don't loop, so the camera and the crowd are free to move.

Request to Claude:

## 19 · Checkpoint 7: three street clips with sound

[提示词](prompts/19.txt) · happy_wan · 16:9 · 链接时长 10 秒 · 页面 无时长标注 · 分辨率 1080p

The three scenes from checkpoint 4 become the start frames. These don't loop, so the camera and the crowd are free to move.

Request to Claude:

Each prompt follows the same order: one line for the scene, the camera move, the action second by second, how people behave, then the audio.

Happy Wan prompt, scissor lift (10 seconds, 1080p, with audio):

提示词共 3 个时间段，止于 10 秒。

- **0–3s**　　the monster sweeps the brush up and down with big energetic strokes, fur bouncing, wet paste glistening and dripping down the poster. Traffic and a city bus roll through the intersection behind, a cyclist pedals past, headlights streak across the wet road

- **3–6s**　　pedestrians crossing the street slow down, look up and point. A couple stops and laughs, one pulls out a phone to film

- **6–10s**　　the monster slaps the final corner flat, spins round on the lift and gives a big proud wave to the crowd below with a huge grin. People wave back, laughing and cheering.

## 20 · Checkpoint 7: three street clips with sound

[提示词](prompts/20.txt) · happy_wan · 16:9 · 链接时长 10 秒 · 页面 无时长标注 · 分辨率 1080p

The three scenes from checkpoint 4 become the start frames. These don't loop, so the camera and the crowd are free to move.

Request to Claude:

Each prompt follows the same order: one line for the scene, the camera move, the action second by second, how people behave, then the audio.

Happy Wan prompt, scissor lift (10 seconds, 1080p, with audio):

Happy Wan prompt, taxi (10 seconds, 1080p, with audio):

提示词共 3 个时间段，止于 10 秒。

- **0–3s**　　the monster waves his big furry hand at the crowd, bounces on the taxi roof and swings the brush like a conductor. Phones are held high, screens glowing

- **3–6s**　　the monster stands up on the taxi roof and does a goofy happy dance. People in the crowd laugh out loud, a woman in a hood throws her head back laughing, a young man grins and points, friends nudge each other

- **6–10s**　　the monster strikes a big pose with the brush raised high and the crowd cheers, someone whistles, a guy high-fives his friend. Headlights and street lights glow, traffic moves behind.

## 21 · Checkpoint 7: three street clips with sound / The take that went wrong

[提示词](prompts/21.txt) · happy_wan · 16:9 · 链接时长 10 秒 · 页面 无时长标注 · 分辨率 1080p

The first subway prompt had this in its last few seconds:

6-10s: a subway train rushes into the station behind the crowd, wind blowing coats and the monster's fur.

The start frame has a tiled wall behind MANI, so there was nowhere for a train to arrive. Happy Wan dissolved the wall, and the poster with it, into a train.

Request to Claude:

The subway one shouldn't have the wall disappearing.

The second prompt says the wall is solid, removes the train, and keeps all the action on the platform.

Happy Wan prompt, subway take 2 (10 seconds, 1080p, with audio):

提示词共 3 个时间段，止于 10 秒。

- **0–3s**　　the monster scrubs the brush across the poster with big wild strokes, smoothing the last peeling corner flat, fur shaking, wet paste dripping down the panel. A man in headphones holding a coffee walks by, does a double take and breaks into a big grin

- **3–6s**　　on the left the crowd of commuters films on their phones. A small kid in a beanie jumps up and down pointing and laughing, a woman covers her mouth laughing, two friends nudge each other

- **6–10s**　　the monster steps back from the finished poster, turns to the crowd, throws his arms up and does a little happy dance with the brush. The crowd bursts into laughter and applause, people walking past slow down and smile.

## 22 · Checkpoint 8: make it light and put it online

[提示词](prompts/22.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

Request to Claude:
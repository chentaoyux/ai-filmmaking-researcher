# I Made a 46-Second Anime Where the World Shifts From Green to Gold to Red, With Kling 4.5 Preview

https://higgsfield.ai/@okihiro/blogs/i-made-a-46-second-anime-where-the-world-shifts-from-green-to-gold-to-red-with-kling-4-5-preview

Contains advertising. Last checked: December 20, 2026. Features, pricing and availability may change.

I made a 46-second anime short, "Green Yellow Red", for the Higgsfield Runtime Sakuga hackathon. It uses Kling 4.5 Preview with one start image: a settings sheet with the characters and three backgrounds. The prompt is one long connected sentence (about 1,500 characters in Japanese) plus English lyrics that are meant to sync with the video.

This article records what went wrong while I made it. Each result comes from one or two generations, so please read them as observations, not rules.

## Key points

- The hardest part was getting an AI to write the prompt. I tried many ways with Claude, and in the end the prompt I wrote myself gave the better video.
- The first 0.4 seconds of the output showed the settings sheet. Cutting it left the video under the 45-second minimum, so I added a traffic-light opening.
- A Japanese line, "Okaeri", came out as "Okaneri". I switched the line to English ("Welcome home").
- In the first generation, the left and right positions of the two characters were reversed from what I had planned.
- I removed a distance ("several kilometers") from the prompt because I judged it too far apart.

## The finished video

A green-eyed girl fights her best friend, who has been cursed into a girl of black flame. During the fight the space shifts from a green wilderness to a golden wheat field to a magma world. In the end the friend returns to her true red form, and the girl says "Welcome home."

The hackathon's required color is yellow. I used the golden wheat field and a yellow traffic light in the opening.

Green Yellow Red
Green Yellow Red

A green-eyed girl fights a girl of black flame, who is her best friend in a cursed form. While they fight, the space itself shifts from a green wilderness to a golden wheat field to a magma world. In the end the friend returns to her true red form, and the girl says: Welcome home.

Made with Kling 4.5 Preview from one composited settings sheet (the characters and the three backgrounds) as the start image. The English rock song and the voices are generated with the video. Edit: the settings sheet

Explore project
O
Created by
okihiro

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3CpHRHwB32sL4FWCYgoDAyzJUHY%2F620721b0-53e4-46bf-ae27-c6aef175a805.png&w=1920&q=85>)

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3CpHRHwB32sL4FWCYgoDAyzJUHY%2F35e12ae3-c1ca-49ba-8aec-7aa9877c8470.webp&w=64&q=85>)

<https://higgsfield.ai/@okihiro/projects/@id__00ded3fc-cd71-4822-8d40-c64ee4377798?from=%2F%40okihiro%2Fblogs%2Fi-made-a-46-second-anime-where-the-world-shifts-from-green-to-gold-to-red-with-kling-4-5-preview>

<https://higgsfield.ai/@okihiro/projects/@id__00ded3fc-cd71-4822-8d40-c64ee4377798?from=%2F%40okihiro%2Fblogs%2Fi-made-a-46-second-anime-where-the-world-shifts-from-green-to-gold-to-red-with-kling-4-5-preview>

<https://higgsfield.ai/@okihiro>




Video on YouTube: https://youtu.be/EOWR-HCzitQ

<https://youtu.be/EOWR-HCzitQ>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3CpHRHwB32sL4FWCYgoDAyzJUHY%2Fb90d8852-bba8-4e2b-80f4-68be896499f6.jpg&w=1280&q=85>)




## How I built it

- Start image: Kling 4.5 Preview takes only a start image, so I put everything on one settings sheet. Top row: the main girl, the cursed form (yellow eyes) and the true form of the friend. Bottom row: the green wilderness, the golden wheat field and the magma world. I generated the three backgrounds in Higgsfield.
- Prompt: one long connected sentence, with scenes in the order they happen. The space shifts are written at the point where the scene changes: from the green wilderness to the golden wheat field, then to the magma world.
- Lyrics: English lyrics with section tags (hard rock, shouted female vocals), placed after the sentence, with a final line saying that the song plays in the video and the lyrics sync to the picture.

## What went wrong

The AI could not write the prompt for me. I spent a lot of time trying to have Claude write the video prompt, and in the end the prompt I wrote myself gave the better result. If you do not know exactly what you need to convey, the order gets scrambled and the timeline jumps, which produces strange motion. In my head I now have this almost completely worked out. After I wrote the prompt myself, a few regenerations (two or three, maybe five) gave a good video.

So at this point, handing it fully to AI is very hard. Even when I kept showing examples, the AI did not write a perfect prompt, and I cannot yet see why. I am still researching it. My guess is a habit or a limit of how the AI works: it tends not to write irregular things, and it seems to keep picking the "correct" option. That does not work when it has to build a flow of motion over time. It does not write things like which side something comes from, and that makes me very frustrated.

The same happened with blog articles. Because the AI works by picking options one after another, the text came out in a way that is typical of AI. That habit has improved a lot recently, and blog writing is mostly fine now. Even so, it still makes mistakes in word choice: it picks words that a human would not choose. That may also be called irregular. In video prompts, the same habit produces choices that are simply wrong. Teaching the AI to avoid this is very difficult.

The settings sheet showed up at the start. About 0.4 seconds at the start of the output showed my start image, in both generations. Cutting it left about 44.5 seconds, around 0.5 seconds short of the 45-second minimum.

I filled the gap with a traffic-light opening. I generated a separate clip of about 2 seconds: a traffic light turns yellow, red, then green, with whispered "Ready", "Set", "Go". With it, the video is 46.1 seconds.

"Okaeri" became "Okaneri". I do not know why. I changed the spoken lines to English: "Welcome home" and the shout of the friend's name.

The left and right were reversed. In the first generation the green-eyed girl stood on the right and the black-flame girl on the left. I had planned the opposite.

A distance was too much. One version of the prompt said "several kilometers". I judged it too far apart, so I took every distance out.

## What I learned

- For video prompts, at this point it is better to write the prompt yourself. Order and timeline break when the writer does not know what must be conveyed.
- If the start image is a settings sheet, the output may show it for a moment. If you are close to a minimum length, add the time you will cut before you generate.
- English lines came out closer to what I wrote than Japanese. This is one example: "Okaeri".
- Writing left and right in the prompt does not guarantee them.

## What I still do not know

- Why the settings sheet appears, and how to write the prompt so it does not.
- Why left and right were reversed.
- Whether the same prompt gives the same result again.

## FAQ

Did you use reference images? No. Kling 4.5 Preview used only the start image. I composited the settings sheet myself.

Is the song a separate file? No. I wrote the lyrics in the prompt and generated them together with the video.

Is the traffic light part of the same generation? No. It is a separate clip of about 2 seconds, added before the main video in the edit.

## Links

- Video: https://youtu.be/EOWR-HCzitQ
- Higgsfield: https://higgsfield.ai?fpr=hyzaru

<https://youtu.be/EOWR-HCzitQ>

<https://higgsfield.ai/?fpr=hyzaru>

I will keep refining how I make sakuga-style anime. If you want to follow along, follow me on Higgsfield.

Try Higgsfield (ad)

<https://higgsfield.ai/?fpr=hyzaru>
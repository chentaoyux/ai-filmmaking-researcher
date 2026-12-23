# Kling 4.5 manga fight: my workflow and prompts

[在线原文](https://higgsfield.ai/@kentdhani/blogs/kling-4-5-manga-fight-my-workflow-and-prompts) · [归档正文](article.md) · [结构化数据](cases.json)

以下时间轴、动作和运镜来自提示词。标签由关键词辅助提取，未做逐帧鉴定。参数来自 Recreate 链接，未提供的参考图或种子均为未知。

[采集核对记录、展示版本与正文候选](check.md)

中文研读待补充。

## 01 · 4. Draft first, then 1080p / Step 2. Or make your start frame on Higgsfield

[提示词](prompts/01.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3GK0MOJ0kGj4Sncd7p3TdnvKo2O%2F7890d7ed-70c4-44de-b72f-5fc415173bee.jpg&w=1280&q=85>)

No Claude? Do it by hand. Kling 4.5 starts on the exact picture you give it, so the start frame sets the character, the place and the style of the whole video. Here's mine ⤵️ You can save it, or make your own with the prompt below.

Tap Recreate. It opens Nano Banana 3 at 4:3
Want your own style? Upload a style picture and add "Match the art style of @Image 1"
Generate a few and keep the one you like most

## 02 · 4. Draft first, then 1080p / Step 3. The prompt formula

[提示词](prompts/02.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

For the video prompt I followed this guide: Pika's Kling 4.5 Preview prompt guide. Its formula goes in this order: the story, the timed beats, the look, the rules, then what to avoid.

Three rules from the guide that matter most here:

- Set the length and shape in the settings, not in the prompt. Writing "25 seconds" or "4:3" in the prompt does nothing
- With a start frame, describe only what moves. The picture already sets the person, the place and the look. Anyone who isn't in the picture, like my ink giant, gets described once, in full
- One main action per beat, and say how each beat ends

Here's the formula as a template ⬇️

Replace every [bracket] with your own scene
Add or remove beats so they add up to your duration
Tap Recreate, open the Frames tab and upload your start frame

## 03 · 4. Draft first, then 1080p / Step 4. My prompt, in the formula

[提示词](prompts/03.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3GK0MOJ0kGj4Sncd7p3TdnvKo2O/6dc3eb91-b540-4fc2-8927-5b0c11b64f2a.mp4>)

Here's my take ⤵️ 25 seconds, straight out of Kling 4.5.

The style switch lands at about 13 seconds. I ran it a few times and kept my favourite.

Kling 4.5 Preview · Frames · 4:3 · 25 s · 1080p · 62.5 credits

Tap Recreate, then open the Frames tab
Put your start frame in Start frame
Start with 480p Draft
Check the credits on the button, then tap Generate

提示词共 10 个时间段，止于 25 秒。

- **0–2s**　特写　Close-up, the camera swings to the side. His burning right fist hits the ink giant in the face. A ring of ink bursts out in slow motion and hangs in the air

- **2–5s**　中景 / 手持　Medium shot, handheld. The ink giant catches his fist in its claw and throws him across the rooftop. He slides through the puddles and stops near the railing

- **5–9s**　低机位　Low angle from the ground. He runs back in, and the ink giant grabs his ankle with a tentacle and slams him down. The concrete cracks under him

- **9–12s**　远景　Wide shot. The ink giant swings three ink blades with glowing purple edges. The last one knocks him back onto one knee

- **12–14s**　　The picture splits into three comic panels with thick black borders. He bursts out through the middle panel, and black ink lines spread across the frame until everything is black-and-white ink

- **14–17s**　跟拍　Tracking shot. He flies at the ink giant and hits its chest with a cyan palm strike. Cyan light floods through its body

- **17–19s**　低机位　Low angle. The ink giant throws him into the railing. The railing bends

- **19–21s**　　He kicks off the bent railing and flies back at the ink giant, trailing cyan fire

- **21–23s**　特写　Close-up from the ink giant's view. He punches straight at the camera. The frame flashes cyan

- **23–25s**　低机位　Low angle, the camera rises. The ink giant collapses into a puddle of ink with two purple eyes. He stands up under the full moon, fire still burning on his fist.
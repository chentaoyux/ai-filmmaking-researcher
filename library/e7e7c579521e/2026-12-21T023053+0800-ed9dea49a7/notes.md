# How I Rebuilt Times Square in Blender and Unreal Engine 5 With AI

[在线原文](https://higgsfield.ai/@unrealsensei/blogs/how-i-rebuilt-times-square-in-blender-and-unreal-engine-5-with-ai) · [归档正文](article.md) · [结构化数据](cases.json)

以下时间轴、动作和运镜来自提示词。标签由关键词辅助提取，未做逐帧鉴定。参数来自 Recreate 链接，未提供的参考图或种子均为未知。

[采集核对记录、展示版本与正文候选](check.md)

中文研读待补充。

## 01 · 1. Connect your agent and price one GPU

[提示词](prompts/01.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 CONNECT HIGGSFIELD MCP IN CLAUDE

Then recreate the workflow

Connect MCP · 分辨率 未知

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/be2c4.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/54ec6.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/39792.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/07bf8.svg>)

Using ChatGPT? Connect Higgsfield to ChatGPT, sign in and mention @Higgsfield in your chat. If you’re using Claude, use the button below. You only need one connection. Use Copy prompt to keep working in the same chat.

Type /gpu in the connected chat. If your app doesn’t show the picker, use this prompt.

## 02 · 2. Get one corner right before building the block

[提示词](prompts/02.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

On Santa Monica Pier, I needed to know where the Ferris wheel sat on the deck before I cared about the color of a single light. An aerial view gives you the footprint. Street photos give you the heights and details.

Attach an overhead view with a scale, a street photo and one side view. Pick a measurement you trust, like the width of a marked crossing. These are my prompts adapted for a smaller build. You can change the location in the first one.

## 03 · 3. Split the scene into files your agents can share

[提示词](prompts/03.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KJGMOizrn303xzK5lyKopGcrt7%2Fffa797b4-b6fc-4573-8602-0a3b37c4df3e.jpg&w=1280&q=85>)

For the pier I had different agents working on the wheel, the coaster and the buildings. Each agent could open Blender, render its part and make changes without saving over somebody else’s work.

wheel.blend, coaster.blend and buildings.blend share a scale and origin. The assembly file brings them together.

For Times Square I used T3 Code with GPT‑6.3 Astra in persistent mode, four more Astra agents and Claude Opus 5.5 as a separate visual reviewer. The key was to ask for that split explicitly. One GPU can run several Blender instances. Add a machine when jobs start waiting on one another.

My Times Square prompt, adapted for a fixed budget

## 04 · 4. Bring the first pass into Unreal

[提示词](prompts/04.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I asked for an early Unreal build so I could catch scale and import problems while the city was still cheap to change. Try one block in a test level first.

## 05 · 5. Put the light from the signs on the street

[提示词](prompts/05.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KJGMOizrn303xzK5lyKopGcrt7%2F26e8dd6e-3346-47c5-8452-4e1437a7bd46.jpg&w=1280&q=85>)

At blue hour, the upper half of Times Square looked great. The lower half was concrete. Adding patches of wet pavement gave the billboards a second place to show up.

The darker strips between the reflections are deliberate. Leave some of the pavement dry.

## 06 · 6. Render a few frames before you rent more GPUs

[提示词](prompts/06.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KJGMOizrn303xzK5lyKopGcrt7%2F3c4dc250-e65a-4606-b9cb-bf9c8c242763.jpg&w=1280&q=85>)

My Santa Monica Pier animation took 4 hours 4 minutes on my RTX 4090. Four RTX PRO 6000s on Higgsfield finished it in 51 minutes 41 seconds. That saved me over three hours on this shot. The hardware and the GPU count both changed.

Each GPU takes a different frame. That’s why the four views show different points in the camera move.

If you already have a scene, pack your external resources in Blender and attach a copy of the .blend file. Open Higgsfield GPU and test the first, middle and last frames on one machine.

## 07 · 6. Render a few frames before you rent more GPUs

[提示词](prompts/07.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

My Santa Monica Pier animation took 4 hours 4 minutes on my RTX 4090. Four RTX PRO 6000s on Higgsfield finished it in 51 minutes 41 seconds. That saved me over three hours on this shot. The hardware and the GPU count both changed.

Each GPU takes a different frame. That’s why the four views show different points in the camera move.

If you already have a scene, pack your external resources in Blender and attach a copy of the .blend file. Open Higgsfield GPU and test the first, middle and last frames on one machine.

If the frames look right and you’re on a deadline, compare the quote for more GPUs. I’d check the total credits as well as the finish time.

## 08 · 7. Save the project and stop the clock

[提示词](prompts/08.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KJGMOizrn303xzK5lyKopGcrt7%2F5df09966-8522-405c-9461-2a6f9ce4b88d.jpg&w=1280&q=85>)

Back on my PC, I used Unreal for the final lighting and retargeted the robots to the Game Animation Sample skeleton so I could explore the pier.

Times Square took about 19 hours. I had up to three cloud GPUs running at once and used 4,384 rental credits. The 15 generated images used another 17.5 credits. My AI coding plan was separate. The four-GPU test above was for the pier.
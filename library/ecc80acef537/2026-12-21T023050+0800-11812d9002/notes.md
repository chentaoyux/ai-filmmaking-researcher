# Build a Roblox Game in 2 Hours With Claude: Every Prompt + Both Skills

[在线原文](https://higgsfield.ai/@sanjii/blogs/build-a-roblox-game-in-2-hours-with-claude-every-prompt-both-skills) · [归档正文](article.md) · [结构化数据](cases.json)

以下时间轴、动作和运镜来自提示词。标签由关键词辅助提取，未做逐帧鉴定。参数来自 Recreate 链接，未提供的参考图或种子均为未知。

[采集核对记录、展示版本与正文候选](check.md)

中文研读待补充。

## 01 · Recreate Everything

[提示词](prompts/01.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: One prompt that runs this whole guide in Claude: the mascot, the game in three passes, the visuals, the shop and the first TikTok. Connect Higgsfield and Roblox Studio first (Step 1).

## 02 · Step 1: Set it up once

[提示词](prompts/02.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

Three connections, about five minutes. Higgsfield has a Free plan, so you can try the connector before you pay for anything. I built this game on Plus.

- In Claude, open Customize → Connectors, click Add custom connector, name it Higgsfield, paste mcp.higgsfield.ai/mcp and log into your Higgsfield account.
- In Roblox Studio, open a new Baseplate, then go to Assistant → Assistant Settings → MCP Servers and switch on Enable Studio as MCP server.
- Under Quick connect, turn on Claude Desktop and restart the Claude app. Studio shows "MCP Ready" in the corner when the link is up.
- Download both skills below and upload them in Claude under Customize → Skills: roblox-game-builder.skill and roblox-tiktok.skill.

What it does: Confirms that Claude can change things inside Studio before you ask it for a whole world. If a red cube shows up, you're connected.

## 03 · Step 3: Generate the mascot

[提示词](prompts/03.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ef02dc69-cdde-4263-9fa3-d9dc3153ee1d.jpg>)

What it does: Generates four mascot options in one go. The clean studio background matters: it's what lets you turn the winner into a 3D model a few minutes later.

## 04 · Step 4: Build the game in three passes / Pass 1: The world

[提示词](prompts/04.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/e16b1176-4cda-4df4-a146-859f727c3d4b.jpg>)

What it does: Builds the island, six player plots, the spawn, the egg pedestal and the sell ring through the Studio connection, and groups everything into folders. No gameplay yet.

## 05 · Step 4: Build the game in three passes / Pass 2: The core loop

[提示词](prompts/05.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Writes the gameplay scripts: one starter unit per plot, collectibles every few seconds, selling in the ring, buying eggs, a simple UI and saved progress.

## 06 · Step 4: Build the game in three passes / Pass 3: Progression

[提示词](prompts/06.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Adds the part that keeps players longer than a minute: six rarities with hatch odds, merging and Rebirth.

## 07 · Step 6: Make it look like a real game / The 3D mascot

[提示词](prompts/07.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Turns the 2D Capy into a game-ready GLB with the colors baked into the texture. The last sentence matters: without it, Claude tends to "fix" an imported mesh by painting over it, and you get a gray blob.

## 08 · Step 6: Make it look like a real game / The rarity army

[提示词](prompts/08.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/8f30f87f-44aa-4842-afa4-06297c2b26fc.jpg>)

What it does: Builds all six rarity tiers from that one mesh inside Studio, by changing materials, colors, small accessories and particle effects. You don't model anything.

## 09 · Step 6: Make it look like a real game / Icon and thumbnail

[提示词](prompts/09.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Generates the square icon and the 16:9 thumbnail. Run it while Claude is still wiring the 3D units into the game: one chat builds, the other generates.

## 10 · Step 6: Make it look like a real game / Sound

[提示词](prompts/10.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Replaces the rough default Roblox sound effects with a custom set, generated in the same chat.

## 11 · Step 7: Add the shop / Daily shop skins

[提示词](prompts/11.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/0963c750-f177-4f8c-aee9-ca97249fb71f.jpg>)

What it does: Generates five themed skin cards. Each one costs a few cents to make and goes into the shop at 49 Robux.

## 12 · Step 7: Add the shop / Prices and products

[提示词](prompts/12.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Maps out the Robux prices and writes the MarketplaceService script. You create the passes and products in Creator Hub, paste the IDs back into the chat, and Claude wires them in.

## 13 · Step 7: Add the shop / The first five minutes

[提示词](prompts/13.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Makes the start generous on purpose. In another creator's AI Roblox test, the very first player quit right after the tutorial because they couldn't afford a second egg.

## 14 · Step 9: Build the TikTok machine / Break down what already works

[提示词](prompts/14.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Breaks three viral Roblox story TikToks down shot by shot and gives you the pattern they share as a checklist. Paste the three links into the same message.

## 15 · Step 9: Build the TikTok machine / One chat, one TikTok

[提示词](prompts/15.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/cbd5fae0-aee2-49b6-913e-b52d198132eb.jpg>)

What it does: Writes a 25-to-30-second vertical script on the five beats, generates a keyframe for every shot with Capy as the reference, animates each one, adds sound effects and ends on the search card. It stops once, after the script, so you can read it before any credits are spent.

## 16 · Step 9: Build the TikTok machine / One chat, one TikTok

[提示词](prompts/16.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

What it does: Writes a 25-to-30-second vertical script on the five beats, generates a keyframe for every shot with Capy as the reference, animates each one, adds sound effects and ends on the search card. It stops once, after the script, so you can read it before any credits are spent.

What it does: Makes three more videos with different stories, in the same style, from the same character.
# How I Built a Roblox Dungeon Crawler With Claude and Higgsfield

[在线原文](https://higgsfield.ai/@thedevking/blogs/how-i-built-a-roblox-dungeon-crawler-with-claude-and-higgsfield) · [归档正文](article.md) · [结构化数据](cases.json)

以下时间轴、动作和运镜来自提示词。标签由关键词辅助提取，未做逐帧鉴定。参数来自 Recreate 链接，未提供的参考图或种子均为未知。

[采集核对记录、展示版本与正文候选](check.md)

中文研读待补充。

## 01 · 1. Make sure Claude can actually change your game

[提示词](prompts/01.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

Open a new experience in Roblox Studio. In the Assistant panel, open the three dots, go to Settings → MCP Servers and copy the setup instructions for Claude Code.

In the Claude desktop app, click Code, choose a folder for this game and paste those instructions. Start a fresh session in that folder. Studio should show a connected client. Here’s my first test.

## 02 · 2. Make two files before you build anything

[提示词](prompts/02.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I put the whole game idea into one message. The important part was what I asked for at the end. I wanted a plan I could read and a short set of instructions Claude would see the next time I opened the project.

## 03 · 3. Pick the look of the dungeon

[提示词](prompts/03.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I wanted a peaceful place to come back to, so I kept the lava in the dungeon. Getting the look right here saved me from having to explain the same thing for every wall, enemy and menu.

## 04 · 3. Pick the look of the dungeon

[提示词](prompts/04.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I wanted a peaceful place to come back to, so I kept the lava in the dungeon. Getting the look right here saved me from having to explain the same thing for every wall, enemy and menu.

## 05 · 3. Pick the look of the dungeon

[提示词](prompts/05.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KHTWvPzKqgCP5cv7p2j3GMliIG%2F1479f25d-8e23-4d5e-94f6-f7484e3072d8.jpg&w=1280&q=85>)

I wanted a peaceful place to come back to, so I kept the lava in the dungeon. Getting the look right here saved me from having to explain the same thing for every wall, enemy and menu.

I picked the angled map. I could see the route, but the portal was in the wrong spot.

## 06 · 4. Walk through a gray room first

[提示词](prompts/06.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

My first room was way out in the distance and the doorway was off-center. You can find both problems in a few seconds by spawning in.

## 07 · 4. Walk through a gray room first

[提示词](prompts/07.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

My first room was way out in the distance and the doorway was off-center. You can find both problems in a few seconds by spawning in.

My first kit had 13 pieces. That’s enough for one bad decision to get expensive. Try a single pillar before you approve the rest.

## 08 · 4. Walk through a gray room first

[提示词](prompts/08.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

My first room was way out in the distance and the doorway was off-center. You can find both problems in a few seconds by spawning in.

My first kit had 13 pieces. That’s enough for one bad decision to get expensive. Try a single pillar before you approve the rest.

## 09 · 5. Try the gear on a dummy

[提示词](prompts/09.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

The first armor looked great in the pictures. Then I put it on my avatar and basically none of it fit.

## 10 · 5. Try the gear on a dummy

[提示词](prompts/10.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KHTWvPzKqgCP5cv7p2j3GMliIG%2F33592226-448a-4f2f-85c6-7c9568529050.jpg&w=1280&q=85>)

The first armor looked great in the pictures. Then I put it on my avatar and basically none of it fit.

Cover the labels. Can you still tell which one is legendary?

## 11 · 6. Design one health bar before you make every menu

[提示词](prompts/11.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I asked for three different looks. C was the closest, so I asked for more versions of C. Then I shortened the nameplate and had Claude match the angles on the health and XP bars.

## 12 · 6. Design one health bar before you make every menu

[提示词](prompts/12.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I asked for three different looks. C was the closest, so I asked for more versions of C. Then I shortened the nameplate and had Claude match the angles on the health and XP bars.

## 13 · 7. Animate one move, then connect the game

[提示词](prompts/13.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I used Blender in the background for the animations. I started with just one, because if the first one looks off, I don’t want fourteen more like it.

## 14 · 7. Animate one move, then connect the game

[提示词](prompts/14.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I used Blender in the background for the animations. I started with just one, because if the first one looks off, I don’t want fourteen more like it.

Before asking Claude to connect everything, I gave it a chance to ask me questions. I went with the whole server entering together, PC controls first, and placeholders for sound and visual effects.

## 15 · 7. Animate one move, then connect the game

[提示词](prompts/15.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

I used Blender in the background for the animations. I started with just one, because if the first one looks off, I don’t want fourteen more like it.

Before asking Claude to connect everything, I gave it a chance to ask me questions. I went with the whole server entering together, PC controls first, and placeholders for sound and visual effects.

Then came the portal problem. If you get stuck, give Claude a screenshot and tell it exactly where the game stopped doing what you expected.

## 16 · 7. Animate one move, then connect the game

[提示词](prompts/16.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KHTWvPzKqgCP5cv7p2j3GMliIG%2F59f071b1-f120-4fe3-a94c-8fcfd00d425e.jpg&w=1280&q=85>)

I used Blender in the background for the animations. I started with just one, because if the first one looks off, I don’t want fourteen more like it.

Before asking Claude to connect everything, I gave it a chance to ask me questions. I went with the whole server entering together, PC controls first, and placeholders for sound and visual effects.

Then came the portal problem. If you get stuck, give Claude a screenshot and tell it exactly where the game stopped doing what you expected.

When the last golem went down, the lava gate opened and I got a common Iron Chestplate.

Once the gate works, give Claude the go-ahead to build out the run.

## 17 · 8. Make the important moments easy to hear and see

[提示词](prompts/17.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

Claude came back with 32 sounds on the list. Start with the ones that tell you something happened. Can you tell when a hit lands, when the gate opens and when you’ve picked up something rare?

## 18 · 8. Make the important moments easy to hear and see

[提示词](prompts/18.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

Claude came back with 32 sounds on the list. Start with the ones that tell you something happened. Can you tell when a hit lands, when the gate opens and when you’ve picked up something rare?

## 19 · 9. Make the game page and play a real run

[提示词](prompts/19.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

For the Roblox listing, I used the same artwork I’d already picked for the game. If you make a thumbnail that promises a massive lava boss, players should actually get to see that boss.

## 20 · 9. Make the game page and play a real run

[提示词](prompts/20.txt) · 模型未标明 · 画幅未知 · 链接时长 未知 秒 · 页面 无时长标注 · 分辨率 未知

For the Roblox listing, I used the same artwork I’d already picked for the game. If you make a thumbnail that promises a massive lava boss, players should actually get to see that boss.

I published the game as My First Game and joined it from Roblox. Getting to the Titan and beating him were two very different problems. I ended up giving myself 10,000 HP and 20× damage just to see the ending.

The Titan fell back into the lava, I picked up Sapphire Leggings and I headed back to the blacksmith. It didn’t tell me whether a level-three player could win. For your own game, keep those boosts in a private test and do another run with normal stats.
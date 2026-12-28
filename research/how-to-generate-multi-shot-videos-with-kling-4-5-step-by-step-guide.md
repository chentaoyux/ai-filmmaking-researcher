# How to Generate Multi-Shot Videos With Kling 4.5: Step-by-Step Guide

- **来源**: higgsfield
- **原文链接**: https://higgsfield.ai/blog/kling-4-5-multi-shot-video
- **作者**: Higgsfield
- **发布日期**: 2026-12-19
- **主模型**: Kling 4.5 Preview
- **归档时间**: 2026-12-24T03:40:18+00:00

## 核心摘要

Higgsfield 官方于 2026-12-19 发布的 Kling 4.5 Preview 分步多镜头制作教程（PR Newswire 2026-12-23 通稿重点推荐）。核心提出“带时间戳的编号分镜表（Timed Shot List）”提示词范式，利用高达 16,000 tokens 的提示词上限在单次 3–45 秒生成中完成硬切、多景别、角色动作与原生音画同步（含多语种对白与中途切语言）。教程完整公开了 3 个实测案例的英文原版提示词、1 条 Seedream 5.5 首帧图提示词、Director vs Precision 生成模式差异、计费数据、7 项排错表，以及 3 个弃用废片的具体缺陷记录。

## 案例与原始提示词

### 1. Example 1: Multi-Shot Video From Text (Motorsport Pit Stop)

- **模型**: Kling 4.5 Preview | **时长**: 15s | **画幅**: 16:9 | **风格**: Cinematic motorsport documentary realism

#### 分镜时间轴

| 时间段 | 镜头与动作设计 |
| :--- | :--- |
| 0.0s-4.0s | LOW WIDE (24mm, 30cm机位高度, static): THE CAR 驶入维修区停在标线处，刹车点头与热浪，技师两侧围拢。HARD CUT. |
| 4.0s-8.0s | EXTREME CLOSE-UP (85mm, slight handheld shake): 风炮拆装左前轮，刹车盘橙红发光。HARD CUT. |
| 8.0s-11.5s | MEDIUM (50mm, slow push-in): 车队主管俯身于 9.0s 喊出唯一台词 "Fronts on, rears on... you're clear, go!"。HARD CUT. |
| 11.5s-15.0s | WIDE (28mm, 高机位俯拍 + 约 1 米缓慢降镜 crane down): 千斤顶落下车身微弹，赛车驶出，停留在摇晃气管画面收尾。 |

#### 原始提示词（Verbatim）

```text
FORMAT: Cinematic motorsport scene, present day, documentary realism, like behind-the-scenes race weekend footage. Four shots joined by hard cuts, each a clearly different shot size: low wide, extreme close-up, medium, wide. Natural real-time speed. Sound from 0.0s.

KEY OBJECT: THE CAR - a modern open-wheel single-seater race car of fictional design, matte sand-beige bodywork with deep maroon accents on the front wing, sidepods and engine cover, maroon wheel rims, plain black slick tyres, no numbers, no sponsor decals. THE CAR must be clearly visible in every shot.

PLACE: a clean, brightly lit pit garage at a race circuit. Plain light-grey wall panels with no signage, polished grey epoxy floor with painted white bay lines, tyre stacks under electric tyre blankets, monitors on a pit wall stand showing only abstract graphs, air hoses and wheel guns hanging from an overhead gantry. The open garage door looks out onto the pit lane in bright afternoon daylight.

CHARACTERS: THE CREW: eight mechanics in identical maroon fireproof overalls with no logos, matte grey helmets with clear visors, black gloves; fast, precise, focused. THE CREW CHIEF: man in his 40s, same maroon overalls, headset over a cap, holding a lollipop-style stop board with a plain circle and no lettering.

SHOT 1 (0.0s to 4.0s) LOW WIDE: 24mm lens, camera 30 cm above the floor inside the garage, looking out to the pit lane. THE CAR rolls in from the pit lane toward the camera and stops on its bay marks; the front wheels fill the lower third of the frame as it brakes, the nose dips slightly, heat haze shimmers off the brakes. The crew steps in from both sides. Camera static. HARD CUT.

SHOT 2 (4.0s to 8.0s) EXTREME CLOSE-UP: 85mm lens at wheel height on the front-left wheel of THE CAR. A mechanic drives the wheel gun onto the wheel nut, a sharp burst, the maroon rim comes off and a fresh slick tyre goes on, the gun fires again. Brake disc glowing orange behind the spokes. Slight handheld shake. HARD CUT.

SHOT 3 (8.0s to 11.5s) MEDIUM: 50mm lens, chest height beside the cockpit of THE CAR. The crew chief leans toward the driver in the cockpit and at 9.0s shouts over the noise, sharp and confident: "Fronts on, rears on... you're clear, go!" Mechanics pull tyre blankets away in the background. Camera slowly pushes in toward the crew chief. HARD CUT.

SHOT 4 (11.5s to 15.0s) WIDE: 28mm lens, high corner of the garage looking down, the whole bay visible. The front and rear jacks drop, THE CAR lands on its tyres with a small bounce, the crew steps back in unison, the car pulls out toward the bright pit lane. Slow crane down of about one meter. Hold on the empty bay with swaying air hoses until the last frame.

PHYSICS: the car has real weight: the nose dips under braking, suspension compresses as it lands off the jacks; hoses swing after the car leaves; heat haze over the brakes and exhaust.

LIGHT: bright, even overhead LED panels inside the garage, crisp reflections on the bodywork and floor; strong daylight from the open door behind the car creates a rim light on the bodywork.

GRADE: clean modern look, cool neutral greys, sand-beige and deep maroon as the only colours, deep blacks on the tyres, natural skin, no grain.

SOUND: high-pitched hybrid engine idle and revs are the loudest layer, from 0.0s; rapid wheel-gun bursts in shot 2; the crew chief's single line at 9.0s; air hoses hissing, tyre blankets rustling; engine revs up and fades as the car leaves in shot 4. No music.

NEGATIVES: no text, no letters, no numbers, no logos, no sponsor decals, no real team liveries, no readable signs, no morphing wheels or extra wheels, nobody looks into the camera, no other dialogue.
```

#### 官方缺陷与局限记录

- 弃用废片缺陷（官方记录）：在第 4 镜头（Shot 4）中，赛车以倒车方式驶离维修间（the car left the garage in reverse in Shot 4）。
- 成本教训：两次均直接跑 1080p（共 232.5 credits），未使用 480p Draft 排错（若先用草稿，单次 15s 试错仅需 30 credits 而非 116.25 credits）。

#### 方法论拆解

展示了极高复用价值的 9 模块提示词骨架：FORMAT → KEY OBJECT → PLACE → CHARACTERS → SHOT 1..N（显式标注焦段、机位高度、唯一主运镜、HARD CUT）→ PHYSICS → LIGHT → GRADE → SOUND → NEGATIVES。使用全大写锚点词 THE CAR 在每个镜头重复引用，有效抑制核心道具丢失；同时通过 PHYSICS 独立区块锁死刹车点头与悬挂回弹重量感。

### 2. Example 2: Anime Multi-Shot Video From Text (Rooftop Courier)

- **模型**: Kling 4.5 Preview | **时长**: 15s | **画幅**: 16:9 | **风格**: Hand-drawn 2D anime film, cel shading, watercolor backgrounds

#### 分镜时间轴

| 时间段 | 镜头与动作设计 |
| :--- | :--- |
| 0.0s-4.0s | EXTREME WIDE (slow pan): 邮差屋脊奔跑跨越楼距，海鸥惊飞，手举发光信件。HARD CUT. |
| 4.0s-8.0s | MEDIUM TRACKING (shoulder height): 阵风吹脱信件，她起跳抓空后再次扑抓接住并蹲落瓦片（7.0s 瓦片碎响）。HARD CUT. |
| 8.0s-11.0s | EXTREME CLOSE-UP: 信件金光映照琥珀瞳孔，9.0s 低语 "Not today... you're going home."。HARD CUT. |
| 11.0s-15.0s | WIDE (slow rise + push forward): 背影打开双手，信件化作金色纸鸟群飞向港口夕阳。 |

#### 原始提示词（Verbatim）

```text
FORMAT: Hand-drawn 2D anime film, cel shading with clean ink outlines, painted watercolor backgrounds, soft bloom on highlights. Never photoreal, never 3D CGI. Four shots joined by hard cuts, each a clearly different shot size: extreme wide, medium tracking, extreme close-up, wide. Natural real-time speed. Sound from 0.0s.

KEY OBJECT: THE LETTER - a cream paper envelope sealed with a round red wax seal, glowing with a faint warm golden light from inside. THE LETTER must be clearly visible in every shot.

CHARACTER: THE COURIER: young woman in her early 20s, short messy silver-blue hair, large amber eyes, oversized mustard-yellow raincoat over a white shirt, brown leather satchel across her body, red sneakers. Same design and colours in every shot.

PLACE: the rooftops of a dense hillside seaside town at sunset: tiled roofs, water tanks, laundry lines, TV antennas, a distant harbour with ships, warm orange sky with towering pink clouds. No readable signs.

SHOT 1 (0.0s to 4.0s) EXTREME WIDE: the camera looks across the rooftops toward the sunset. THE COURIER sprints along a roof ridge and leaps the gap to the next building, raincoat flaring behind her, a flock of gulls scattering. THE LETTER is clutched in her raised hand, its gold glow a small spark against the orange sky. Slow pan following her jump. HARD CUT.

SHOT 2 (4.0s to 8.0s) MEDIUM TRACKING: camera runs beside her at shoulder height. A gust rips THE LETTER from her fingers; it tumbles up into the air. She reaches, misses, then jumps and snatches it back with both hands, landing in a crouch on the tiles, a few roof tiles clattering. Laundry flaps in the wind behind her. HARD CUT.

SHOT 3 (8.0s to 11.0s) EXTREME CLOSE-UP: her face and THE LETTER held against her chest. Her amber eyes reflect the golden glow, a strand of hair blows across her cheek, she exhales in relief and smiles. At 9.0s she whispers to the letter, playful and out of breath: "Not today... you're going home." HARD CUT.

SHOT 4 (11.0s to 15.0s) WIDE: from behind her, she stands on the roof edge and opens her hands. THE LETTER unfolds into a swarm of small glowing paper birds that fly off over the town toward the harbour, leaving trails of gold sparkles. Slow camera rise and push forward over her shoulder. Hold on the birds crossing the sunset until the last frame.

LIGHT: low sunset sun from frame right, warm rim light on her hair and raincoat, long violet shadows on the roofs, the letter's gold glow lights her face from below in shot 3.

GRADE: warm orange, pink and violet sky, mustard yellow and red as character accents, gold for the letter and birds; soft painted gradients, gentle bloom.

SOUND: wind gusts and fluttering fabric are the loudest layer from 0.0s; light running footsteps on roof tiles in shots 1 and 2; gulls crying in shot 1; tiles clattering at 7.0s; her single whispered line at 9.0s; a rush of paper wings in shot 4. Soft orchestral strings with piano, about 80 BPM, swelling on the paper birds in shot 4.

NEGATIVES: no text, no letters or writing on screen, no logos, no readable signs, no photorealism, no 3D look, no morphing of her face or outfit, no extra characters in the foreground, she never looks into the camera, no other dialogue.
```

#### 官方缺陷与局限记录

- 弃用废片缺陷（官方记录）：结尾飞鸟群颜色偏淡（paper birds in the finale came out paler），且主角额外长出了提示词中未描述的打底裤/紧身裤（gained leggings that the prompt did not describe）。

#### 方法论拆解

展示了 2D 手绘赛璐璐防 3D 漂移约束（Never photoreal, never 3D CGI）以及精准音乐触发写法（显式写明 Soft orchestral strings with piano, about 80 BPM, swelling on the paper birds in shot 4，因为模型仅在提示词要求时才加配乐）。同时印证了未写明的下装区域容易被模型自动脑补多余服装（如打底裤）。

### 3. Example 3: Multi-Shot Video With a Start Frame (Dawn Ridge Trail Runner)

- **模型**: Kling 4.5 Preview | **时长**: 20s | **画幅**: 16:9 | **风格**: Cinematic outdoor sports documentary realism

#### 分镜时间轴

| 时间段 | 镜头与动作设计 |
| :--- | :--- |
| 0.0s-5.0s | AERIAL FOLLOW (drone forward & descend): 严格衔接首帧，无人机向前下降逼近山脊奔跑者。HARD CUT. |
| 5.0s-10.0s | LOW SIDE TRACKING (24mm, 20cm贴地 + 末秒上摇 tilt up): 侧跟跑鞋碎石飞溅，最后一秒摇至脸部与橙色发带。HARD CUT. |
| 10.0s-15.0s | HANDHELD FRONT (50mm, 倒跑手持): 汗珠、冷空气白雾呼气、视线绝不看镜头，摄影师逐渐落后使主体放大。HARD CUT. |
| 15.0s-20.0s | ORBIT AND RISE (环绕约 90° + 上升约 5m): 抵达山顶停下喘息，揭示日出与云海，停帧收尾。 |

#### 原始提示词（Verbatim）

```text
[START FRAME PROMPT — Seedream 5.5, 16:9]
Cinematic photograph at dawn in high mountains. Wide aerial view from behind and slightly above a lone trail runner on a narrow rocky ridge trail, mid-stride, running away from the camera toward a peak on the right. The runner: lean man in his 30s, short dark hair, black long-sleeve running top, grey running shorts, black trail shoes, a bright orange headband clearly visible. The ridge drops into deep valleys filled with low fog on both sides. The sun is just below the horizon ahead, the sky glows orange and pink, rocks hold cool blue shadows. Documentary realism, natural color, slightly underexposed, 16:9. No text, no logos.

[VIDEO PROMPT — Kling 4.5 Preview, 20s]
FORMAT: Cinematic outdoor sports film, documentary realism. Four shots of 5 seconds each, joined by hard cuts; every shot has its own clearly different camera move. Natural real-time speed. The video opens exactly on the start frame. Sound from 0.0s. 

CHARACTER: THE RUNNER: lean man in his 30s, short dark hair, black long-sleeve running top, grey running shorts, black trail shoes, a bright orange headband. THE ORANGE HEADBAND must be clearly visible in every shot. Same runner, same clothes in all four shots.

PLACE: a narrow rocky ridge trail high in the mountains at dawn, deep valleys filled with low fog on both sides, the sun just rising over the far peaks ahead.

SHOT 1 (0.0s to 5.0s) AERIAL FOLLOW: drone behind and above the runner, exactly as in the start frame. The drone flies steadily forward and slowly descends, closing the distance; the runner keeps running up the ridge, THE ORANGE HEADBAND a bright dot against grey rock, fog drifting through the saddle. The move must be clearly visible. HARD CUT.

SHOT 2 (5.0s to 10.0s) LOW SIDE TRACKING: 24mm lens, camera 20 cm above the trail on the runner's left, tracking sideways at his pace, parallel to his feet. Trail shoes strike the gravel, small stones roll away, dust kicks up into the low sunlight. In the last second the camera tilts up from the shoes to his face and THE ORANGE HEADBAND against the glowing sky. HARD CUT.

SHOT 3 (10.0s to 15.0s) HANDHELD FRONT: 50mm lens, chest-up, the operator runs backwards in front of the runner, natural handheld bounce in rhythm with his steps. Sweat on his forehead under THE ORANGE HEADBAND, breath visible as vapour in the cold air, jaw set, eyes fixed on the trail ahead past the camera, never into the lens. The camera slowly loses ground, the runner grows in frame. HARD CUT.

SHOT 4 (15.0s to 20.0s) ORBIT AND RISE: the runner reaches the top of the ridge, slows down and stops, hands on hips, chest heaving. The camera orbits about 90 degrees around him from behind-left to his front-right while rising about 5 meters, revealing the sun breaking over the horizon and the sea of fog below. THE ORANGE HEADBAND catches the first direct sunlight. Hold the wide final frame until the last frame.

PHYSICS: each footstrike loads the leg, weight shifts on loose rock, top and shorts ripple in the wind, hair moves with gusts.

LIGHT: low dawn sun ahead as the only key source, warm rim light on the runner's edges, cool blue skylight fills the shadow side; the face is half-lit, rocks keep long blue shadows.

GRADE: natural color, orange and pink sky against slate blue rock and white fog, slightly underexposed, not over-graded; THE ORANGE HEADBAND is the only saturated accent on the runner.

SOUND: wind gusting across the ridge is constant from 0.0s, loudest in shots 1 and 4; crunching footsteps on gravel at about three steps per second, clearly audible in shots 1 to 3 and loudest in shot 2; heavy rhythmic breathing in shot 3; in shot 4 the footsteps slow down and stop, leaving wind and breath. No music, no speech.

NEGATIVES: no text, no logos, no brand marks on clothes or shoes, no second runner, no morphing of the face or headband, nobody looks into the camera.
```

#### 官方缺陷与局限记录

- 弃用废片缺陷（官方记录）：第 4 镜头（Shot 4）中日出停留在画外（the sunrise stayed out of frame in Shot 4）。
- 运镜复杂度提示：官方指出该例 Shot 2（横跟+上摇）与 Shot 4（环绕+上升）属于复合运镜例外，普通镜头仍建议每镜只给一个主运镜。

#### 方法论拆解

展示了 Frames 首帧模式的跨镜头色锚策略：用低饱和黑白灰服饰衬托唯一高饱和锚点 THE ORANGE HEADBAND，并在全 4 镜重复点名。总耗费 312 credits（含 Seedream 5.5 首帧图 2 credits + 2 次 20s 1080p 渲染 310 credits）。

## 现有 Skills 升级建议

- **kling-4-5-animation-studio**: 1) 新增官方“9 模块硬切多镜头骨架”（FORMAT / KEY OBJECT / PLACE / CHARACTERS / SHOT 1..N / PHYSICS / LIGHT / GRADE / SOUND / NEGATIVES）与大写锚点词重复规则；2) 补充 Reference 模式下 Director vs Precision 模式选型指引；3) 补充 3 类官方实测弃用废片避坑清单（赛车倒车驶出、2D角色凭空多出打底裤、结尾日出出画）；4) 标注 Higgsfield 不同时间点价格波动差异（12/14 博客记 480p 1 credit/s、1080p 2.5 credits/s；12/19 博客记 480p 2 credits/s、1080p 7.75 credits/s）。
- **cinema-masterpiece-director**: 强化 Kling 4.5 16,000 tokens 提示词预算与“多语种对白+中途切语言”能力；将“480p Draft 排错→Assets 一键 Generate in 1080p”固化为标准预算控制门禁，并明确“音乐仅在显式请求时生成”。
- **ai-vfx-prompter**: 在提示词结构中加入独立的 PHYSICS 区块（刹车点头、悬挂压缩回弹、足部受力碎石飞溅），以及防止未写明服装区域漂移（如打底裤）的完整穿搭锁定检查项。

# THE LAST TALISMAN: How I Made an 89-Second Sakuga Anime with Kling 4.5 Reference Mode (Full Fight Prompt Inside)

[在线原文](https://higgsfield.ai/@crowey/blogs/the-last-talisman-sakuga-anime-kling-4-5-reference-mode) · [归档正文](article.md) · [结构化数据](cases.json)

以下时间轴、动作和运镜来自提示词。标签由关键词辅助提取，未做逐帧鉴定。参数来自 Recreate 链接，未提供的参考图或种子均为未知。

[采集核对记录、展示版本与正文候选](check.md)

中文研读待补充。

## 01 · Step 4: The prompt blueprint that fixed the fights

[提示词](prompts/01.txt) · kling_4_5_preview · 16:9 · 链接时长 7 秒 · 页面 无时长标注 · 分辨率 1080p

My first fight runs were lame: correct, but slow and stiff. I compared my prompts with the most watched entries and rebuilt them. These changes made round two and three far better:

- One action per time block -> a chain of three to five linked actions per block: still wind-up, attack, dodge or answer, consequence in the surroundings.
- Neutral camera labels -> the camera as a participant: position, height, distance in meters and movement in every block, jolts on impact, still during freeze frames.
- One paragraph for everything -> separate sections: STYLE, SAKUGA, CAMERA, PHYSICS, SHOTS, time blocks, GEOGRAPHY, KEEP, CONSTRAINTS, AUDIO.
- Fine contact like blade against claw -> big unambiguous hits like shockwaves, craters and breaking walls; contact only inside a freeze or impact frame.
- Open endings -> every shot names its end state and what does not happen in it.
- "Normal size" -> size anchors like "as tall as a doorway" and "whole body visible, both feet on the ground" in every wide shot.
- No sides -> in every shot who is left, who is right, the distance in meters and who is not in frame.

Here is the complete prompt of one fight run from the film: seven seconds, three shots, five reference images. Its three shots appear in the film between 0:48 and 0:59.

提示词共 3 个时间段，止于 7 秒。

- **0–2.5s**　俯视线索　Opening frame: shot from behind THE VILLAGERS at night, the camera low at their shoulder height. The three villagers crouch in the left foreground with their backs to the camera, pressed against the wooden wall of a house. Eight meters in front of them, in the middle of the burning street of [Image 4], stands THE ONI MASTER, facing them, his whole body visible, both feet on the ground; RIN is not in this shot. His head snaps toward them at a wrong angle. With one jerk he rips a burning roof beam off the ruined house beside him and hurls it at them; the beam spins over their heads and smashes into the wall high above them in a burst of sparks and splinters; they duck and throw their arms over their heads. Then he strides toward them and raises his right arm high above his head, dark violet flame flaring around it; the camera shakes and pushes in on him. The shot ends with his arm still raised, three meters away from them

- **2.5–4s**　甩动 / 手持 / 俯视线索　Hard cut, low handheld side view of the burning street, RIN on the left and THE ONI MASTER on the right, four meters apart, both whole bodies visible, no villagers. RIN stands in a low stance, the whole katana in both hands, its blade wrapped in crackling yellow lightning; a short, still wind-up. Then she bursts forward, leaving a yellow after-image, and springs high into the air toward his head, the katana raised over her head in both hands; he jerks his head up toward her; the camera whips up with her. The shot ends while she is still in the air above him with the blade raised high; the blade does not come down and touches nothing in this shot

- **4–7s**　特写 / 远景 / 后退　Hard cut, wide side view of the same street, the camera level at standing eye height, fifteen meters away: RIN on the left third of the frame, THE ONI MASTER on the right third, six meters apart, both whole bodies visible. RIN drops out of the air and lands on her feet, skidding backward to the left in a low stance, dust trailing from her sandals; in her right hand she holds only the broken lower half of the katana. She is seen in profile, facing him, and keeps her eyes on him the whole time; she never turns toward the camera. A beat of complete stillness, the two facing each other. Then THE ONI MASTER throws his head back and roars; a ring-shaped shockwave of dark violet smoke bursts out of his body and races across the ground toward her; the house fires bend flat and splinters fly. RIN raises her left arm in front of her face and braces; the shockwave hits her inside a three-frame freeze; she cries out, is lifted off her feet and hurled backward to the left, flying out of the left edge of the frame. THE ONI MASTER stays standing on the right, both feet on the ground.
GEOGRAPHY: In side views RIN is on screen left and her opponent on screen right. When the night sky is visible, the full moon is in the upper left. KEEP: only the characters named in this clip, each exactly as in its reference image and never doubled within a shot unless this clip says so; designs and colors identical in every shot; no blood, no wounds; no children; nothing modern; no text, no subtitles, no logos, no religious symbols; no character sheets or turnaround views. CONSTRAINTS: The clip starts directly inside the scene of the first time block; no reference image, character sheet, turnaround view or split screen ever appears. Exactly the characters named in a time block are visible in it. Every character keeps the design, size and colors of its reference image in every shot. In fights, a blade never touches a hand or a claw; contact happens only where a time block names it, and then inside a freeze or impact frame. ONI RULES: THE ONI MASTER has the size of a tall man, as tall as a doorway, never a giant. In every wide shot his whole body is visible, his feet or knees on the ground, nothing of him hidden below the ground. Each of his hands has a thumb and four fingers; no close-ups of his hands. AUDIO: no music, no spoken words, only wordless voices; fire roar and frightened gasps, a wooden crash at 1s, heavy steps and a low growl; at 2.5s crackling lightning, a rush of air and a short wordless battle shout; at 4s a skidding landing, a beat of silence at 5s, then a distorted roar, a deep boom, rushing wind and one short cry
# The Kling 4.5 Fight Prompt: How I Got a Broken Fight to Work

[在线原文](https://higgsfield.ai/@junoaven/blogs/the-kling-4-5-fight-prompt-how-i-got-a-broken-fight-to-work) · [归档正文](article.md) · [结构化数据](cases.json)

以下时间轴、动作和运镜来自提示词。标签由关键词辅助提取，未做逐帧鉴定。参数来自 Recreate 链接，未提供的参考图或种子均为未知。

[采集核对记录、展示版本与正文候选](check.md)

中文研读待补充。

## 01 · Step 1: The Kling 4.5 fight prompt

[提示词](prompts/01.txt) · kling_4_5_preview · 画幅未知 · 链接时长 45 秒 · 页面 无时长标注 · 分辨率 1080p

The rule: write the prompt for the model that will generate it. This is the prompt written for Kling 4.5, and it's the one behind the final fight.

It starts from a start frame, the first picture of the video: both fighters facing each other on the wet rooftop. The prompt describes what happens from that frame on, and it doesn't point to any reference images.

提示词共 6 个时间段，止于 45 秒。

- **0–6s**　　— Power Manifestation & Rain Reaction (Continuing from Start Frame):

- **6–13s**　　— High-Speed Anime Cross-Clashes Across the Rain:

- **13–20s**　　— Darkness Blade Slicing Foxfire in Close Quarters:

- **20–28s**　　— Nine-Tailed Fox Spirit Transformation:

- **28–36s**　　— Void Eclipse Escalation & Ultimate Clash:

- **36–45s**　　— Rain-Splitting Shockwave & Breathless Aftermath:

## 02 · Bonus: the HappyWan prompt, for comparison

[提示词](prompts/02.txt) · happy_wan · 画幅未知 · 链接时长 45 秒 · 页面 无时长标注 · 分辨率 720p

This is the prompt behind the HappyWan fight, copied exactly as it was sent. The first Kling take used this same text, minus the <<<image_1>>>, <<<image_2>>> and <<<image_3>>> marks.

<<<image_1>>> is the black-clad woman, <<<image_2>>> is the white-clad woman, and <<<image_3>>> is the rooftop courtyard.

提示词共 26 个时间段，止于 45 秒。

- **0–3s**　俯视线索　— FLOOR-LEVEL TRACK TO TILT-UP, ARRIVAL. THIRD PERSON.
CAMERA: 35mm 12cm above flooded slate, gliding past a wet dark foreground timber pillar frame-left in soft focus, then tilting smoothly up as boots step in.
FIRST FRAME: <<<image_3>>>'s pitch-dark rainy courtyard; heavy rain dimples mirror water reflecting narrow amber lantern streaks and blurred Seoul towers; wet pillar and dripping eave anchor upper-left in shadow

- **0–1.5s**　　Camera glides low across rippling water as <<<image_2>>>'s white boots step into frame-right, splashing water and fracturing golden reflections; burnt-orange ribbon sways past white fishnets

- **1.5–3s**　低机位 / 环绕　Camera tilts up to a backlit low three-quarter angle on <<<image_2>>> against dark Seoul towers, cold blue rim light carving wet loose hair and pale jaw while six matte-black zero-glow spheres drift into a tilted ellipse behind her, swallowing nearby lantern glow.
END: Backlit low angle of white-clad woman frame-right facing left in rain, six spheres orbiting. Hard cut

- **3–6s**　手持　— OVER-THE-SHOULDER 85MM PUSH-IN, CHALLENGE. THIRD PERSON.
CAMERA: 85mm shallow-DOF 1.5m behind <<<image_1>>>'s left shoulder at eye level, pushing slowly forward 30cm toward <<<image_2>>>'s face with organic handheld sway.
FIRST FRAME: Dark out-of-focus shoulder, ponytail edge, and black sleeve of <<<image_1>>> anchor left third in silhouette; razor-sharp right third stands <<<image_2>>> facing left in rain, half her face in deep shadow and edge carved by cold blue rim light while blurred matte-black spheres drift behind her

- **3–5.7s**　　Camera pushes slowly in; rain glistens on her cheek as she tilts her head slightly, unblinking, matte-black lips parting barely to whisper in cold measured Korean: "온기는 남겼네. 어둠 속에서도 버틸지 볼까."

- **5.7–6s**　特写　Smoky gaze holds as a sphere glides past her shoulder in soft bokeh.
END: Tight chiaroscuro OTS close-up of white-clad woman frame-right. Hard cut

- **6–10s**　　— COUNTER-ANGLE OTS TO DOLLY ZOOM, IGNITION. THIRD PERSON.
CAMERA: 85mm shallow-DOF 1.5m behind <<<image_2>>>'s right shoulder at eye level, holding tightly on <<<image_1>>>'s face 6.0–8.2s, then snapping into an aggressive dolly zoom (track back, zoom in) 8.2–10.0s as fire erupts.
FIRST FRAME: Out-of-focus white shoulder and burnt-orange ribbon of <<<image_2>>> anchor right third in foreground depth; razor-sharp left third stands <<<image_1>>> facing right, sculpted in moody cool blue rain shadow with deep cheek shadows and faint warm glint on crimson lips

- **6–8.2s**　　Raindrops slide past her cheek as she blinks calmly, chin dipping, replying in warm grounded medium-low Korean: "넌 내가 버리고 온 그림자일 뿐이야."

- **8.2–10s**　　Instant her last word lands, blazing orange-gold fire erupts upward from both black sleeves—violently relighting her face, eyes, and rain from cool blue shadow into hot amber chiaroscuro from below; camera snaps into a tense dolly zoom pulling wider as she drops into a coiled low crouch frame-left, raindrops sizzling into white steam around her fists.
END: Black-clad woman crouched frame-left, fists blazing orange-gold against deep night shadow. Hard cut

- **10–16s**　跟拍 / 环绕　— LOW DUTCH TRACK TO CRASH ZOOM, FIRE VS SLASH. THIRD PERSON.
CAMERA: 24mm 2.5m low with subtle Dutch tilt behind wet dark foreground pillar frame-left; tracks right following fire ribbons, then violent crash zoom into mid-air clash at 13.2s with barrel lens-bend pulse on impact.
FIRST FRAME: Heavy rain pours across <<<image_3>>>'s dark flooded floor. Frame-left, <<<image_1>>> stomps her boot into water, blasting a backlit splash as a blazing rotating gold geometric rune circle flares across wet slate beneath her, casting intense upward amber light onto her face and sleeves. Frame-right, <<<image_2>>> waits in dark cool-rimmed silhouette with six spheres

- **10–13s**　甩动 / 环绕　Rising out of the gold rune circle, she whips both sleeves forward right, launching two roaring ribbons of orange-gold ink-fire across the dark courtyard, lighting rain and eaves in stark amber and boiling puddles into steam

- **13–16s**　　Out of deep shadow frame-right, the white-clad woman sweeps her right arm diagonally, unleashing a pitch-black erasing slash with crimson edge; at 13.2s camera crash-zooms with barrel lens-bend as the slash swallows light and wipes orange ribbons into dark ash, plunging center back into stark shadow.
END: Ribbons erased at center in embers; black-clad woman springs forward from frame-left. Hard cut

- **16–23s**　甩动 / 手持 / 环绕　— WHIP PANS TO 180-DEGREE FROZEN-TIME ORBIT, SHATTER. THIRD PERSON.
CAMERA: 35mm handheld 2m at chest height strictly on camera side of 180-degree axis; rapid whip pans with rolling-shutter skew track strikes 16.0–19.0s, then lock into a fast 180-degree frozen-time parallax orbit 19.0–23.0s returning to exact same side axis.
FIRST FRAME: Heavy rain streaks across <<<image_3>>>'s dark courtyard. Frame-left, <<<image_1>>> spins mid-air throwing a roundhouse kick right, blazing embers lighting wet fishnets and boot against dark stone; frame-right, <<<image_2>>> raises her forearm as a translucent ice-white hex barrier snaps open, throwing stark cold white light onto her pale face

- **16–19s**　　Holding a coiled mid-air pose briefly before exploding through, her boot slams dead-center into the hex barrier, shattering it radially into glittering shards in four frames while sparks and white fragments explode into dark rain. Keeping black-clad woman strictly frame-left and white-clad woman strictly frame-right, both plant boots in water and hurl simultaneous right punches toward center

- **19–23s**　环绕　One centimeter before knuckles meet, time freezes hard as camera sweeps a rapid 180-degree parallax orbit around them: backlit raindrops, orange embers, and hex shards hang suspended in pitch-dark air; water beneath their boots freezes in a rim-lit circular depression while ponytail, sleeves, loose hair, and burnt-orange ribbon billow mid-air.
END: Orbit returns to original axis—black-clad woman strictly frame-left, white-clad woman strictly frame-right, fists frozen one centimeter apart. Hard cut

- **23–31s**　低机位 / 跟拍 / 甩动 / 后退　— TRACK TO 14MM LOW-ANGLE LOOM, FOX GUARDIAN. THIRD PERSON.
CAMERA: 50mm 3.5m low tracking <<<image_2>>>'s backward slide 23.0–26.5s, then whipping left and crashing down to 0.7m in front of <<<image_1>>> on 14mm ultra-wide angled steeply upward 26.5–31.0s for massive foreshortening.
FIRST FRAME: Time snaps back in <<<image_3>>>'s dark rainy courtyard. Fist-shock blasts <<<image_2>>> backward across frame-right, white boots kicking backlit spray while <<<image_1>>> skids onto frame-left

- **23–26.5s**　　Halting frame-right in cold rim light, the white-clad woman snaps palms forward; five razor-thin white-and-black piercing beams fire rapidly from her six spheres toward frame-left, paired with dark gravity ripples pushing water outward in dry dark rings

- **26.5–29s**　远景 / 甩动　Camera whips left and drops low to 14mm extreme wide looking straight up past the black-clad woman's huge foreground hand deflecting beams in blinding sparks. Behind her shoulders, a colossal 4-meter translucent orange-gold spectral guardian aura shaped into nine sweeping luminous fox tails rises into the pitch-black sky, transforming the courtyard from cold shadow into blazing amber chiaroscuro while puddles around her boots boil into glowing steam

- **29–31s**　　Framed low against towering translucent orange-gold fox tails blazing behind her dark silhouette, she locks eyes right and speaks sharply in grounded medium-low Korean: "깨끗이 태워줄게."
END: Black-clad woman rooted frame-left with towering translucent orange-gold nine-tailed fox aura blazing against pitch-black sky. Hard cut

- **31–39s**　俯视线索　— FRAMED WIDE ACTION, X-CLASH COLLISION. THIRD PERSON.
CAMERA: 24mm 9m back at waist height framed by dark dripping curved eaves in upper foreground corners, holding both fighters and Seoul lights behind balustrade; jolts violently with damped horizontal impact shake along blast vector at 34.0s, then pulls back 2m as double shockwave sweeps past lens.
FIRST FRAME: Heavy rain pours across <<<image_3>>>'s dark flooded courtyard. Frame-left, <<<image_1>>> stands silhouetted inside her blazing translucent orange-gold nine-tailed fox aura, arms thrust forward; frame-right, <<<image_2>>> floats half a meter above wet slate surrounded by six matte-black spheres aligned in a tight ring ahead of her chest

- **31–34s**　　Both fire simultaneously across dark arena: a wide beam of roaring orange-gold fire and sparks erupts from the fox aura right, colliding dead-center against a jet-black and stark-white void beam fired from the six spheres, casting fierce split orange-vs-cold-white chiaroscuro across wet stone and eaves

- **34–36.5s**　　At dead-center intersection, beams lock into a blinding X-flare—a razor-sharp two-frame graphic impact flash in pure blazing orange and pitch black hits the frame, detonating into a massive double concentric shockwave refraction ring as camera shudders with damped impact shake. The shockwave blows all rain and water outward in a backlit circular spray curtain, exposing bone-dry dark slate across center while tearing the burnt-orange ribbon loose from the white-clad jacket

- **36.5–39s**　环绕　The orange-gold beam overwhelms and consumes the dark void beam, sweeping across frame-right in blinding firelight and billowing dark smoke engulfing the white-clad silhouette.
END: Dark smoke and gold sparks fill frame-right; bone-dry dark slate circle across center; black-clad woman silhouetted frame-left as aura fades. Hard cut

- **39–45s**　环绕　— STABILIZED 50MM CHIAROSCURO PUSH-IN, ASHES. THIRD PERSON.
CAMERA: 50mm stabilized 4.5m from center at chest height framed past dark wet edge of foreground pillar frame-left, gliding slowly forward 1m toward <<<image_1>>> and floor ahead; zero shake.
FIRST FRAME: Deep theatrical night shadow returns to <<<image_3>>>'s rooftop; wide bone-dry circle of dark slate sits center surrounded by wet stone where gentle rain returns around outer eaves. Soft drifting gold embers rise against pitch-dark sky and blurred Seoul lights. <<<image_1>>> stands alone center-left facing right, normal human ears visible under ponytail, profile sculpted by cool blue skyline rim light as faint amber glow fades from sleeves. White-clad woman is gone

- **39–42s**　　Camera glides forward past dark foreground pillar as last wisps dissolve into drifting gold embers; on dark dry slate lower frame-right lies only the untied burnt-orange ribbon from the white-clad jacket, edges glowing warm orange in the dark

- **42–45s**　环绕　She looks down calmly at the ribbon on dry dark stone, face half-shadowed and composed with lips closed, as the ribbon crumbles slowly into fine glowing gold ash lifted upward by night breeze while gentle rain patters on dark eaves.
END: Backlit black-clad woman composed inside dark dry circle; drifting gold ash frame-right; deep rainy Seoul night behind balustrade.
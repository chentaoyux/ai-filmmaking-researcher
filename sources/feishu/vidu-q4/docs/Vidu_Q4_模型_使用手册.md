---
title: "Vidu Q4 模型 - 使用手册"
source_url: "https://shengshu.feishu.cn/wiki/RcAEww7oxiQTVbkbW89cuRxcnWc"
updated_at: "2026-11-18T03:22:41Z"
synced_at: "2026-12-25T02:50:40+11:00"
embedded_bitables: 12
---

# Vidu Q4 模型 - 使用手册

> 📢 **Vidu Q4 预览版全新模型上线，能力全面升级**
> - 模型功能体验
> - 国内版：https://www.vidu.cn/home/recommend
> - 海外版：https://www.vidu.com/home/recommend
> - API平台
> - 国内版：[https://platform.vidu.cn/](https://platform.vidu.cn/docs/api-reference/video-models/vidu-q4-preview/image-to-video)
> - 海外版：[https://platform.vidu.com/](https://platform.vidu.com/docs/api-reference/video-models/vidu-q4-preview/image-to-video)

# 一、Vidu Q4 模型升级概览

> 🐎 **升级概述：**
> 本次 Q4 升级围绕「基础能力」与「高阶能力」两条主线展开，覆盖从单图生视频到多图、多音频参考生视频的完整创作链路。

<table><colgroup><col/><col/></colgroup><thead><tr><th vertical-align="top"><b>升级方向</b></th><th vertical-align="top"><b>升级说明</b></th></tr></thead><tbody><tr><td vertical-align="top"><b>基础能力提升</b></td><td vertical-align="top"><ul><li>人物演技精湛，声情并茂，情绪自然</li><li>语义理解与指令遵循全面升级</li><li>动态更稳定，打斗与运动效果更出色</li><li>美学升级，光影效果更自然</li><li>媲美 CG 的影视级宏大叙事，效果震撼真实</li></ul></td></tr><tr><td vertical-align="top"><b>高阶能力进化</b></td><td vertical-align="top"><ul><li>大师级镜头调度：支持多种运镜方式，镜头运动流畅稳定</li><li>超高清画质升级：新增 2K、4K 分辨率，业内最高 10-bit 色深，色彩丰富</li><li>更丰富的参考能力：最多 15 张参考图，支持 0~3 个音频参考</li></ul></td></tr></tbody></table>



# 二、两大核心模型功能

> 🐎 **模型功能概述：**
> 本次重点上线两个功能：**图生视频** 与 **参考生视频**。
> 前者适合「一张图让它动起来」的轻量化创作，后者适合「带人物、带风格、带声音」的定制化创作。

## 1.  图生视频

#### **功能说明：**

- 用户上传一张图片，输入画面运动与镜头描述，模型即可让静态画面自然动起来，生成一段 3\~16 秒的视频。输出比例继承上传图片的原始比例，无需二次裁切。

#### **适用人群：**

- 已有一张满意的静态图（插画、角色图、风景图、产品图），希望快速让画面「活」起来的创作者用户。

#### **操作路径：**

1. 进入 产品工作台，选择「图生视频」功能
2. 上传一张参考图片
3. 输入画面运动 / 镜头 / 风格描述（提示词）
4. 选择视频参数

   1. 宽高比：继承输入图片比例自动输出对应比例视频
   2. 分辨率：720P / 1080P / 2K / 4K
   3. 时长：3-16s
5. 点击创作-->在线预览并导出

#### **图生模型体验入口**

- [Vidu Q4 图生模型体验 点击直达--》](https://www.vidu.cn/create/img2video)

![图片展示的是Vidu Q4图生视频功能界面。左侧为操作区域，有“参考考生视频”“图生视频”“文生视频”选项卡，当前选中“图生视频”。下方有上传图片、输入画面运动/镜头/风格描述、选择视频参数等操作步骤。右侧是视频预览区域，显示“进行中”状态，下方有“继续创作”“重新编辑”“已校核”等按钮，还标注了“Vidu AI生成”。该图与文档中介绍Vidu Q4图生视频操作路径的内容相关，直观呈现了操作界面。](https://feishu.cn/file/IrfVbFasToMFrAxd0uwcXmuNn1W)



## 2. 参考生视频

#### **功能说明：**

- 用户上传 1\~15 张参考图，可搭配 0\~3 个参考音频，模型在参考素材的人物形象、风格、声音基础上生成视频。适合需要保持角色一致性、多镜头叙事、配音对口型的创作场景。

#### **适用人群：**

- 做短剧、MV、广告、数字人视频，需要固定角色形象、复用特定画风或配音素材的专业创作者。

#### **操作路径：**

1. 进入 产品工作台，选择「参考生视频」功能
2. 上传 1\~15 张参考图（角色、场景、风格等）
3. 可选：上传 0\~3 个参考音频（用于音色 / 口型 参考）

   - 注：当前版本音频支持3-16s音频上传，仅支持普通话参考，暂不支持方言参考
4. 输入提示词
5. 选择视频参数

   1. 宽高比：16:9 / 9:16 / 1:1 / 4:3 / 3:4
   2. 分辨率：720P / 1080P / 2K / 4K
   3. 时长：1-16s
6. 点击创作-->在线预览并导出

#### **参考生模型体验入口**

- [Vidu Q4 参考生模型体验 点击直达--》](https://www.vidu.cn/create/character2video)

![图片展示的是Vidu Q4参考生视频创作界面。左侧为功能选择区域，有参考生视频、图生视频、文生视频选项，当前选中“参考生视频”。下方有上传图片、主体、音频等操作区域，以及模型选择下拉框，显示“Vidu Q4 预览版”。右侧是视频预览区域，显示一只猫在河边的场景，下方有继续创作、重新编辑、投稿等操作按钮。该图片与文档中“参考生视频”功能操作路径说明相关，直观呈现了操作界面及部分功能选项。](https://feishu.cn/file/J5PybcRvRoNAeyxOF6mcJMxqnSd)



# 三、产品亮点详解

> 以下为 Q4 模型的七大核心产品亮点，每项均从"能力升级"对应到"用户可感知的价值"。

| 亮点 | 亮点说明 |
|-|-|
| **重塑真实光影，提升视觉美学** | 光影自然真实，层次细腻丰富，强化画面空间感与氛围感，整体真实感显著提升。 |
| **超高清画质升级** | 支持最高 4K 与 10-bit 色深输出，细节更清晰、色彩更丰富，达影视专业级叙事清晰度。 |
| **大师级镜头调度** | 支持多种运镜方式，长视频运镜切镜逻辑更丝滑，镜头运动接近真实拍摄，稳定呈现导演意图。 |
| **语义理解与指令遵循全面升级** | 准确理解复杂指令，复杂多场景镜头调度也能精准遵循人物、动作、场景与镜头要求。 |
| **大动态效果稳定** | 群体动态稳定，大幅度动作支持度高，奔跑、舞蹈、打斗、转身、甩头、追逐等不崩坏。 |
| **媲美 CG 的宏大场景叙事** | 电影级叙事能力，稳定呈现恢弘场景与复杂世界观，灵活调度景别与机位，让宏大画面服务剧情。 |
| **声情并茂，精湛演技** | 人物演绎真实有张力，台词、语气、表情与动作自然协同，情绪饱满、层层递进。 |

##  重塑真实光影，提升视觉美学

> 🔆 整体画面真实感显著提升，从宏观打光到微观光影，视觉美学全面升级；

<bitable table-id="tblCHjJdCH5ZGwvx" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

## 超高清画质升级，支持最高 4K 与 10-bit 色深

> 🎨 清晰度色深双重升级，色彩过渡更加平滑，画质达到影视专业级叙事清晰度标准，极大提升成片品质；

<bitable table-id="tblyoEGpwCvKfmaE" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

## 大师级镜头调度，切镜稳定，运镜自如

> 🎬 长视频的运镜切镜逻辑更丝滑，镜头运动接近真实拍摄；

<bitable table-id="tblZx4E86nWQTVko" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

## 语义理解全面升级，精准遵循创作指令

> 🪩 强大的语义理解与镜头控制能力，复杂多场景镜头调度也能精准遵循；

<bitable table-id="tbl6i612EEUDzx7g" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

## 大动态效果稳定

> 🏃 群体动态更稳定、大幅度动作支持度高，转身、甩头、追逐等复杂动作不崩坏；

<bitable table-id="tblH3X4SdaohGtND" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

## 媲美CG的宏大场景叙事

> 🎥 电影级叙事能力，宏大场景下通过灵活调度景别和机位，提升视频的叙事效果；

<bitable table-id="tblKENuBpqotQ6gO" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

## 声情并茂，精湛演技

> 🎭 人物演绎更真实有张力，情绪饱满、层层递进，呈现复杂、有层次的表演；

<bitable table-id="tblyoidieZXR8nBc" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

# 四、适配场景 &  Case 展示

> 以下为四大核心应用场景，按"客户痛点 → 产品能力 → 可交付成果"组织

## **AI 短剧：让每一帧有质感，让每一幕讲故事**

- 更强的音画升级：多人对话台词准确率提升明显，口型同步精度再升级
- 适应做剧多场景：文戏、舞戏、特效、空镜、大场面表现优异
- 切镜稳定性增强：多机位、多切镜的人物站位更稳定
- 表演细腻度提升：人物微表情、情绪更丰富
- 画面美学升级：亮度色彩更美，光影更高级，10-bit 色深，影视级质感

<bitable table-id="tblXhEDtX2slnsef" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

## **广告营销：释放创意想象，重塑广告生产**

- 运镜更丝滑：推拉摇移更自然，切镜更流畅
- 广告美学：镜头美学持续升级，打造符合品牌调性的视觉体验
- 一致性更强：全面还原产品外观、logo、细节等设计巧思
- 文字渲染优化：文字清晰无乱码，支持多语种，便于本地化营销
- 创意理解与规划：可根据灵感自主规划多样化视觉创意方案
- 出色的指令遵循：秒级时间线控制，无限提示词，每帧可控

<bitable table-id="tbl2rK8B3N2hSZxO" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

## **社交互动（AI 特效）：激发个性创意，赋能多元玩法**

- 场景玩法丰富：支持舞蹈、直播、MV、变身特效、个人短片等
- 人物一致性好：深度还原输入形象，神形兼备
- 灵活自定义特效：指令遵循好，可基于提示词封装稳定特效
- 业内最快生成速度：减少等待时间
- 多种艺术风格：像素风、黏土风、Y2K 千禧风、游戏 CG、二次元、真人等

<bitable table-id="tblABwscFNTC1ndf" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

## **影视创作：电影级质感，专业级表达**

- 画质大幅提升：新增 2K & 4K，达影视专业级叙事清晰度标准
- 大动态表达更优：大场面特效表现更优
- 一致性增强：角色形象一致性更优，角色始终如一
- 人物演绎自然、更具表演张力：凭自然语言呈现有层次的表演
- 光影与肤质更真实：符合物理规律，肤质纹理自然细腻
- 业内最高水准 10-bit 色深：支持有效调色工作流

<bitable table-id="tbl4lYvUvfpYYFZn" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

## 动漫漫画：雕琢二次元分镜，演绎幻想故事

- **更强的动漫画面表现力**：人物造型、线稿质感、色彩氛围和漫画分镜感更突出。
- **适配动漫漫画创作场景**：支持角色设定、剧情分镜、漫画页生成、漫改等创作。
- **分镜叙事感增强**：镜头节奏清晰，人物情绪、画面衔接和场景表达更自然。
- **画面风格更统一**：角色外观、场景色调、线条质感保持稳定，提升成片一致性。

<bitable table-id="tblmXs82zfnOuUrZ" token="CAHnb8Heka1eqXs5yg8chFSsnph"></bitable>

# 五、模型功能详细参数

> 以下为Q4模型的核心能力与应用参数

<table><colgroup><col/><col/></colgroup><thead><tr><th vertical-align="top">参数维度</th><th vertical-align="top">说明</th></tr></thead><tbody><tr><td vertical-align="top"><b>模型功能</b></td><td vertical-align="top"><ul><li>图生视频</li><li>参考生视频</li></ul></td></tr><tr><td><b>图片输入</b></td><td><ul><li>图生视频：支持单图生视频</li><li>参考生视频：支持1-15张图输入</li></ul></td></tr><tr><td><b>音频输入与音色参考</b></td><td><ul><li>图生视频：支持提示词输入对话文本，一键生成对应文本音频，输出完整视频人物对口型</li><li>参考生视频：支持0-3个音频输入，用于人物音色参考生成</li></ul></td></tr><tr><td><b>提示词输入限制</b></td><td>最多支持8K字符输入</td></tr><tr><td vertical-align="top"><b>宽高比</b></td><td vertical-align="top"><ul><li>图生视频：继承输入图片的比例，自动输出对应比例视频</li><li>参考书视频：支持比例16:9 / 9:16 / 1:1 / 4:3 / 3:4</li></ul></td></tr><tr><td vertical-align="top"><b>输出时长</b></td><td vertical-align="top"><ul><li>图生视频：3～16 秒之间的任意整数秒</li><li>参考生视频：1～16 秒之间的任意整数秒</li></ul></td></tr><tr><td vertical-align="top"><b>分辨率</b></td><td vertical-align="top">540P / 720P / 1080P / 2K / 4K</td></tr><tr><td vertical-align="top"><b>色深</b></td><td vertical-align="top">10-bit，色彩过渡平滑，支持有效调色工作流</td></tr><tr><td vertical-align="top"><b>帧率</b></td><td vertical-align="top">24FPS</td></tr><tr><td vertical-align="top"><b>编码格式</b></td><td vertical-align="top">H264；H265</td></tr><tr><td vertical-align="top"><b>输出格式</b></td><td vertical-align="top">MP4 （API支持MP4 / Mov / Base64）</td></tr></tbody></table>



# 六、常见问题

- **Vidu Q4 支持哪些视频生成能力？**

  - **Vidu Q4**目前支持图生视频和参考生视频。图生视频可根据图片和文字描述生成视频；参考生视频可结合多张参考图片和音频生成视频。
- **图生视频和参考生视频有什么区别？**

  - 图生视频以单张图片为基础，通过文字描述生成动态视频；参考生视频支持 1–15 张参考图片和 0–3 个参考音频，用于保持主体和声音参考的一致性。
- **单次最多可以生成多长的视频？**

  - 单次最长可生成16 秒的视频
- **Vidu Q4 适合哪些创作场景？**

  - 适合 AI 短剧、广告营销、社交互动、影视创作、动漫漫画等场景。

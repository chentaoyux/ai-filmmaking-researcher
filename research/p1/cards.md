# P1 · 20 张研究卡片

纸面研究：来源为已归档公开资料，作者报告与本研究拟验证假设分离；未新增生成、未亲自逐帧观察样片。现时模型能力须另行核对。

## RC-001 · 动作有因果、结尾有回扣
主题：镜头调度 · 状态：待实验
来源：[Kling 4.5 For Animation](https://higgsfield.ai/@higgsfield.studio/blogs/kling-4-5-for-animation) · [已归档版本](../../library/8d024b5a726a/2026-12-21T021650+0800-1e1dcdf041/article.md) · 正文块 51, 52, 53, 54, 55 · 提示词卡 10
- 作者报告：官方案例用同一前景道具连接开场和收束，并指出快速夺物与水面存在瑕疵。
- 拟验证方法：用开场地标做方位锚；接触、反作用、介质反馈顺序明确；高潮后留结果画面。
- 边界：提示词45秒是设计时间；不能把作者点评等同亲测。
- 原创对照：原创木偶把坠落木块接住后放回桌面，A仅写接住，B明确手先触、木块停、手臂下沉。
- 通过条件：静音时接触前后顺序可辨，木块不悬空，首尾桌角一致。
- 迁移目标：cinema-masterpiece-director / cinedance

## RC-002 · 多格参考与长镜头场次打包
主题：参考资产 · 状态：待实验
来源：[ITOKIRI: Every Final Prompt Behind Our Kling 4.5 Anime](https://higgsfield.ai/@adilinthewildtempo/blogs/itokiri-every-final-prompt-behind-our-kling-4-5-anime) · [已归档版本](../../library/d6c1fc74e560/2026-12-21T023026+0800-74dbe3eed9/article.md) · 正文块 2, 3, 5, 6, 7, 8, 9, 10, 11, 16, 22 · 提示词卡 1, 2
- 作者报告：作者将人物、地点、多角度压入一张开场板，按场次编排并把开场板从成片剪掉；后期另加音乐。
- 拟验证方法：将高关联动作合成一个生成单元；先做编号图板、明确板内角色与实际镜头的绑定，再规划剪辑余量。
- 边界：开场板可能入片；素材数量、模式互斥与时长是作者当时平台约束，当前须复核。
- 原创对照：原创信使进入茶屋，A单张干净场景图，B同一主体的参考板（仅在平台实际支持时）。
- 通过条件：画面无意外格线，人物衣饰和出入口方位保持；真实成片时间与设计时间分开记。
- 迁移目标：cinematic-storyboard / cinedance

## RC-003 · 减少动作过载而非堆叠形容词
主题：节奏与动作 · 状态：待实验
来源：[Is Kling 4.5 The Best Model For Anime? 8 Text-to-Video Tests With Every Prompt](https://higgsfield.ai/@dyyhoangaiker/blogs/is-kling-4-5-the-best-model-for-anime-8-text-to-video-tests-with-every-prompt) · [已归档版本](../../library/8a415f398b5e/2026-12-21T023119+0800-5bb4c0b8d0/article.md) · 正文块 3, 5, 6, 9, 76, 81, 82, 83, 84 · 提示词卡 2
- 作者报告：作者以纯文本测试多个动漫题材，早期镜头慢、末镜拉远；提出改动动作密度、照明与末镜节奏。
- 拟验证方法：每拍只安排一个主要动作与一个可见反作用，并在终点预留可读时间。
- 边界：同时改变动作、时长、照明无法证明哪一个因素有效；成本数字为历史样本。
- 原创对照：原创纸飞机穿过三个纸环；同样5秒，A每段多任务，B每段单任务。
- 通过条件：观众看得清穿过几个环及方向，末尾飞机停在明确位置。
- 迁移目标：cinedance / ai-vfx-prompter

## RC-004 · 道具身份锁与接触修复
主题：连续性 · 状态：待实验
来源：[How I fixed a train that changed between two Kling 4.5 shots](https://higgsfield.ai/@imsemoo294/blogs/the-last-stitch-kling-4-5-train-continuity) · [已归档版本](../../library/5a446f579505/2026-12-21T023352+0800-52adbf4edc/article.md) · 正文块 2, 4, 6, 7, 10, 11, 12, 15, 16, 17 · 提示词卡 无标准卡
- 作者报告：作者指出开头与远景火车车型变化；两段车厢数量描述矛盾，最后用固定车身间距及合成修复。
- 拟验证方法：跨镜道具建立不可变清单：结构数量、材质、主色、关键接触基准线，单独记录允许变化。
- 边界：车轮悬空和道具漂移不等同所有纹理差异；后期合成结果不能当模型直出。
- 原创对照：原创红色玩具车通过纸桥，A各镜自由描述，B沿用同一车型清单。
- 通过条件：两镜车轮数量、轴距、车头标识和桥面接触一致。
- 迁移目标：character assets / cinedance

## RC-005 · 交接道具的前中后状态
主题：场面调度 · 状态：待实验
来源：[Blocking Continuity for Realistic AI Video](https://higgsfield.ai/@skyzords/blogs/blocking-continuity-for-realistic-ai-video) · [已归档版本](../../library/718ea8df3f6b/2026-12-21T023502+0800-7a7988274a/article.md) · 正文块 1, 3, 4, 6, 7, 8, 13, 20, 23, 24, 25 · 提示词卡 无标准卡
- 作者报告：作者用双人交钥匙场景解释轴线、桌面光带地标、承接动作和眼神时机。
- 拟验证方法：在交接镜头表标记物体所有权、手指是否接触、落点、两个视线方向；切点重叠未完成动作。
- 边界：文章是作者讲解；未亲自审片，不将举例当已验证性能。
- 原创对照：原创银铃交接：定机位、相同角色；A不锁交接状态，B明确放手前后及落点。
- 通过条件：银铃无瞬移，释放前始终在手，接收者视线与落点一致。
- 迁移目标：cinedance / acting

## RC-006 · 出画后物理状态继续演化
主题：物理时间 · 状态：待实验
来源：[How I Preserved Temporal Continuity Beyond the Frame Using Only a Prompt](https://higgsfield.ai/@abdullahw/blogs/how-i-preserved-temporal-continuity-beyond-the-frame-using-only-a-prompt) · [已归档版本](../../library/e2648f7446e7/2026-12-21T023417+0800-154575cdd3/article.md) · 正文块 13, 15, 16, 22, 23, 24, 30, 31, 32, 39, 41, 42, 43, 45, 46, 47, 48, 49, 52, 53, 54, 55, 56, 60, 63 · 提示词卡 无标准卡
- 作者报告：作者用钟表离开视野再返回的测试，报告初始1/16、改版7/8满足自定误差；计入其他指针则6/8。
- 拟验证方法：用可测量的物体作为时间见证，测实际视频帧间隔与状态差，不强行指定返回时的答案。
- 边界：此为作者小样本、自定标准且多项提示同时变化；不是模型通用成功率。
- 原创对照：原创玻璃量杯匀速注液，镜头移开后返回；A不写流速，B仅加恒定流速约束。
- 通过条件：前后水位差方向正确且误差在预注册容差内，水杯与水龙头未变形。
- 迁移目标：cinedance / ai-vfx-prompter

## RC-007 · 两个距离的身份识别锚
主题：角色一致性 · 状态：待实验
来源：[Keeping One Face Consistent from Portrait to Motion](https://higgsfield.ai/@dreamfield/blogs/keeping-one-face-consistent-from-portrait-to-motion) · [已归档版本](../../library/081f15bf7761/2026-12-21T023232+0800-4a4941e3ee/article.md) · 正文块 1, 5, 6, 10, 16, 17 · 提示词卡 无标准卡
- 作者报告：作者分别用面部局部特征和远景服装色块识别人物；在眼神抬起前中后检查，区分光影遮蔽与身份变化。
- 拟验证方法：角色卡至少含近景结构锚和远景轮廓锚，评价同尺度的画面。
- 边界：单一肤色标志受照明影响，不能单凭颜色判脸变了。
- 原创对照：原创成年陶工，A普通描述，B增加眼距/发际轮廓和腰带位置双距离锚。
- 通过条件：首中末在相近人脸尺度对比；特征形状一致，只允许光照变化。
- 迁移目标：character-creation-studio / acting

## RC-008 · 主参考到多机位的摄影连续性
主题：图像资产 · 状态：待实验
来源：[One Image, 9 Cinematic Shots: How I Maintained Character Consistency with Nano Banana](https://higgsfield.ai/@mgurayd34/blogs/one-image-9-cinematic-shots-how-i-maintained-character-consistency-with-nano-banana) · [已归档版本](../../library/78a54e265115/2026-12-21T023105+0800-de3e73d444/article.md) · 正文块 2, 6, 12, 14, 15, 23, 28, 50, 96, 104 · 提示词卡 1, 2, 4, 8
- 作者报告：作者基于一个主参考制作九种电影机位图；归档提示词包括全景、中近景、反打等。
- 拟验证方法：以主参考确定身份、服装、空间光色；机位变动用明确摄像机位置而非改场景。
- 边界：这是静帧工作流；不证明生成视频时的持续运动一致。
- 原创对照：原创咖啡馆修钟师，单一主参考生成45度中景和同轴反打；测试是否保留窗和钟的相对位置。
- 通过条件：同一人、袖口、窗光方向、时钟墙面一致；不同构图不凭裁切冒充换机位。
- 迁移目标：lira / cinematic-storyboard

## RC-009 · 独立空场景板与落脚区
主题：资产与空间 · 状态：待实验
来源：[How I built a 26-second magical-realism short from references, not luck: the Blue Hour Candy Machine pipeline](https://higgsfield.ai/@aestivex/blogs/how-i-built-a-26-second-magical-realism-short-from-references-not-luck-the-blue-hour-candy-machine-pipeline) · [已归档版本](../../library/a4f11c686506/2026-12-21T023430+0800-0ff55e66a0/article.md) · 正文块 4 · 提示词卡 无标准卡
- 作者报告：作者先锁两张脸、再做角色板与空街道板，通过单一售货机和预留表演区稳定画面，最终关键事件给足时间；自述用26秒草稿。
- 拟验证方法：确定单一主道具、角色站位区与光源，分开改人物和空间，最后组合镜头。
- 边界：未取得结构化提示词卡，模型和时长来自作者正文。
- 原创对照：原创路灯下邮筒，A人物场景同时出图，B先空场验证再绑定人物。
- 通过条件：角色足底与路面接触，邮筒无复制，前后镜头路灯位置可追踪。
- 迁移目标：character-creation-studio / lira

## RC-010 · 缩放和真实 dolly 的视差区分
主题：摄影光学 · 状态：待实验
来源：[Did the Camera Move? Two HappyWan Tests with One Chair](https://higgsfield.ai/@dreamfield/blogs/did-the-camera-move-two-happywan-tests-with-one-chair) · [已归档版本](../../library/b6ace013b6bb/2026-12-21T023310+0800-dcc45e73e6/article.md) · 正文块 1, 2, 6, 7, 8, 12, 13, 15, 17 · 提示词卡 无标准卡
- 作者报告：作者以椅腿的遮挡关系、灯具与人物重叠核对镜头是否真移动，而非仅变焦，提出匹配最终脸大小的两版测试。
- 拟验证方法：在镜头中加入一前一后稳定参照，用遮挡变化和视差验收。
- 边界：景物独立移动也会改变重叠；固定人物与背景，不只靠脸变大。
- 原创对照：原创工作台前铜摆件，后方白墙圆钟；A固定机位变焦，B固定镜头前推。
- 通过条件：终帧主体规模相当；B近物相对远物位置变化，A基本不变。
- 迁移目标：cinedance / learn-ai-cinema

## RC-011 · 一张参考一个职责
主题：角色与地理 · 状态：待实验
来源：[Two Faces, One Valley: Building a Five-Second Scene in HappyWan](https://higgsfield.ai/@dreamfield/blogs/two-faces-one-valley-building-a-five-second-scene-in-happywan) · [已归档版本](../../library/8ed99d9f1c4a/2026-12-21T023659+0800-4bbd14919e/article.md) · 正文块 3, 9, 14, 15, 19, 24, 25 · 提示词卡 无标准卡
- 作者报告：作者用两张不同人物板、空谷地图与动作参考分别锁角色、衣物、地理和节奏；光从右侧、岩石作为方向验证。
- 拟验证方法：参考输入按身份、场景、光源等职责分开，声明不借用无关内容；用地标识别镜头翻转。
- 边界：原案例使用许可范围内的动作参考视频；本项目实验不使用原视频，改用原创时间表或自制预演。
- 原创对照：原创两名成年徒步者擦肩，A通用多图混合说明，B分别指定图片职责。
- 通过条件：反差服装、眼距、左右岩石与阴影方向保持。
- 迁移目标：character-creation-studio / cinedance

## RC-012 · 把大场面拆成可补拍的 Pass
主题：制作组织 · 状态：待实验
来源：[AI Animation Tutorial: Full Scene Breakdown](https://higgsfield.ai/@higgsfield.studio/blogs/ai-animation-tutorial-full-scene-breakdown) · [已归档版本](../../library/49d1c1e8bed3/2026-12-21T023330+0800-2ffefd868b/article.md) · 正文块 1, 2, 7, 8, 11, 90, 101, 111, 122, 132, 141, 142, 144 · 提示词卡 10, 11, 12, 13, 14
- 作者报告：官方教程将远景大尺度动作分为开场、摄影、主动作、脱困、结束等生成单元，最后剪辑合成。
- 拟验证方法：先做完整几何和运动底座，复杂光效和接触可分单元补拍；挑选通过验收的片段。
- 边界：作者关于4K/10bit的陈述不能替代实际文件色深与分辨率检查，输出并非一次直出。
- 原创对照：原创雾海纸船：先做航线底片，再独立雾光段与停船段。
- 通过条件：场景地标与船体比例跨段一致，并记录实际输出宽高/色深，不凭标签认定。
- 迁移目标：cinema-masterpiece-director / ai-vfx-prompter

## RC-013 · 先草稿再精渲的预算分层
主题：成本与迭代 · 状态：待实验
来源：[How to Save AI Credits on Animation](https://higgsfield.ai/@higgsfield.studio/blogs/how-to-save-ai-credits-on-animation) · [已归档版本](../../library/bc2214f82d26/2026-12-21T023359+0800-fc0c5a907a/article.md) · 正文块 2, 5, 94, 103, 120, 130, 133, 146, 148 · 提示词卡 10, 11, 12, 13
- 作者报告：官方教程报告在特定项目比较草稿、预演、最终输出与另一模型，逐次修改问题；草稿验收后才精渲。
- 拟验证方法：为每次生成记录模型、档位、花费、失败原因和取舍；优先用低成本验证运动结构。
- 边界：历史积分不能当当前报价；比较需固定场景、时长、质量目标，不能承诺节省比例。
- 原创对照：原创自行车慢转弯：固定同一场景与动作，先最低可用草稿筛动作，再单独核对高档重生成。
- 通过条件：记录实际单价、可用帧秒数及失败次数；质量与成本均按实测报告。
- 迁移目标：cinema-masterpiece-director / learn-ai-cinema

## RC-014 · 用原创低模预演定义镜头路径
主题：摄影预演 · 状态：待实验
来源：[GPT Astra 6.3 + Blender Is The Best Way To Make AI Videos (Full Tutorial)](https://higgsfield.ai/@adilinthewildtempo/blogs/gpt-astra-6-3-blender-is-the-best-way-to-make-ai-videos-full-tutorial) · [已归档版本](../../library/1834026b13ad/2026-12-21T023307+0800-a0abc723b0/article.md) · 正文块 1, 15, 16, 18, 19, 20 · 提示词卡 1, 2
- 作者报告：作者用 Blender 七种粗动画引导 Happy Wan 镜头，其中环绕例以柱子和门遮挡切换。
- 拟验证方法：必要时自建简易空间与关键帧路径，只把预演用于轨迹、节奏，不传递外观。
- 边界：原文展示用到动作预演，不是仅凭文字的证据；需验证平台是否接受此输入，原创预演与参考视频严格区分。
- 原创对照：原创三根柱子围绕旋转花瓶；画俯视轨迹图，先文字测试，若需才自制低模路径。
- 通过条件：环绕方向不反转，遮挡前后主体位置连续；记录何时是真切镜。
- 迁移目标：cinedance / cinematic-storyboard

## RC-015 · 身份母版与统一产品家族
主题：角色与分场 · 状态：待实验
来源：[CORRE: How I Made a 1-Minute AI Commercial with Seedance 2.6 (Full Breakdown + Every Prompt)](https://higgsfield.ai/@brunobenetti/blogs/corre-ai-commercial-seedance-2-6-every-prompt) · [已归档版本](../../library/967dc1297dfa/2026-12-21T023700+0800-3b15668337/article.md) · 正文块 1, 2, 7, 10, 11, 112, 113 · 提示词卡 19, 20, 21, 22
- 作者报告：作者以一个人物母板衍生多套服装，同产品设计族、空场景板与短草稿；分两段生成并后期拼接。
- 拟验证方法：先敲定不变身份与有意变化的服装/道具表，分别批准每个资产再进入长段。
- 边界：作者叙述中有营销及成本元素；输入数和时长须按平台当天核验，案例参数缺失不得填充。
- 原创对照：原创旅行者换两套服装跨图书馆与车站，固定身份，只换目标服饰。
- 通过条件：脸、体型不漂移；衣服只在计划切点改变；不额外变更道具品牌。
- 迁移目标：character-creation-studio / cinema-masterpiece-director

## RC-016 · 多参考按标签绑定与定时指令
主题：提示词结构 · 状态：待实验
来源：[Seedance 2.6 prompt template guideline](https://higgsfield.ai/@kentdhani/blogs/seedance-2-6-prompt-template-guideline) · [已归档版本](../../library/a7d834374f2c/2026-12-21T023423+0800-524493f711/article.md) · 正文块 2, 10, 14, 16, 19, 24, 25 · 提示词卡 1, 2
- 作者报告：作者给出五段式模板、每图职责与明确切镜时间；正文宣称使用 Seedance 2.6，结构化卡未提供可核验模型参数。
- 拟验证方法：先一句故事目标，再绑定参考、设定镜头空间、时间表、全局约束；减少重复指令。
- 边界：作者关于模型比较、积分和控制上限未独立验证；提示词结构只是待测方案。
- 原创对照：原创厨房倒牛奶到玻璃杯；A散文描述，B按同样内容拆成五段，不增补别的细节。
- 通过条件：关键动作按顺序，参考不互相污染，不出现额外杯子或错误液面。
- 迁移目标：cinedance / cinema-masterpiece-director

## RC-017 · 克制表演：小动作承接感情
主题：表演导演 · 状态：待实验
来源：[Meta's New AI Video Model: 8 Animation Tests](https://higgsfield.ai/@higgsfield.studio/blogs/meta-s-new-ai-video-model-8-animation-tests) · [已归档版本](../../library/3066299e372a/2026-12-21T023318+0800-926f8367bb/article.md) · 正文块 1, 2, 7, 20, 21, 22, 23, 24 · 提示词卡 3
- 作者报告：官方案例 The Red Thread 用安静场景与极轻微反应，作者称模型补足了细小头部动作并维持跨镜道具。
- 拟验证方法：把心理变化安排为一次视线转移和一次明确微动作，用静默承接结果。
- 边界：作者评价并非我们观看结果；模型自动补充动作也可能偏离导演意图。
- 原创对照：原创老人收到旧明信片：A要求感动，B指定读完停顿、抬眼、嘴角微松。
- 通过条件：动作发生在读完之后而非提前；表情不过度且道具仍在正确手中。
- 迁移目标：acting / cinema-masterpiece-director

## RC-018 · Film Bible 与跨场景资产索引
主题：全流程导演 · 状态：待实验
来源：[Muse Video 2 first look: my short film KAAMOS, every prompt](https://higgsfield.ai/@thomas_lundstrom/blogs/muse-video-2-first-look-my-short-film-kaamos-every-prompt) · [已归档版本](../../library/61f747c90826/2026-12-21T023319+0800-bdf74cb7ea/article.md) · 正文块 4, 7, 9, 10, 12, 54, 60, 72, 75 · 提示词卡 10, 13, 15
- 作者报告：作者把人物、空间及关键道具作为独立资产，所有视频提示词按镜头、声音和约束编排，并指出过大参考图曾被拒绝。
- 拟验证方法：用项目 Bible 管理每个场次所调用的版本化资产、光色、道具和声音；剪辑连续性用事件核对。
- 边界：参考图被拒并不证明全平台统一像素限制；费用与分辨率仅是作者样本。
- 原创对照：原创气象电台主持人与户外访员，制作4张静态资产并跨两场复用。
- 通过条件：人物与话筒状态保持，声画信息不冲突；记录实际输入尺寸是否接受。
- 迁移目标：cinema-masterpiece-director / character-creation-studio

## RC-019 · 同伴与传送门作为跨世界锚
主题：奇幻世界与剪辑 · 状态：待实验
来源：[How to Step Through a Door Into Your Dreams With Muse Video 2.0](https://higgsfield.ai/@kaye_creatives/blogs/how-to-step-through-a-door-into-your-dreams-with-muse-video-2-0) · [已归档版本](../../library/67ea99bae047/2026-12-21T023416+0800-16a9861da5/article.md) · 正文块 12, 15, 18, 20, 23, 26, 55, 62, 65 · 提示词卡 1, 2, 4, 6
- 作者报告：作者以一张人物板复用不同世界，随身小伙伴贯穿，长生成片段取少量亮点后剪辑。
- 拟验证方法：设计固定入场物与同行者，换世界只改环境，剪辑以道具位置或遮挡匹配。
- 边界：作者未证明所有世界均一次生成或身份完美；样片有后期节选。
- 原创对照：原创银发旅人提一盏纸灯跨越云海花园与星空桥；用同一身份板与灯形基准。
- 通过条件：角色与灯不变，切换时方向一致，跨景后保持同一只手持灯。
- 迁移目标：star-muse-live / whale-starfall / cinedance

## RC-020 · 先结果、后反应的短片情绪
主题：表演与节拍 · 状态：待实验
来源：[The Last Flower — How I Made a Robot Feel Human in 10 Seconds](https://higgsfield.ai/@metarynth/blogs/the-last-flower-how-i-made-a-robot-feel-human-in-10-seconds) · [已归档版本](../../library/c4514cb43ac4/2026-12-21T023418+0800-afc98d1125/article.md) · 正文块 1 · 提示词卡 无标准卡
- 作者报告：作者描述花先开放，机械角色眼睛随后亮起，第一版开场还误把参考板带入并做了剪辑。
- 拟验证方法：不给抽象情绪标签，用可观察结果触发延迟反应；首帧直接是故事画面。
- 边界：原文数字与后期剪辑来自作者，不是当前样片逐帧测量。
- 原创对照：原创修理机器人修好音乐盒：A同时亮眼与转动，B音乐盒先转、角色再亮眼。
- 通过条件：两独立观察者能从无声画面辨认成功发生时间和反应顺序。
- 迁移目标：acting / daily-breakdown-studio

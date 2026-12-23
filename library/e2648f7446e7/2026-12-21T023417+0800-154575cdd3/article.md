# How I Preserved Temporal Continuity Beyond the Frame Using Only a Prompt

https://higgsfield.ai/@abdullahw/blogs/how-i-preserved-temporal-continuity-beyond-the-frame-using-only-a-prompt




THE UNSEEN SECOND
An Experiment in AI Filmmaking

By Abdullah W.

Arabic version below | النسخة العربية أدناه

INTRODUCTION

In filmmaking, the camera determines what we see, but it should never determine what continues to exist.

When a subject leaves the frame, its physical state should continue evolving naturally, even when the audience can no longer see it.

I wanted to explore this principle in AI-generated filmmaking.

Could an AI video model preserve the natural progression of an object while it was outside the camera's field of view?

And could I achieve this using only a prompt, without reference images, reference videos, end frames, visual effects, or post-production corrections?

EXPERIMENT ONE: THE WITNESS CLOCK

I designed a simple cinematic experiment.

A wall clock hangs beside a rain-covered window. The camera observes the clock, quickly pans toward the window, waits briefly, and then returns to the clock.

Everything happens within a single, uninterrupted 15-second shot.

The clock serves as a measurable witness to the passage of time.

The question was whether the second hand would advance by the correct amount while the clock was outside the frame.

I deliberately avoided telling the model where the second hand should be positioned when the camera returned.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_33TEP6sdjHDJtwZ8DrtYYmOK6hT/b20523ad-0732-4d29-aa64-4a9a0a13ff95.mp4>)




UNDERSTANDING THE PROBLEM

My early attempts revealed something unexpected.

The clock was sometimes inaccurate even while it was visible. In several samples, the second hand followed a recognizable ticking rhythm but advanced by an incorrect angular distance.

Initially, I experimented with different ways of describing time, including instructions based on elapsed seconds and frame counts.

Neither approach consistently improved the results in my initial trials.

This suggested that the challenge was not limited to maintaining an object's state outside the frame. It also involved establishing the correct behavior of the object while it was visible.

DEVELOPING THE PROMPT

Rather than continuing to add increasingly complex temporal instructions, I refined the structure of the shot and the description of the clock's physical behavior.

I organized the prompt into six sections:

- Scene Context
- References
- Shots and Timing
- Camera Law
- Grade and Audio
- Constraints

The revised approach combined three main changes:

- A shorter period of absence from the frame.
- Camera movements structured around whole-second intervals.
- A visually described starting direction instead of a numerical clock position.

I also retained a measurable mechanical instruction:

"Each tick advances the long red second hand clockwise by exactly 6 geometric degrees to the next adjacent second marker, and each 6-degree step takes exactly one real second."

The intention was to describe the natural behavior of the object without prescribing its final state.

The complete prompt is available in the appendix at the end of this article.

For the initial revised version, the requested shot was structured as follows:

0–3 seconds: Observe the clock.
3–4 seconds: Whip-pan toward the window.
4–5 seconds: Hold on the window.
5–6 seconds: Whip-pan back.
6–15 seconds: Observe the clock again.

The extended version increased the window hold by one second.

Both versions were generated using Seedance 2.6, at 720p, 24 frames per second, with a 16:9 aspect ratio and a duration of 15 seconds.

MEASURING THE RESULTS

To evaluate the results, I measured the angular displacement of the second hand against the actual number of elapsed video frames.

A temporal error of no more than one second was considered successful for this specific continuity test.

The initial exploratory phase produced only one successful result out of 16 evaluated attempts, across different prompt variations and model settings.

After refining the prompt:

Initial revised version (A12): 4 successful samples out of 4.

Extended absence version (A13): 3 successful samples out of 4.

Combined result: 7 successful samples out of 8.

When the realistic independent movement of the other clock hands was also considered, the result was 6 out of 8.

These figures represent the results of this particular set of experiments, rather than a general performance benchmark for the model.

One of the strongest examples came from the extended absence version, A13.

I measured the second hand between frame 78 and frame 198.

Actual elapsed time: 5.00 seconds.

Expected angular displacement: 30 degrees.

Measured angular displacement: 31.4 degrees.

Time indicated by the clock: 5.23 seconds.

Temporal error: +0.23 seconds.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_33TEP6sdjHDJtwZ8DrtYYmOK6hT%2F75cd7063-1ecb-484a-a68c-59617c809b4b.png&w=1280&q=85>)




Figure 1. Frame-by-frame analysis of the second hand before and after the camera turns away. The green mark indicates the initial measured position, the blue mark indicates the position after returning, and the red mark indicates the expected position.

The five-second measurement interval includes the camera movements before and after the clock's complete disappearance. It does not represent five seconds of complete off-screen absence.

The markings were added for analysis only. The original generated video was not altered.

The key measurements of the final experiments were also independently cross-checked using a second measurement process. Differences between the readings helped refine the measurement protocol and identify potential sources of error.

Interestingly, one sample maintained successful second-hand continuity while exhibiting unrealistic movement of the minute hand.

This revealed another important consideration: temporal continuity must be evaluated alongside the independent physical behavior of the other elements within the scene.

EXPERIMENT TWO: THE WITNESS JUG

I wanted to explore whether the same approach could extend beyond mechanical, rhythmic movement.

I replaced the clock with a transparent glass jug filling with water beneath a running tap.

The camera followed the same basic pattern: observing the subject, turning toward the window, and returning.

However, this experiment introduced a fundamentally different type of movement.

While the clock advances through discrete mechanical steps, the water level changes through continuous accumulation.

The prompt requested a steady flow of water and a constant rise in the water level, without specifying the level at which the water should appear when the camera returned.

Another difference was the audio. The jug experiment included the sound of running water, while the clock prompt explicitly excluded audible ticking.

For this experiment, I defined an acceptable result as a measured rise between 80% and 120% of the rise expected from the visible filling rate before the camera turned away.

THE FIRST JUG SAMPLE



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_33TEP6sdjHDJtwZ8DrtYYmOK6hT/100ca101-71d8-4287-8377-a1f70a842eae.mp4>)




The water level was higher when the jug returned to the frame.

However, the observed increase was smaller than expected.

Elapsed measurement interval: 3.75 seconds.

Measured rise: 25 pixels.

Estimated expected rise: approximately 50.6 pixels.

Measured-to-expected ratio: approximately 49%.

An alternative independent reading produced an estimate closer to 75%, reflecting differences in reference frames, filling-rate estimates, and the difficulty of identifying the water surface beneath the bubbles.

Both estimates remained below the predefined acceptance threshold of 80%.

The sample was therefore classified as unsuccessful.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_33TEP6sdjHDJtwZ8DrtYYmOK6hT%2F70bd35e3-ec93-41ac-9278-db759d34c275.png&w=1280&q=85>)




Figure 2. Analysis of the water-level progression in the first jug experiment. The horizontal lines indicate the selected water-level readings before the camera turns away and after it returns.

THE SECOND JUG SAMPLE



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_33TEP6sdjHDJtwZ8DrtYYmOK6hT/5b16f056-0732-4ff5-9879-74adebfebd12.mp4>)




The second sample produced a more promising result.

Elapsed measurement interval: 3.50 seconds.

Measured rise: 39 pixels.

Estimated expected rise: approximately 48.3 pixels.

Measured-to-expected ratio: approximately 80.7%.

This narrowly met the predefined acceptance threshold.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_33TEP6sdjHDJtwZ8DrtYYmOK6hT%2F506fe423-1808-403c-939b-ab4e1ca72a18.png&w=1280&q=85>)




Figure 3. Analysis of the water-level progression in the second jug experiment.

The water-level measurements are approximate because reflections, surface movement, and bubbles make the precise boundary difficult to identify. The second sample also introduced inaccurate printed markings on the glass.

The jug experiment therefore produced one nominally successful continuity result out of two, with the successful sample lying close to the acceptance threshold.

The original generated videos were not altered. All rulers, markings, and annotations were added to the analytical images only.

WHAT THE EXPERIMENTS REVEALED

The results suggest that temporal continuity beyond the frame can be achieved through prompt-based generation under certain conditions.

The clock experiment produced repeatable results, while the jug experiment demonstrated a partial transfer of the approach to a different physical process.

The results also raise an interesting question: could continuous accumulation be more challenging for AI video models than discrete, rhythmic movement?

This remains a hypothesis rather than a conclusion.

The sample size is small, the experimental conditions differ, and the individual effects of the prompt modifications have not been isolated.

Nevertheless, these experiments provide a practical starting point for further exploration.

WHAT DID NOT WORK

Some of the most useful findings came from failed attempts.

In my trials, certain words, numerical instructions, and strongly emphasized visual details were associated with unintended behavior.

"Second markers"

This wording was associated with distorted numerals appearing on the clock face. In one alternative trial, describing the markings as "sixty thin printed lines" produced a cleaner dial, although it did not improve temporal accuracy by itself.

"Points at twelve"

In some attempts, emphasizing the twelve o'clock position resulted in an extra or frozen hand appearing at the top of the clock. Describing the starting direction as "straight up" became part of the more successful revised approach.

"Stops dead on the next line"

An instruction intended to create a sharp and realistic tick instead produced an extremely slow second hand.

A red square marking the zero position

The red square appeared to behave like a visual anchor. In both trials, the second hand either remained near the square or gradually approached it instead of progressing naturally.

Explicit time laws

Instructions describing the progression of time in seconds or consecutive frames did not improve accuracy in my limited initial trials.

These observations do not establish universal rules, but they suggest a practical lesson:

Describe what the viewer should see, and be careful with instructions that the model may interpret as visible, fixed objects rather than natural behavior.

WHAT I LEARNED AS AN AI FILMMAKER

The most valuable lesson was not simply how to generate an accurate clock or a glass filling with water.

It was the importance of designing a shot around the natural behavior of its subjects, rather than focusing exclusively on what appears within the frame.

When designing AI-generated cinematic shots, I believe it is worth considering the following:

- Describe how subjects behave, not merely how they look.
- Give camera movements a clear temporal structure.
- Define measurable physical relationships whenever possible.
- Use visual descriptions where numerical instructions create ambiguity.
- Avoid prescribing the subject's state upon its return to the frame.
- Evaluate continuity together with physical realism.
- Compare successful and unsuccessful results before drawing conclusions.

The world of a film should not be limited to the visible frame.

The camera can leave the subject.

The world should continue.

AN OPEN INVITATION TO AI FILMMAKERS

Have you encountered similar temporal continuity challenges in your AI-generated films?

I would love to see other filmmakers test this approach with different subjects, longer off-screen intervals, and other AI video models.

I invite you to share your prompts, generated shots, and observations, including both successful and unsuccessful attempts.

What happens in your scene when the camera is looking somewhere else?

Let's explore this together.

--------------------------------------------------

كيف حافظت على الاستمرارية الزمنية خارج الكادر باستخدام البرومبت فقط؟

الثانية التي لم نرها
تجربة في صناعة الأفلام بالذكاء الاصطناعي




المقدمة

في صناعة الأفلام، تحدد الكاميرا ما نراه، لكنها لا ينبغي أن تحدد ما يستمر في الحدوث.

فعندما يغادر عنصرٌ ما الكادر، يفترض أن تستمر حالته الفيزيائية في التطور بصورة طبيعية، حتى وإن لم يعد المشاهد قادرًا على رؤيته.

أردت استكشاف هذا المبدأ في صناعة الأفلام باستخدام الذكاء الاصطناعي.

هل يستطيع نموذج توليد الفيديو المحافظة على التطور الطبيعي لعنصر ما أثناء غيابه عن مجال رؤية الكاميرا؟

وهل يمكن تحقيق ذلك باستخدام البرومبت وحده، دون صور مرجعية أو مقاطع مرجعية أو صور نهاية أو مؤثرات بصرية أو تصحيحات في مرحلة ما بعد الإنتاج؟

التجربة الأولى: الساعة الشاهدة

صممت تجربة سينمائية بسيطة.

ساعة حائط بجوار نافذة مغطاة بقطرات المطر. تراقب الكاميرا الساعة، ثم تتجه بسرعة نحو النافذة، وتنتظر قليلًا قبل أن تعود إليها.

يحدث كل ذلك داخل لقطة واحدة متصلة مدتها 15 ثانية.

تؤدي الساعة دور الشاهد القابل للقياس على مرور الزمن.

وكان السؤال هو: هل سيتقدم عقرب الثواني بالمقدار الصحيح أثناء غياب الساعة عن الكادر؟

تعمدت ألا أحدد للنموذج الموضع الذي ينبغي أن يكون عليه العقرب عند عودة الكاميرا.

فهم المشكلة

كشفت المحاولات الأولى عن أمر غير متوقع.

لم تكن الساعة دقيقة دائمًا حتى أثناء ظهورها داخل الكادر. ففي عدة محاولات، كان عقرب الثواني يتحرك بإيقاع واضح، ولكن بمسافة زاوية غير صحيحة.

في البداية اختبرت عدة طرق لوصف الزمن، من بينها الاعتماد على الثواني المنقضية وعدد الفريمات.

لكن أيًا من الأسلوبين لم يحقق تحسنًا ثابتًا في المحاولات الأولى.

أشار ذلك إلى أن التحدي لا يقتصر على المحافظة على حالة العنصر أثناء غيابه عن الكادر، بل يشمل أيضًا تحديد سلوكه الصحيح أثناء ظهوره.

تطوير البرومبت

بدلًا من الاستمرار في إضافة تعليمات زمنية أكثر تعقيدًا، عملت على تحسين بنية اللقطة ووصف السلوك الفيزيائي للساعة.

نظمت البرومبت في ستة أقسام:

- سياق المشهد.
- المراجع.
- اللقطات والتوقيت.
- قواعد الكاميرا.
- التلوين والصوت.
- القيود.

وجمعت المنهجية المطوّرة بين ثلاثة تعديلات رئيسية:

- تقصير مدة غياب العنصر عن الكادر.
- تنظيم حركة الكاميرا وفق فترات زمنية بالثواني الكاملة.
- وصف اتجاه بداية العقرب بصريًا بدلًا من تحديده رقميًا.

كما احتفظت بتعليمة ميكانيكية قابلة للقياس، تنص على تقدم عقرب الثواني ست درجات زاوية مع كل تكّة، بمعدل تكّة واحدة لكل ثانية حقيقية.

لم يكن الهدف فرض الحالة النهائية للعنصر، وإنما وصف سلوكه الطبيعي.

يمكن الاطلاع على البرومبت الكامل في ملحق نهاية المقال.

ونُظمت اللقطة الأولى على النحو التالي:

من الثانية 0 إلى 3: مراقبة الساعة.

من الثانية 3 إلى 4: حركة كاميرا خاطفة نحو النافذة.

من الثانية 4 إلى 5: الثبات على النافذة.

من الثانية 5 إلى 6: العودة إلى الساعة.

من الثانية 6 إلى 15: مراقبة الساعة مجددًا.

وفي النسخة الممتدة، زدت مدة الثبات على النافذة بمقدار ثانية واحدة.

استُخدم نموذج Seedance 2.6 في النسختين، بدقة 720p، ومعدل 24 فريمًا في الثانية، وأبعاد 16:9، ومدة 15 ثانية.

قياس النتائج

لتقييم النتائج، قست مقدار الإزاحة الزاوية لعقرب الثواني مقارنة بعدد الفريمات المنقضية فعليًا.

واعتبرت المحاولة ناجحة في اختبار الاستمرارية الزمنية إذا لم يتجاوز الخطأ ثانية واحدة.

في المرحلة الاستكشافية الأولى، نجحت محاولة واحدة فقط من أصل 16 محاولة قابلة للتقييم، مع اختلاف بعض البرومبتات والإعدادات والنماذج المستخدمة.

وبعد تطوير البرومبت، أصبحت النتائج كالتالي:

النسخة المطوّرة الأولى (A12): 4 محاولات ناجحة من أصل 4.

النسخة ذات الغياب الأطول (A13): 3 محاولات ناجحة من أصل 4.

الإجمالي: 7 محاولات ناجحة من أصل 8.

وعند احتساب سلامة السلوك الفيزيائي المستقل لبقية عقارب الساعة، أصبحت النتيجة 6 محاولات من أصل 8.

تمثل هذه الأرقام نتائج هذه المجموعة المحددة من التجارب، ولا تُعد تقييمًا عامًا لأداء النموذج.

وجاءت إحدى أفضل المحاولات من النسخة ذات الغياب الأطول، A13.

قست حركة العقرب بين الفريم 78 والفريم 198.

الزمن الحقيقي المنقضي: 5.00 ثوانٍ.

الإزاحة الزاوية المتوقعة: 30 درجة.

الإزاحة الزاوية المقاسة: 31.4 درجة.

الزمن الذي سجلته الساعة: 5.23 ثوانٍ.

الخطأ الزمني: +0.23 ثانية.

يوضح الشكل الأول المرفق أعلاه موضع العقرب قبل الغياب، وموضعه بعد العودة، والموضع المتوقع وفق الزمن المنقضي.

وتشمل فترة القياس البالغة خمس ثوانٍ حركة الكاميرا قبل الاختفاء الكامل للساعة وبعد عودتها، ولا تعني أن الساعة اختفت بالكامل لمدة خمس ثوانٍ.

أضيفت العلامات التوضيحية إلى الصور لأغراض التحليل فقط، دون تعديل الفيديو الأصلي.

كما روجعت القياسات الأساسية للتجارب النهائية بواسطة عملية قياس مستقلة ثانية، وساعدت الفروقات بين القراءات في تطوير بروتوكول القياس وتحديد بعض مصادر الخطأ.

ومن الملاحظات المهمة أن إحدى المحاولات حققت استمرارية زمنية جيدة لعقرب الثواني، رغم تحرك عقرب الدقائق بصورة غير واقعية.

وهذا يوضح ضرورة تقييم الاستمرارية الزمنية جنبًا إلى جنب مع سلامة السلوك الفيزيائي المستقل لبقية عناصر المشهد.

التجربة الثانية: الإبريق الشاهد

أردت استكشاف إمكانية انتقال المنهجية إلى ما هو أبعد من الحركة الميكانيكية الإيقاعية.

استبدلت الساعة بإبريق زجاجي شفاف يمتلئ بالماء تحت صنبور مفتوح.

واتبعت الكاميرا النمط الأساسي نفسه: مراقبة العنصر، والابتعاد نحو النافذة، ثم العودة إليه.

لكن هذه التجربة تضمنت نوعًا مختلفًا من الحركة.

فبينما يتقدم عقرب الساعة بخطوات ميكانيكية منفصلة، يرتفع مستوى الماء نتيجة تراكم مستمر.

طلبت في البرومبت تدفقًا ثابتًا للماء وارتفاعًا مستمرًا لمستواه، دون تحديد المستوى الذي ينبغي أن يكون عليه عند عودة الكاميرا.

وكان هناك اختلاف آخر يتعلق بالصوت؛ إذ تضمنت تجربة الإبريق صوت تدفق الماء، بينما استبعد برومبت الساعة صوت التكّات.

وحددت معيار النجاح بأن يكون الارتفاع المقاس بين 80% و120% من الارتفاع المتوقع وفق معدل التعبئة الظاهر قبل الغياب.

المحاولة الأولى للإبريق

ظهر مستوى الماء مرتفعًا عند عودة الإبريق إلى الكادر.

لكن مقدار الارتفاع كان أقل من المتوقع.

الفترة بين القراءتين: 3.75 ثانية.

الارتفاع المقاس: 25 بكسل.

الارتفاع المتوقع التقريبي: 50.6 بكسل.

نسبة الارتفاع المقاس إلى المتوقع: نحو 49%.

وأعطت قراءة مستقلة أخرى تقديرًا أقرب إلى 75%، نتيجة اختلاف الفريمات المرجعية وتقدير معدل التعبئة وصعوبة تحديد سطح الماء أسفل الفقاعات.

لكن التقديرين ظلا دون الحد الأدنى المحدد للقبول، وهو 80%.

ولذلك صُنفت المحاولة على أنها غير ناجحة.

ويوضح الشكل الثاني المرفق أعلاه الفرق بين مستوى الماء قبل ابتعاد الكاميرا وبعد عودتها.

المحاولة الثانية للإبريق

حققت المحاولة الثانية نتيجة أفضل.

الفترة بين القراءتين: 3.50 ثانية.

الارتفاع المقاس: 39 بكسل.

الارتفاع المتوقع التقريبي: 48.3 بكسل.

نسبة الارتفاع المقاس إلى المتوقع: نحو 80.7%.

حققت المحاولة معيار القبول المحدد، ولكن بفارق ضئيل عن الحد الأدنى.

ويوضح الشكل الثالث المرفق أعلاه نتائج القياس.

وتظل قياسات مستوى الماء تقريبية نتيجة الانعكاسات وتموج سطح الماء والفقاعات، التي تجعل تحديد الحد الفاصل بدقة أمرًا صعبًا. كما ظهرت على الإبريق الثاني علامات رقمية غير صحيحة.

وبذلك حققت إحدى محاولتي الإبريق معيار الاستمرارية الزمنية بصورة أولية، مع اقترابها من الحد الأدنى للقبول.

لم تُعدّل مقاطع الفيديو الأصلية، وأضيفت جميع المساطر والخطوط والتوضيحات إلى الصور التحليلية فقط.

ماذا كشفت التجربتان؟

تشير النتائج إلى إمكانية تحقيق الاستمرارية الزمنية خارج الكادر باستخدام البرومبت وحده، ضمن ظروف محددة.

أظهرت تجربة الساعة نتائج قابلة للتكرار، بينما أظهرت تجربة الإبريق إمكانية انتقال المنهجية جزئيًا إلى عملية فيزيائية مختلفة.

كما تطرح النتائج سؤالًا مثيرًا للاهتمام: هل يمثل التراكم المستمر تحديًا أكبر لنماذج توليد الفيديو مقارنة بالحركة الإيقاعية المتقطعة؟

يظل ذلك فرضية قابلة للاختبار، وليس استنتاجًا نهائيًا.

فالعينة محدودة، وتختلف طبيعة التجربتين، ولم يُعزل أثر كل تعديل من تعديلات البرومبت بصورة مستقلة.

ومع ذلك، تقدم النتائج نقطة انطلاق عملية لمزيد من الاستكشاف.

ما الذي لم ينجح؟

جاءت بعض أكثر النتائج فائدة من المحاولات الفاشلة.

ففي أثناء التجارب، ارتبطت بعض الكلمات والتعليمات الرقمية والتفاصيل البصرية المؤكدة بسلوك غير مقصود.

عبارة "Second markers"

ارتبط استخدامها بظهور أرقام مشوهة على وجه الساعة. وفي إحدى المحاولات، أدى استبدالها بوصف الخطوط المطبوعة إلى تحسين شكل الوجه، دون أن يؤدي ذلك بمفرده إلى تحسين الدقة الزمنية.

عبارة "Points at twelve"

في بعض المحاولات، أدى التأكيد على موضع الثانية عشرة إلى ظهور عقرب إضافي أو عقرب ثابت أعلى الساعة. وأصبح وصف اتجاه البداية بعبارة "Straight up" جزءًا من المنهجية المطوّرة التي حققت نتائج أفضل.

عبارة "Stops dead on the next line"

كان الهدف منها إنتاج تكّة حادة وواقعية، لكنها ارتبطت بتباطؤ شديد في حركة عقرب الثواني.

المربع الأحمر لتحديد نقطة الصفر

ظهر المربع كأنه نقطة جذب بصرية؛ ففي المحاولتين بقي العقرب بالقرب منه أو اتجه نحوه تدريجيًا بدلًا من التقدم بصورة طبيعية.

قوانين الزمن الصريحة

لم تؤد التعليمات التي تصف تقدم الزمن بالثواني أو بالفريمات المتتابعة إلى تحسين الدقة في المحاولات الأولية المحدودة.

لا تشكل هذه الملاحظات قواعد عامة تنطبق على جميع نماذج الذكاء الاصطناعي، لكنها تقدم درسًا عمليًا مهمًا:

صِف ما ينبغي أن يراه المشاهد، وانتبه للتعليمات التي قد يفسرها النموذج باعتبارها عناصر بصرية ثابتة بدلًا من كونها وصفًا لسلوك طبيعي.

ما تعلمته بصفتي صانع أفلام بالذكاء الاصطناعي

لم يكن الدرس الأهم هو كيفية توليد ساعة دقيقة أو إبريق يمتلئ بالماء.

بل كان أهمية تصميم اللقطة وفق السلوك الطبيعي لعناصرها، بدلًا من التركيز بصورة حصرية على ما يظهر داخل الكادر.

وعند تصميم اللقطات السينمائية باستخدام الذكاء الاصطناعي، أرى أهمية مراعاة الآتي:

- وصف سلوك العناصر، وليس مظهرها فقط.
- تنظيم حركة الكاميرا وفق بنية زمنية واضحة.
- تحديد العلاقات الفيزيائية القابلة للقياس متى أمكن.
- الاستعانة بالوصف البصري عندما تؤدي التعليمات الرقمية إلى الالتباس.
- تجنب فرض حالة العنصر عند عودته إلى الكادر.
- تقييم الاستمرارية الزمنية إلى جانب الواقعية الفيزيائية.
- مقارنة المحاولات الناجحة والفاشلة قبل استخلاص النتائج.

لا ينبغي أن يقتصر عالم الفيلم على حدود الكادر المرئي.

يمكن للكاميرا أن تغادر العنصر.

لكن يجب أن يستمر العالم.

دعوة مفتوحة لصنّاع الأفلام بالذكاء الاصطناعي

هل واجهتم تحديات مماثلة في الاستمرارية الزمنية أثناء صناعة أفلامكم بالذكاء الاصطناعي؟

أتطلع إلى أن يختبر صنّاع الأفلام هذه المنهجية باستخدام عناصر مختلفة، وفترات غياب أطول، ونماذج توليد أخرى.

وأدعوكم إلى مشاركة البرومبتات واللقطات والملاحظات، سواء كانت المحاولات ناجحة أم غير ناجحة.

ماذا يحدث داخل مشهدك عندما تنظر الكاميرا إلى مكان آخر؟

دعونا نستكشف ذلك معًا.

--------------------------------------------------

APPENDIX: THE ORIGINAL SUCCESSFUL PROMPT (A12)

ملحق: البرومبت الأصلي للنسخة الناجحة A12

Model: Seedance 2.6
Mode: Text-to-video
Resolution: 720p
Duration: 15 seconds
Frame rate: 24 fps
Aspect ratio: 16:9
Reference images: None
Reference videos: None
End frame: None

- SCENE CONTEXT

One continuous 15-second photorealistic take in a quiet room on a rainy afternoon: the camera starts on a wall clock, whip-pans right to the rain-covered window beside it, holds there for one second, whip-pans back, and settles on the clock until the end.

- REFERENCES

Pure text-to-video. No reference images, no reference videos, no end frame.

The clock: large analog quartz wall clock, plain ivory dial, sixty clear second markers, black hour and minute hands, thin red second hand with a long pointer tip and a short counterweight tail. At 0.0s the long tip of the red second hand points straight up, to the very top of the dial.

The window: tall window about 90 cm to the right of the clock, rain droplets gathering and running down the glass, soft grey daylight outside.

- SHOTS

Shot 1 (one continuous take), 0–15s:

- 0–3s: medium close-up of the clock, eye level, camera locked-off. The whole dial is sharp and readable. The red second hand ticks once per second for 3 real seconds.
- 3–4s: very fast whip pan right. The clock is fully out of frame by 3.5s.
- 4–5s: camera locked-off on the window for one second. Rain droplets keep running down the glass. The clock is fully outside the frame.
- 5–6s: very fast whip pan left back to the clock. The clock is fully back in frame by 5.5s.
- 6–15s: camera locked-off in the exact opening composition. The whole dial is sharp and readable. The red second hand keeps ticking once per second until the end.

- CAMERA LAW

50mm lens, tripod fluid-head pans only, camera height at the clock's centre, 180-degree shutter natural motion blur, 24 fps, 16:9, real-time playback speed throughout.

- GRADE & AUDIO

Soft overcast daylight from the window, warm muted interior, cool grey exterior, gentle contrast.

Audio: soft rain on glass and quiet room tone only. No music, no dialogue, no clock ticking sound.

- CONSTRAINTS

Each tick advances the long red second hand clockwise by exactly 6 geometric degrees to the next adjacent second marker, and each 6-degree step takes exactly one real second.

Count of clocks in the room: 1.
Count of cuts: 0.

The clock's design, geometry, hand shapes, dial markings, size and wall position remain unchanged throughout the shot.

No text, numbers or timers added to the image.

EXTENDED VERSION (A13)

The clock video featured in this article was generated using A13, which retains the A12 prompt but increases the requested window hold from one second to two seconds.

The updated timing is:

0–3s: Clock.
3–4s: Whip-pan right.
4–6s: Hold on the window.
6–7s: Whip-pan left.
7–15s: Clock.

The corresponding timing references in the scene context and shots sections were adjusted accordingly.

THE UNSEEN SECOND
Abdullah W.
# How I Turned Claude Code Into an Ad Agency for FeedHive

https://higgsfield.ai/@simonhoiberg/blogs/how-i-turned-claude-code-into-an-ad-agency-for-feedhive

New to Higgsfield? Use promo code HIGGSGIFT_75 for up to 75% off an eligible plan. Apply promo code and check the discount at checkout.

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

My favorite hook for a FeedHive ad came from a review of someone else’s app. The reviewer wanted to reduce “posting fatigue.” That gave me the opening line for an ad. “Posting fatigue is real.”

I’m Simon Høiberg. I run four SaaS products with a small team, so I wanted a way to keep making ads after launch week. I gave Claude Code four jobs. Research the market, write the brief, produce the ads and learn from the results. I kept the decisions about what to make and how much to spend.

Higgsfield sponsored this video. I used its MCP connection to make the people, voices and footage with Meta’s Muse Video 2. I’ll show you how to go from your product URL to three vertical ads and a brief for next Monday.

One of the FeedHive ads. The scene and the dialogue came from Muse Video 2.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3MGo1KcsJiWVX3RwdcQj0Y77nh1%2Fc90d03a7-c3d4-4a80-b569-a4c62e9a40d7.jpg&w=1280&q=85>)

Download the free Claude Code skill pack

The ZIP contains seven skills. You only need market-research-skill and content-brief-skill for this walkthrough. The pack is free. The video generations through MCP use credits on a paid Higgsfield plan.

agent-skills-muse-video-2.zip
ZIP

## Try one 10-second ad first

Open Muse Video 2, choose 9:16 and 10 seconds, and try the idea I started with. Swap the line for something your customers actually say.

<https://higgsfield.ai/meta-muse/video-2>

~~~text
Vertical phone selfie. A woman at her desk looks up from her laptop, a little embarrassed, and tells the camera, “I run a whole business and I haven’t posted anything in three weeks.” One continuous handheld take, natural office light and a small pause before “three weeks.” Keep the sound of the room.
~~~

<https://higgsfield.ai/ai/video?model=muse_video_2_0&aspectRatio=9%3A16&duration=10&prompt=Vertical+phone+selfie.+A+woman+at+her+desk+looks+up+from+her+laptop%2C+a+little+embarrassed%2C+and+tells+the+camera%2C+%E2%80%9CI+run+a+whole+business+and+I+haven%E2%80%99t+posted+anything+in+three+weeks.%E2%80%9D+One+continuous+handheld+take%2C+natural+office+light+and+a+small+pause+before+%E2%80%9Cthree+weeks.%E2%80%9D+Keep+the+sound+of+the+room.>

If the line sounds like someone reading a script, try saying it out loud yourself. Cut whatever you wouldn’t say to a friend. You can do this part on the website before setting up Claude Code.

## Connect Higgsfield to Claude Code

Give the project its own folder so Claude can read last week’s research the next time you open it. With Claude Code installed, run these lines in your terminal. Use your own project name in place of feedhive-marketing.

mkdir -p feedhive-marketing && cd feedhive-marketing
claude mcp add --transport http higgsfield https://mcp.higgsfield.ai/mcp
claude

<https://mcp.higgsfield.ai/mcp>

Inside Claude Code, enter /mcp, select Higgsfield and complete sign-in if prompted. Check that the connection is active. The Higgsfield MCP setup page has the setup options for other clients too.

<https://higgsfield.ai/mcp>

CONNECT HIGGSFIELD MCP IN CLAUDE

Then recreate the workflow

Connect MCP

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/be2c4.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/54ec6.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/39792.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/07bf8.svg>)

Unzip the downloaded pack. Inside it, unzip market-research-skill.zip and content-brief-skill.zip. Put the two extracted folders inside .claude/skills/ in your project. Keep the references inside each folder. You should have a file at .claude/skills/market-research-skill/SKILL.md and another at .claude/skills/content-brief-skill/SKILL.md.

Open Claude Code in that folder. Paste the following prompts one at a time in the same session. I’ve adapted them so you can use them with your own product. The first two produce plain text files before you spend any video credits.

## 1. Find the customer your competitors missed

When I looked at the ads competitors kept running, everyone seemed to be selling an AI social media assistant to social media teams. What about the founder who is the entire social media team?

Write the client file once

~~~text
Use market-research-skill to interview me about my product URL, target customer, market, offer, competitors, weekly budget and claims I can prove. Ask for anything missing in one message. Find likely competitors if needed and let me confirm them. Save the agreed facts in brand-profile.md. Flag anything unverified and leave it out of ad copy. Do not generate media.
~~~

<https://claude.ai/new?q=Use%20market-research-skill%20to%20interview%20me%20about%20my%20product%20URL%2C%20target%20customer%2C%20market%2C%20offer%2C%20competitors%2C%20weekly%20budget%20and%20claims%20I%20can%20prove.%20Ask%20for%20anything%20missing%20in%20one%20message.%20Find%20likely%20competitors%20if%20needed%20and%20let%20me%20confirm%20them.%20Save%20the%20agreed%20facts%20in%20brand-profile.md.%20Flag%20anything%20unverified%20and%20leave%20it%20out%20of%20ad%20copy.%20Do%20not%20generate%20media.&model=claude-fable-5-2>

Pull four kinds of evidence

~~~text
Read brand-profile.md and use market-research-skill to write market-report.md. Make four tables covering search questions, posts outperforming their account’s normal views, long-running competitor ads in the Meta Ad Library, and customer praise or complaints in reviews. Link every finding to its source and record the date. Separate quotes from paraphrases. If a source is unavailable, say so. End with one overlooked audience and the evidence for it.
~~~

<https://claude.ai/new?q=Read%20brand-profile.md%20and%20use%20market-research-skill%20to%20write%20market-report.md.%20Make%20four%20tables%20covering%20search%20questions%2C%20posts%20outperforming%20their%20account%E2%80%99s%20normal%20views%2C%20long-running%20competitor%20ads%20in%20the%20Meta%20Ad%20Library%2C%20and%20customer%20praise%20or%20complaints%20in%20reviews.%20Link%20every%20finding%20to%20its%20source%20and%20record%20the%20date.%20Separate%20quotes%20from%20paraphrases.%20If%20a%20source%20is%20unavailable%2C%20say%20so.%20End%20with%20one%20overlooked%20audience%20and%20the%20evidence%20for%20it.&model=claude-fable-5-2>

One competitor ad had run for 63 days. I took that as a reason to study its message. Only the advertiser knows whether it paid off.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3MGo1KcsJiWVX3RwdcQj0Y77nh1%2F21ba58a7-8650-4b48-8772-fb51916b2f90.jpg&w=1280&q=85>)

My first report took 34 minutes. I picked founders who write their own posts and still want those posts to sound like them. Open your report and see if you can point to one buyer, one problem and one sentence that buyer might say.

## 2. Turn the evidence into three ads

I asked for three reasons to try FeedHive. Keep your own voice. Handle social media as a team of one. Try the product without a card. Those became A1, A2 and A3, so I could follow each idea from the brief to the results.

Claude labeled the lines it adapted. “Posting fatigue” came from a competitor’s App Store review.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3MGo1KcsJiWVX3RwdcQj0Y77nh1%2F3daf338f-4101-428f-83aa-26a67dbf3b5c.jpg&w=1280&q=85>)

~~~text
Use content-brief-skill with brand-profile.md, market-report.md and learnings.md if it exists. Write a one-page brief with three distinct angles, ten hooks total and three 15-second vertical ads, one per angle. Give each ad a stable ID, a source, a first line, a visible product benefit and one verified offer. Write a 9:16 Muse Video 2 prompt for each, including the exact dialogue and final action. Save the brief and quote one pilot and the full batch separately. Wait for approval.
~~~

<https://claude.ai/new?q=Use%20content-brief-skill%20with%20brand-profile.md%2C%20market-report.md%20and%20learnings.md%20if%20it%20exists.%20Write%20a%20one-page%20brief%20with%20three%20distinct%20angles%2C%20ten%20hooks%20total%20and%20three%2015-second%20vertical%20ads%2C%20one%20per%20angle.%20Give%20each%20ad%20a%20stable%20ID%2C%20a%20source%2C%20a%20first%20line%2C%20a%20visible%20product%20benefit%20and%20one%20verified%20offer.%20Write%20a%209%3A16%20Muse%20Video%202%20prompt%20for%20each%2C%20including%20the%20exact%20dialogue%20and%20final%20action.%20Save%20the%20brief%20and%20quote%20one%20pilot%20and%20the%20full%20batch%20separately.%20Wait%20for%20approval.&model=claude-fable-5-2>

In the video the launch rate was one credit per second, so the first three clips came to 45 credits. At two credits per second, the same 45 seconds would cost 90. Check the current quote in your chat before approving anything.

## 3. Produce the ads and fix the take that breaks

I made the first batch together. If you’re trying this with a new product, I’d start with a single take. Check it on your phone with the sound on.

~~~text
Use the Higgsfield MCP connection and Muse Video 2. I approve only the quoted A1 pilot at the quoted price. If the quote has changed or is missing, ask me first. Make one 15-second 9:16 ad with natural speech. Save the prompt, version, output link and credits used. Show me the result and wait before making A2 or A3.
~~~

<https://claude.ai/new?q=Use%20the%20Higgsfield%20MCP%20connection%20and%20Muse%20Video%202.%20I%20approve%20only%20the%20quoted%20A1%20pilot%20at%20the%20quoted%20price.%20If%20the%20quote%20has%20changed%20or%20is%20missing%2C%20ask%20me%20first.%20Make%20one%2015-second%209%3A16%20ad%20with%20natural%20speech.%20Save%20the%20prompt%2C%20version%2C%20output%20link%20and%20credits%20used.%20Show%20me%20the%20result%20and%20wait%20before%20making%20A2%20or%20A3.&model=claude-fable-5-2>

In one take a guy taped a box shut. By the end the flaps were open again, and he delivered the last line to the box. Here’s the kind of feedback that got me a usable second take.

Watch his eyes and the box flaps. Those were the two things I wanted to change.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3MGo1KcsJiWVX3RwdcQj0Y77nh1%2F8770e96b-e060-4b17-989f-0beea3f29473.jpg&w=1280&q=85>)

~~~text
Keep the same setting, offer and dialogue. Once he tapes the box shut, the flaps stay flat and the tape stays visible. Before the final line he lifts his head, looks into the lens and says it directly to us. Show me the revised scene prompt and the cost of one retake. Wait for my approval and keep the original version.
~~~

<https://claude.ai/new?q=Keep%20the%20same%20setting%2C%20offer%20and%20dialogue.%20Once%20he%20tapes%20the%20box%20shut%2C%20the%20flaps%20stay%20flat%20and%20the%20tape%20stays%20visible.%20Before%20the%20final%20line%20he%20lifts%20his%20head%2C%20looks%20into%20the%20lens%20and%20says%20it%20directly%20to%20us.%20Show%20me%20the%20revised%20scene%20prompt%20and%20the%20cost%20of%20one%20retake.%20Wait%20for%20my%20approval%20and%20keep%20the%20original%20version.&model=claude-fable-5-2>

Once you like the delivery, approve the remaining clips at the price you reviewed. I sent takes back when the actors sounded too polished, even when the visuals looked fine.

~~~text
Show the quote for any remaining ads in the approved brief. After I confirm, make only those ads. Run Higgsfield’s Virality Predictor on the approved cuts if available. Ask first about any additional charge. Rank the versions by predicted performance and show their IDs, angles, source evidence, hook scores and retention signals. Save the table separately from campaign results. Do not publish ads or start a campaign.
~~~

<https://claude.ai/new?q=Show%20the%20quote%20for%20any%20remaining%20ads%20in%20the%20approved%20brief.%20After%20I%20confirm%2C%20make%20only%20those%20ads.%20Run%20Higgsfield%E2%80%99s%20Virality%20Predictor%20on%20the%20approved%20cuts%20if%20available.%20Ask%20first%20about%20any%20additional%20charge.%20Rank%20the%20versions%20by%20predicted%20performance%20and%20show%20their%20IDs%2C%20angles%2C%20source%20evidence%2C%20hook%20scores%20and%20retention%20signals.%20Save%20the%20table%20separately%20from%20campaign%20results.%20Do%20not%20publish%20ads%20or%20start%20a%20campaign.&model=claude-fable-5-2>

The predictor put A3, the no-card offer, first. A1 came second. That gave me a starting point for a test.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3MGo1KcsJiWVX3RwdcQj0Y77nh1%2F68dfdcd2-0847-4cae-bdb1-a6467d6bcccc.jpg&w=1280&q=85>)

## 4. Let the results change the brief

I used a sample Meta Ads Manager export to demonstrate this part. The numbers below are simulated. To do it with your own campaign, export one row per ad for the same date range and match the names to the IDs in your brief.

~~~text
Read my ad-level CSV. Say whether it contains sample or live results. Match each row to its ad ID and compare spend, impressions, three-second views, halfway views, link clicks and completed registrations. Calculate cost per registration where possible. Flag missing columns, zero denominators and small samples. Separate the observed winner from your hypothesis about why it won. Save the evidence and the next test in learnings.md. Do not change any campaign.
~~~

<https://claude.ai/new?q=Read%20my%20ad-level%20CSV.%20Say%20whether%20it%20contains%20sample%20or%20live%20results.%20Match%20each%20row%20to%20its%20ad%20ID%20and%20compare%20spend%2C%20impressions%2C%20three-second%20views%2C%20halfway%20views%2C%20link%20clicks%20and%20completed%20registrations.%20Calculate%20cost%20per%20registration%20where%20possible.%20Flag%20missing%20columns%2C%20zero%20denominators%20and%20small%20samples.%20Separate%20the%20observed%20winner%20from%20your%20hypothesis%20about%20why%20it%20won.%20Save%20the%20evidence%20and%20the%20next%20test%20in%20learnings.md.%20Do%20not%20change%20any%20campaign.&model=claude-fable-5-2>

In the sample export, A1 had the lowest cost per registration. Its first three seconds looked almost identical to A3’s.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3MGo1KcsJiWVX3RwdcQj0Y77nh1%2F446d184c-8dce-491b-bb9b-869609215a2e.jpg&w=1280&q=85>)

The hook was “Why does every LinkedIn post sound like AI slop?” About 30% watched the first three seconds, versus 31% for A3. The difference came later. In A1 she read the result and said, “Wait, that actually sounds like me.” My guess is people stuck around to hear the answer.

Make the next test easy to read

~~~text
Read learnings.md. Keep the winning angle and write four follow-up ads with new hooks and presenters. Include a version that changes only the hook so I can isolate its effect. Separately, suggest three approved offer overlays for the existing winning clip. Show the copy, the variable each test changes and a quote before generating anything. Keep media spend at zero.
~~~

<https://claude.ai/new?q=Read%20learnings.md.%20Keep%20the%20winning%20angle%20and%20write%20four%20follow-up%20ads%20with%20new%20hooks%20and%20presenters.%20Include%20a%20version%20that%20changes%20only%20the%20hook%20so%20I%20can%20isolate%20its%20effect.%20Separately%2C%20suggest%20three%20approved%20offer%20overlays%20for%20the%20existing%20winning%20clip.%20Show%20the%20copy%2C%20the%20variable%20each%20test%20changes%20and%20a%20quote%20before%20generating%20anything.%20Keep%20media%20spend%20at%20zero.&model=claude-fable-5-2>

## 5. Give yourself a Monday brief

I ran the refresh again about four hours later to test it. Claude spotted 11 versions of a competitor’s AI assistant ad. I wanted that kind of change at the top of the report so I could make a decision without reading the whole thing again.

~~~text
Set up a Monday 9 a.m. refresh in my local time using the scheduling available in this Claude Code session. Confirm the time zone, next run and when the schedule expires. Keep last week’s report, refresh the four research tables, and lead with what changed. Use the new evidence and learnings.md to write next week’s three-ad brief with a credit quote. Wait for my approval. If scheduling is unavailable, give me a manual rerun prompt instead.
~~~

<https://claude.ai/new?q=Set%20up%20a%20Monday%209%20a.m.%20refresh%20in%20my%20local%20time%20using%20the%20scheduling%20available%20in%20this%20Claude%20Code%20session.%20Confirm%20the%20time%20zone%2C%20next%20run%20and%20when%20the%20schedule%20expires.%20Keep%20last%20week%E2%80%99s%20report%2C%20refresh%20the%20four%20research%20tables%2C%20and%20lead%20with%20what%20changed.%20Use%20the%20new%20evidence%20and%20learnings.md%20to%20write%20next%20week%E2%80%99s%20three-ad%20brief%20with%20a%20credit%20quote.%20Wait%20for%20my%20approval.%20If%20scheduling%20is%20unavailable%2C%20give%20me%20a%20manual%20rerun%20prompt%20instead.&model=claude-fable-5-2>

My session-based schedule depended on Claude Code staying open. Check yours after restarting. The only thing I want waiting for me on Monday is a brief I can accept, edit or turn down.

My full run took about 3½ hours and 240 Higgsfield credits for 10 finished ads. That included iterations at the launch rate. Your total depends on the current rate, clip lengths and retakes. Ad spend and Claude costs are separate.

If you only do one thing today, take a phrase from a real review and turn it into a 10-second Muse Video 2 ad. Then connect Claude Code to Higgsfield and give it your product URL.

<https://higgsfield.ai/meta-muse/video-2>

<https://higgsfield.ai/mcp>

BUILD YOUR FIRST AD BRIEF WITH CLAUDE CODE
Connect Higgsfield MCP

<https://higgsfield.ai/mcp>
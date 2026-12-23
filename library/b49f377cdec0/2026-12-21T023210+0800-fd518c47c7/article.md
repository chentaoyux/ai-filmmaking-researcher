# How I Built an 11v11 Football Game in Unreal Engine 5 With Claude and Higgsfield

https://higgsfield.ai/@tikoco/blogs/how-i-built-an-11v11-football-game-in-unreal-engine-5-with-claude-and-higgsfield

Use promo code HIGGSGIFT_75 for up to 75% off an eligible Higgsfield plan. Apply promo code and check your discount at checkout.

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

I built a stadium with over 30,000 seats. Then I looked at the crowd and realized I’d put the same guy in every single one.

I’m Tikoco. Higgsfield sponsored this build. I used Claude to make an 11v11 football game in Unreal Engine 5 and Higgsfield to make the players, crowd, sounds and trailer. You can start with one player, one ball and a shot that makes the net move.

### Download the free football-game-art Claude skill

It walks you through the build one piece at a time, from the first stadium sketch to the trailer. It includes prompts adapted from the video and ways to fix the parts that went wrong.

football-game-art.zip
ZIP

Add the ZIP to Claude as a custom skill and enable it. You can also follow along by copying the prompts below, one at a time. The skill is free. Generating assets uses Higgsfield credits.

<https://support.claude.com/en/articles/12512198-how-to-create-custom-skills>

## Connect Higgsfield to Claude

Open Higgsfield MCP, choose Connect to Claude, sign in and approve the connection. Open a chat with Higgsfield enabled and ask Claude which Higgsfield tools it can see.

<https://higgsfield.ai/mcp?tab=claude>

CONNECT HIGGSFIELD MCP IN CLAUDE

Then recreate the workflow

Connect MCP

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/be2c4.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/54ec6.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/39792.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/07bf8.svg>)

I used a Claude session that could work on my Unreal project. The Higgsfield connection handles media. For game changes, give Claude access to a working copy of your UE5 project or ask it for steps you can follow in the editor. Keep using that same chat so it has your references.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3NHOymNqPoDlrteJ9nHsHMHBQOJ/cbc797d8-94e3-4541-b9ae-7a33d304eb69.mp4>)




The finished Happy Wan trailer.

## 1. Walk out of the tunnel

The first version looked horrible. Perfect. All I wanted to know was whether I could walk through the tunnel and see the pitch from the stands.

### Set the ground rules

~~~text
Use the football-game-art skill if it’s enabled. Start with the setup check only. Check which parts of my UE5 project and which Higgsfield tools you can access. If you can’t edit Unreal, give me the steps to do it and ask for a screenshot.
Use Higgsfield for art, sound and video. Invent the players, clubs, crests and sponsors. Save each approved reference, setting and cost. Before every paid generation, quote the credit cost and wait for my approval. Work one step at a time.
~~~

<https://claude.ai/new?q=Use%20the%20football-game-art%20skill%20if%20it%E2%80%99s%20enabled.%20Start%20with%20the%20setup%20check%20only.%20Check%20which%20parts%20of%20my%20UE5%20project%20and%20which%20Higgsfield%20tools%20you%20can%20access.%20If%20you%20can%E2%80%99t%20edit%20Unreal%2C%20give%20me%20the%20steps%20to%20do%20it%20and%20ask%20for%20a%20screenshot.%0AUse%20Higgsfield%20for%20art%2C%20sound%20and%20video.%20Invent%20the%20players%2C%20clubs%2C%20crests%20and%20sponsors.%20Save%20each%20approved%20reference%2C%20setting%20and%20cost.%20Before%20every%20paid%20generation%2C%20quote%20the%20credit%20cost%20and%20wait%20for%20my%20approval.%20Work%20one%20step%20at%20a%20time.&model=claude-fable-5-2>

### Block out the ground

~~~text
In a new test level, build a plain gray football stadium from simple shapes. Use a 105 × 68 m pitch as a starting point. Include a player tunnel, touchlines, stepped stands and space for dugouts. Add a human-sized placeholder. Show me the walk out of the tunnel and a high sideline view. Stop before adding art.
~~~

<https://claude.ai/new?q=In%20a%20new%20test%20level%2C%20build%20a%20plain%20gray%20football%20stadium%20from%20simple%20shapes.%20Use%20a%20105%20%C3%97%2068%20m%20pitch%20as%20a%20starting%20point.%20Include%20a%20player%20tunnel%2C%20touchlines%2C%20stepped%20stands%20and%20space%20for%20dugouts.%20Add%20a%20human-sized%20placeholder.%20Show%20me%20the%20walk%20out%20of%20the%20tunnel%20and%20a%20high%20sideline%20view.%20Stop%20before%20adding%20art.&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NHOymNqPoDlrteJ9nHsHMHBQOJ%2F29dfbf8b-1e87-4dea-9fee-910aa64cc2b9.jpg&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NHOymNqPoDlrteJ9nHsHMHBQOJ%2F76befa14-0558-4c28-8548-6fdaa253a3c4.jpg&w=1280&q=85>)

Same ground, same view. On the left I’m checking scale. On the right I’m checking whether the pieces fit together.

## 2. Get one section of the stands right

I gave Higgsfield a screenshot of the gray stadium. That gave me a picture I could keep coming back to every time I needed a new part.

### Turn the screenshot into a reference

~~~text
Take a clean screenshot from pitch level facing the main stand or ask me to attach it. Use it in Higgsfield to propose one finished stadium image. Keep the pitch, stand heights, camera and tunnel opening in place. Add blue and yellow seating, glass dugouts, hospitality boxes and floodlights. Keep the seats visible. Show me the result before making any pieces.
~~~

<https://claude.ai/new?q=Take%20a%20clean%20screenshot%20from%20pitch%20level%20facing%20the%20main%20stand%20or%20ask%20me%20to%20attach%20it.%20Use%20it%20in%20Higgsfield%20to%20propose%20one%20finished%20stadium%20image.%20Keep%20the%20pitch%2C%20stand%20heights%2C%20camera%20and%20tunnel%20opening%20in%20place.%20Add%20blue%20and%20yellow%20seating%2C%20glass%20dugouts%2C%20hospitality%20boxes%20and%20floodlights.%20Keep%20the%20seats%20visible.%20Show%20me%20the%20result%20before%20making%20any%20pieces.&model=claude-fable-5-2>

### Build a reusable stadium kit

~~~text
Use the approved image to plan separate pieces for one row of seats, stairs, a rail, one glass dugout, a box, a floodlight and a strip of fictional ads. Show dimensions and any generation costs first. Assemble one test section in Unreal. Inspect it from the tunnel and the broadcast camera. Once I approve it, repeat the section around the pitch using instances where practical.
~~~

<https://claude.ai/new?q=Use%20the%20approved%20image%20to%20plan%20separate%20pieces%20for%20one%20row%20of%20seats%2C%20stairs%2C%20a%20rail%2C%20one%20glass%20dugout%2C%20a%20box%2C%20a%20floodlight%20and%20a%20strip%20of%20fictional%20ads.%20Show%20dimensions%20and%20any%20generation%20costs%20first.%20Assemble%20one%20test%20section%20in%20Unreal.%20Inspect%20it%20from%20the%20tunnel%20and%20the%20broadcast%20camera.%20Once%20I%20approve%20it%2C%20repeat%20the%20section%20around%20the%20pitch%20using%20instances%20where%20practical.&model=claude-fable-5-2>

My first pass had squashed pieces and paint that looked like someone had stretched it across the wall. If yours does too, try this before spending credits on another image.

### Repair one bad section

~~~text
Keep the approved design. Compare the bad section with the reference. Check each mesh’s scale, the texture aspect ratio and how the paint maps onto the surface. Fix one section and show a before and after from the same camera. Reuse that fix only on pieces with the same issue.
~~~

<https://claude.ai/new?q=Keep%20the%20approved%20design.%20Compare%20the%20bad%20section%20with%20the%20reference.%20Check%20each%20mesh%E2%80%99s%20scale%2C%20the%20texture%20aspect%20ratio%20and%20how%20the%20paint%20maps%20onto%20the%20surface.%20Fix%20one%20section%20and%20show%20a%20before%20and%20after%20from%20the%20same%20camera.%20Reuse%20that%20fix%20only%20on%20pieces%20with%20the%20same%20issue.&model=claude-fable-5-2>

## 3. Score a goal before you build a squad

I could shoot pretty early on. The pitch still looked flat, though. The first time the net actually moved when I scored, I had to go back and look at it up close.

### Test a shot

~~~text
Give one controllable mannequin a ball and add two goals. Implement dribbling, aim, shooting, a goal-line check and a reset. Use a high sideline camera that follows play smoothly. Test one shot inside the post and one just wide. Only the first should count, and it should count once.
~~~

<https://claude.ai/new?q=Give%20one%20controllable%20mannequin%20a%20ball%20and%20add%20two%20goals.%20Implement%20dribbling%2C%20aim%2C%20shooting%2C%20a%20goal-line%20check%20and%20a%20reset.%20Use%20a%20high%20sideline%20camera%20that%20follows%20play%20smoothly.%20Test%20one%20shot%20inside%20the%20post%20and%20one%20just%20wide.%20Only%20the%20first%20should%20count%2C%20and%20it%20should%20count%20once.&model=claude-fable-5-2>

### Make the goal feel real

~~~text
Add close-up blades of grass that fade to a cheaper surface at broadcast distance. Make the net flex where the ball hits, settle and reset. Add a pitch-side camera, a VAR monitor, water bottles and a photographer’s long lens outside the field of play. Show a low replay and check that the props don’t affect ball collisions.
~~~

<https://claude.ai/new?q=Add%20close-up%20blades%20of%20grass%20that%20fade%20to%20a%20cheaper%20surface%20at%20broadcast%20distance.%20Make%20the%20net%20flex%20where%20the%20ball%20hits%2C%20settle%20and%20reset.%20Add%20a%20pitch-side%20camera%2C%20a%20VAR%20monitor%2C%20water%20bottles%20and%20a%20photographer%E2%80%99s%20long%20lens%20outside%20the%20field%20of%20play.%20Show%20a%20low%20replay%20and%20check%20that%20the%20props%20don%E2%80%99t%20affect%20ball%20collisions.&model=claude-fable-5-2>

### Play 11v11 on a controller

~~~text
Build two teams of ten outfield mannequins and one goalkeeper each. Add formations, marking, a keeper who tracks the ball, a match clock, live score and kickoffs. Map movement, aim, short pass, lob, through ball, shot, player switch and slide tackle to a gamepad. Show me the buttons. Keep keyboard controls available. Let me play a minute before changing the models.
~~~

<https://claude.ai/new?q=Build%20two%20teams%20of%20ten%20outfield%20mannequins%20and%20one%20goalkeeper%20each.%20Add%20formations%2C%20marking%2C%20a%20keeper%20who%20tracks%20the%20ball%2C%20a%20match%20clock%2C%20live%20score%20and%20kickoffs.%20Map%20movement%2C%20aim%2C%20short%20pass%2C%20lob%2C%20through%20ball%2C%20shot%2C%20player%20switch%20and%20slide%20tackle%20to%20a%20gamepad.%20Show%20me%20the%20buttons.%20Keep%20keyboard%20controls%20available.%20Let%20me%20play%20a%20minute%20before%20changing%20the%20models.&model=claude-fable-5-2>

I could barely aim on keyboard, so I plugged in my controller. Try passing across midfield now. You’ll spot bad controls a lot faster when you’re playing.

## 4. Make one player who can actually kick

My clubs were Marea and Niebla. One side wore blue and yellow, the other white and black. I wanted to be able to tell who I was passing to from way up in the stands.

### Design both clubs and one player

~~~text
Design two fictional clubs with original crests, front and back kit views and distinct goalkeeper colors. Use blue shirts with yellow shorts for the home team and white shirts with black shorts for the visitors.
For the base model, make one fictional adult footballer in a strict A-pose. Front view, full body, fingers clear of the hips, boots visible, flat light, plain light gray background, no ball. Use different solid colors for the shirt, trim, shorts and socks so I can recolor them later.
~~~

<https://claude.ai/new?q=Design%20two%20fictional%20clubs%20with%20original%20crests%2C%20front%20and%20back%20kit%20views%20and%20distinct%20goalkeeper%20colors.%20Use%20blue%20shirts%20with%20yellow%20shorts%20for%20the%20home%20team%20and%20white%20shirts%20with%20black%20shorts%20for%20the%20visitors.%0AFor%20the%20base%20model%2C%20make%20one%20fictional%20adult%20footballer%20in%20a%20strict%20A-pose.%20Front%20view%2C%20full%20body%2C%20fingers%20clear%20of%20the%20hips%2C%20boots%20visible%2C%20flat%20light%2C%20plain%20light%20gray%20background%2C%20no%20ball.%20Use%20different%20solid%20colors%20for%20the%20shirt%2C%20trim%2C%20shorts%20and%20socks%20so%20I%20can%20recolor%20them%20later.&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NHOymNqPoDlrteJ9nHsHMHBQOJ%2F06e16180-5dd6-40c6-8182-72a8ef992de6.jpg&w=1280&q=85>)

The pink shirt and green shorts make it easy to see where the club colors will go.

### Rig one model and check the animations

~~~text
Use the approved A-pose with a supported Higgsfield image-to-3D model. Start around 1.80 m and 8,000 triangles if supported. Enable rigging and export a GLB. Check the animation library for a run, kick, slide tackle, jump, celebration and keeper dive. Quote the costs before generating anything.
In UE5, import one skeletal mesh. Put compatible animation clips on that skeleton without duplicating the mesh. Compare the player against a 1 m cube. Play the run, kick and dive in slow motion. Check foot sliding, ball contact and the keeper’s landing before making the squad.
~~~

<https://claude.ai/new?q=Use%20the%20approved%20A-pose%20with%20a%20supported%20Higgsfield%20image-to-3D%20model.%20Start%20around%201.80%20m%20and%208%2C000%20triangles%20if%20supported.%20Enable%20rigging%20and%20export%20a%20GLB.%20Check%20the%20animation%20library%20for%20a%20run%2C%20kick%2C%20slide%20tackle%2C%20jump%2C%20celebration%20and%20keeper%20dive.%20Quote%20the%20costs%20before%20generating%20anything.%0AIn%20UE5%2C%20import%20one%20skeletal%20mesh.%20Put%20compatible%20animation%20clips%20on%20that%20skeleton%20without%20duplicating%20the%20mesh.%20Compare%20the%20player%20against%20a%201%20m%20cube.%20Play%20the%20run%2C%20kick%20and%20dive%20in%20slow%20motion.%20Check%20foot%20sliding%2C%20ball%20contact%20and%20the%20keeper%E2%80%99s%20landing%20before%20making%20the%20squad.&model=claude-fable-5-2>

My striker’s kick was a little stiff, and my goalkeeper’s dive was… something else. Watch the frame where the boot meets the ball before you give that kick to every player.

### Fill the pitch and the stands

~~~text
Keep the tested skeleton. Vary haircuts, faces and skin tones across both squads. Apply the approved kits and check team colors at broadcast distance.
For the crowd, make a few different fictional supporters in both club colours as low-poly 3D models with a skeleton and a cheer. Place copies seat by seat, mix them so neighbours don't match, and make sure they all face the pitch. Have the home or away fans stand and raise their arms when their team scores. Check the stands from the broadcast camera for obvious repeats.
~~~

<https://claude.ai/new?q=Keep%20the%20tested%20skeleton.%20Vary%20haircuts%2C%20faces%20and%20skin%20tones%20across%20both%20squads.%20Apply%20the%20approved%20kits%20and%20check%20team%20colors%20at%20broadcast%20distance.%0AFor%20the%20crowd%2C%20make%20a%20few%20different%20fictional%20supporters%20in%20both%20club%20colours%20as%20low-poly%203D%20models%20with%20a%20skeleton%20and%20a%20cheer.%20Place%20copies%20seat%20by%20seat%2C%20mix%20them%20so%20neighbours%20don%27t%20match%2C%20and%20make%20sure%20they%20all%20face%20the%20pitch.%20Have%20the%20home%20or%20away%20fans%20stand%20and%20raise%20their%20arms%20when%20their%20team%20scores.%20Check%20the%20stands%20from%20the%20broadcast%20camera%20for%20obvious%20repeats.&model=claude-fable-5-2>

My first crowd was one fan copied into every seat. Mixing five different fans seat by seat fixed it.

## 5. Tell Claude exactly why you lost the ball

Short passes worked. Long ones kept missing my teammates, and when I lobbed the ball I had no idea where to run. Here’s the feedback I’d give Claude.

~~~text
Keep the short pass unchanged. For long passes, use my aim and power to choose a teammate, then lead their run. For a lob, draw a small ring at the predicted first landing point and clear it on contact. Add a standing tackle that needs good timing and range. Test a moving receiver, a cross-field lob and a missed tackle.
~~~

<https://claude.ai/new?q=Keep%20the%20short%20pass%20unchanged.%20For%20long%20passes%2C%20use%20my%20aim%20and%20power%20to%20choose%20a%20teammate%2C%20then%20lead%20their%20run.%20For%20a%20lob%2C%20draw%20a%20small%20ring%20at%20the%20predicted%20first%20landing%20point%20and%20clear%20it%20on%20contact.%20Add%20a%20standing%20tackle%20that%20needs%20good%20timing%20and%20range.%20Test%20a%20moving%20receiver%2C%20a%20cross-field%20lob%20and%20a%20missed%20tackle.&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NHOymNqPoDlrteJ9nHsHMHBQOJ%2F2c847d5e-be68-4fb7-b7a6-aeb864f4d949.jpg&w=1280&q=85>)

See the ring under my player? That’s where the lob comes down, so I can start running there while the ball is still in the air.

## 6. Make the whistle sound like football

The first whistle sounded like a basketball shoe. The full-time whistle sounded like a tennis match. Claude can’t hear, so I listened and picked. When the sound model kept missing, Claude had Higgsfield make short videos of a referee blowing a whistle, a boot kicking a ball and a ball hitting the net, and kept only the sound. That’s when it finally sounded like football.

~~~text
List every sound event in the match: kick-off whistle, full-time whistle, pass, shot, net, post, crowd loop, goal roar and groan. Quote the cost, then make a few options for each one and put them on one page where I can listen and pick. Describe the sound itself in every prompt and never name another sport.
If the sound model keeps getting it wrong, use Happy Wan instead: make short clips of the real thing (a referee blowing one whistle blast, a boot striking a ball, a ball hitting the net) and keep only their audio.
For the commentary, audition a few voices on one goal call first. I want a fast, excited football commentator who screams the goals. Make the full set of lines in the voice I pick and keep one goal call for the trailer. Trigger the chosen sounds in Unreal and test that one goal produces one call over the crowd.
~~~

<https://claude.ai/new?q=List%20every%20sound%20event%20in%20the%20match%3A%20kick-off%20whistle%2C%20full-time%20whistle%2C%20pass%2C%20shot%2C%20net%2C%20post%2C%20crowd%20loop%2C%20goal%20roar%20and%20groan.%20Quote%20the%20cost%2C%20then%20make%20a%20few%20options%20for%20each%20one%20and%20put%20them%20on%20one%20page%20where%20I%20can%20listen%20and%20pick.%20Describe%20the%20sound%20itself%20in%20every%20prompt%20and%20never%20name%20another%20sport.%0AIf%20the%20sound%20model%20keeps%20getting%20it%20wrong%2C%20use%20Happy%20Wan%20instead%3A%20make%20short%20clips%20of%20the%20real%20thing%20(a%20referee%20blowing%20one%20whistle%20blast%2C%20a%20boot%20striking%20a%20ball%2C%20a%20ball%20hitting%20the%20net)%20and%20keep%20only%20their%20audio.%0AFor%20the%20commentary%2C%20audition%20a%20few%20voices%20on%20one%20goal%20call%20first.%20I%20want%20a%20fast%2C%20excited%20football%20commentator%20who%20screams%20the%20goals.%20Make%20the%20full%20set%20of%20lines%20in%20the%20voice%20I%20pick%20and%20keep%20one%20goal%20call%20for%20the%20trailer.%20Trigger%20the%20chosen%20sounds%20in%20Unreal%20and%20test%20that%20one%20goal%20produces%20one%20call%20over%20the%20crowd.&model=claude-fable-5-2>

## 7. Try my three challenges

Can you string passes together? Can you score from a through ball? Can you win a penalty shootout?

~~~text
Add a penalty mode where I alternate between taking the kick and controlling the keeper. Start with five kicks each, allow an early win if the other team can’t catch up, then play sudden death in pairs. Test a save, a miss off the post and a tie after five. Separately, give me switches for night lighting, rain, wet pitch reflections and a first-person camera. Keep the day setup intact.
~~~

<https://claude.ai/new?q=Add%20a%20penalty%20mode%20where%20I%20alternate%20between%20taking%20the%20kick%20and%20controlling%20the%20keeper.%20Start%20with%20five%20kicks%20each%2C%20allow%20an%20early%20win%20if%20the%20other%20team%20can%E2%80%99t%20catch%20up%2C%20then%20play%20sudden%20death%20in%20pairs.%20Test%20a%20save%2C%20a%20miss%20off%20the%20post%20and%20a%20tie%20after%20five.%20Separately%2C%20give%20me%20switches%20for%20night%20lighting%2C%20rain%2C%20wet%20pitch%20reflections%20and%20a%20first-person%20camera.%20Keep%20the%20day%20setup%20intact.&model=claude-fable-5-2>

I scored from a through ball. I’m pretty sure my striker was offside, so check that rule in your build before you celebrate. Then I went to sudden death and lost 11–10 in my own game.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NHOymNqPoDlrteJ9nHsHMHBQOJ%2F84428578-3909-418b-8d73-fc941ed79bd8.jpg&w=1280&q=85>)

The night match under the floodlights. Switch to first person and you can see the rain coming down past the stands.

## 8. Turn the match into a trailer

I wanted to recognize my stadium the second the trailer started. I had Claude grab screenshots of the game and write the shots out first. I asked for a video game reveal trailer, not something that looks like live TV.

### Plan the four shots

~~~text
Take four clean screenshots of my game: the stadium wide, a player close, a shot on goal and the crowd. Plan a 30-second trailer as a timed shot list with the camera, the action and the sound for each shot. For example:
Open high over the floodlit stadium at night.
The players walk out of the tunnel.
A run, a strike and the ball hitting the net.
The crowd as the goal call peaks.
Show me the references, chosen commentary take and shot list. Stop here for review.
~~~

<https://claude.ai/new?q=Take%20four%20clean%20screenshots%20of%20my%20game%3A%20the%20stadium%20wide%2C%20a%20player%20close%2C%20a%20shot%20on%20goal%20and%20the%20crowd.%20Plan%20a%2030-second%20trailer%20as%20a%20timed%20shot%20list%20with%20the%20camera%2C%20the%20action%20and%20the%20sound%20for%20each%20shot.%20For%20example%3A%0AOpen%20high%20over%20the%20floodlit%20stadium%20at%20night.%0AThe%20players%20walk%20out%20of%20the%20tunnel.%0AA%20run%2C%20a%20strike%20and%20the%20ball%20hitting%20the%20net.%0AThe%20crowd%20as%20the%20goal%20call%20peaks.%0AShow%20me%20the%20references%2C%20chosen%20commentary%20take%20and%20shot%20list.%20Stop%20here%20for%20review.&model=claude-fable-5-2>

### Generate the approved cut

~~~text
Use Happy Wan through Higgsfield for one continuous trailer generation with the approved shot list. Use my stadium and match screenshots, player reference and chosen commentary audio. Preserve the stadium, kit colors and player appearance throughout. Make it a video game reveal trailer with Unreal Engine game graphics, not live action: quick cuts, trailer music and the commentator screaming the goal. No text, captions, score overlay or end card.
Target 1080p, 16:9 and sound on. Confirm which inputs and settings the model supports, show the credit cost and wait for my approval before generating. If an input is unsupported, explain the alternative first.
~~~

<https://claude.ai/new?q=Use%20Happy%20Wan%20through%20Higgsfield%20for%20one%20continuous%20trailer%20generation%20with%20the%20approved%20shot%20list.%20Use%20my%20stadium%20and%20match%20screenshots%2C%20player%20reference%20and%20chosen%20commentary%20audio.%20Preserve%20the%20stadium%2C%20kit%20colors%20and%20player%20appearance%20throughout.%20Make%20it%20a%20video%20game%20reveal%20trailer%20with%20Unreal%20Engine%20game%20graphics%2C%20not%20live%20action%3A%20quick%20cuts%2C%20trailer%20music%20and%20the%20commentator%20screaming%20the%20goal.%20No%20text%2C%20captions%2C%20score%20overlay%20or%20end%20card.%0ATarget%201080p%2C%2016%3A9%20and%20sound%20on.%20Confirm%20which%20inputs%20and%20settings%20the%20model%20supports%2C%20show%20the%20credit%20cost%20and%20wait%20for%20my%20approval%20before%20generating.%20If%20an%20input%20is%20unsupported%2C%20explain%20the%20alternative%20first.&model=claude-fable-5-2>

The whole project took me about 18 hours and 1,450 Higgsfield credits. Your total will depend on what you make and how often you retry. Check your discount with promo code HIGGSGIFT_75 before choosing a plan.

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

If you’ve got one evening, try the tunnel, one player and one shot. When the ball hits the net, watch it back from pitch level. That’s the clip I’d love to see from your game.

CONNECT HIGGSFIELD MCP IN CLAUDE

Then recreate the workflow

Connect MCP

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/be2c4.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/54ec6.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/39792.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/07bf8.svg>)

SAVE UP TO 75% ON AN ELIGIBLE HIGGSFIELD PLAN
Apply HIGGSGIFT_75

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>
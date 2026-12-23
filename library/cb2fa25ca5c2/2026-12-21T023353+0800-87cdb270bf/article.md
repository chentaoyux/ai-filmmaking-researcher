# Why Your AI Film Feels Like a Slideshow (And the Two Words That Fix It)

https://higgsfield.ai/@curtisgray/blogs/why-your-ai-film-feels-like-a-slideshow-and-the-two-words-that-fix-it

You've seen it. Maybe you've made it. Twelve gorgeous clips. Perfect light, great faces, a camera move that would cost a real crew a day. And the whole thing plays like a slideshow.




Shot. And then a shot. And then another shot.




Most of us blame the model. The faces drift, the clips don't join, the motion resets. Some of that is real. But most of the time, the problem isn't in the generations. It's in the story underneath them. The clips are joined by "and then," and an audience can feel "and then" from the back row.




I'm making Return to Earth, a weird-west series that takes place in the year 3086. Every episode runs through one check before I spend a single credit. It's two words long.




But. Therefore.




### Get the skill: run this pass on your own script

I turned this whole method into a Claude skill. Download it below.

scene-pass-check.skill
SKIL




/scene-pass-check Run a scene check on the current screenplay / script / dialogue.




Add it to Claude as a skill, then type /scene-pass-check and paste your material or attach the file. It works on almost anything: a full script, an episode outline, a beat list, a single scene, a dialogue exchange, or a shotlist of clips. Screenplay files work too (.pdf, .docx, .txt, .md, .fountain).




The skill can work inside a Claude chat session, find artifacts with your screenplay, and even review uploaded files or pasted text. What's my choice? Build an artifact with your screenplay, scenes, or dialogue, then ask the skill to run a pass on that. 




It works out what one beat means for your material (a scene, a line of dialogue or a single clip). Then it labels every gap BUT, THEREFORE or AND THEN, flags the faults, and gives you fixes written as actual beats, not advice.




There are three modes:

Full: /scene-pass-check

This is the default and the whole report. You get:

- the spine of the scene (who wants what, and what's in the way)
- a beat table with every gap labelled
- the faults, ranked from what breaks the story to what just sags
- two or three fix options for each fault
- the repaired chain, written out with BUT and THEREFORE

Use it when you're working on a scene properly.




Quick: /scene-pass-check quick

Just the beat table and the top 3 faults. It's a fast check before you spend credits, or when you want to know where a scene is weak without the full breakdown.




Rewrite: /scene-pass-check rewrite

Everything in the full report, then it rewrites the scene in screenplay format with the strongest fixes applied. It keeps your events, your world and as much of your dialogue as it can, and only changes the joins.




What would I do? Run it on the outline before you write pages, and on pages before you write prompts. The earlier you catch an "and then," the cheaper it is to fix.

---

## The rule in 60 seconds

This comes from Trey Parker and Matt Stone, the South Park creators. Their rule: between any two beats of your story, you should be able to say but or therefore. If the only word that fits is "and then," the beats aren't connected. You've got a list, not a story.




Connector

	

What it means

	

What the audience feels




BUT

	

Something pushes back: an obstacle, a refusal, a surprise, a success with a catch

	

Tension, curiosity




THEREFORE

	

The next beat happens because of the last one, ideally because a character chose it

	

Momentum, inevitability




AND THEN

	

Only time links the beats

	

Drift. A lecture. A slideshow.




Two things people get wrong about it.




First, the words are the test, not the fix. Writing "but" into your script changes nothing. What the words measure is cause, conflict and choice: did this beat happen because of the last one, and did a character decide something?




Second, you need both. All "therefore" and nothing resists; it's a straight line to the ending. All "but" and it's chaos. The engine is: a character wants something and acts, but something pushes back, therefore they choose a new action, and every time it costs a little more.

---

## Why this matters more for AI video

A film crew shoots continuous coverage. An editor has hours of footage to find the cut.




We don't. Every clip is generated alone. Seedance gives me up to 30 seconds, and then the next generation starts from nothing. If clip 4 has no reason to follow clip 3, there is nothing holding them together. The joins show.




Here's the trick that changed how I prompt: end every clip on a turn, and start the next clip on its consequence.




A clip that ends on a turn (a door opening, a line nobody wanted to hear, a hand reaching for a gun) creates a question. The next clip answers it. When the cut lands on cause and effect, the viewer's brain fills the gap for you. Small drift in a face or a costume stops mattering, because the audience is busy wanting to know what happens next.




Cut on "and then," and every tiny inconsistency is on display, because there's nothing else to look at.

---

## A real example: my Episode 2 cold open

Here's my first plan for the cold open of Return to Earth Episode 2, exactly as I wrote it in my notes. Three siblings in a frontier town called Huntly, Marco, Kyana and Harley, have caught Harkin, the man who killed their little sister, Prim.




- The siblings drag Harkin to an abandoned church.
- They hang him.
- They set the church on fire.
- They ride off before he dies.
- A roaming spirit drifts in and takes Harkin's body.
- Harkin revives.
- He raises the corpses in the cemetery.
- He hunts the three siblings.

Sounds like a great cold open, right? Hanging, fire, the dead rising. Now read it with the connectors in the gaps:




#

	

Beat

	

Gap to next

	

Problem




1

	

Siblings drag Harkin to the church

	

THEREFORE

	

Fine: revenge for Prim




2

	

They hang him

	

AND THEN

	

Nobody resists. Harkin doesn't even fight.




3

	

They burn the church

	

AND THEN

	

Why burn it? No reason on screen.




4

	

They ride off before he dies

	

AND THEN

	

Why leave? Nobody chose that; the writer needed them gone.




5

	

A spirit takes his body

	

THEREFORE

	

Allowed: luck can create problems




6

	

Harkin revives

	

AND THEN

	

—




7

	

He raises the dead

	

AND THEN

	

Why these corpses? Why does a spirit care about them?




8

	

He hunts the siblings

	

—

	

Why them? It's not his grudge.




Five "and thens" in eight beats. And the first four beats have zero BUTs: the siblings walk through their revenge with nothing in their way. The scene looks violent, but dramatically nothing is happening. It's four clips of people doing chores.

---

## What the pass found

Nothing resists for four beats. The siblings get everything they want, instantly. No tension, no scene. This is the most common fault I see in AI scripts: the action is big, but nobody says no.




A fake "therefore." Burning the church looks like a consequence of the hanging. It isn't. Nothing in the hanging causes the fire.




The writer's hand. The siblings ride off before Harkin dies because the plot needs the body unattended for the spirit. No character wanted that. Audiences can't name this fault, but they feel it.




A hunt with no motive. A spirit with no history has no reason to go after these three people.




One thing that isn't a fault: the spirit showing up by chance. That's the coincidence rule. Luck can create a problem. Luck should never solve one. A random spirit turning their revenge into a nightmare is fair. A random map that solves the mystery isn't.

---

## The fix: keep the events, fix the joins

I didn't change a single event. Same church, same rope, same fire, same dead rising. I only changed why each beat happens and who chose it:

The siblings drag Harkin to the church. THEREFORE they hang him for Prim.

BUT Harkin doesn't beg. He tells them why he did it: a life for a life, to bring his own dead daughter back. And she'll come back. They all come back.

THEREFORE Kyana wants him gone, all of him. She torches the church so there's nothing left to bury.

BUT Harley, the youngest, won't leave until it's over.

THEREFORE Marco makes the call: let the fire finish it. They ride. Nobody watches him die.

BUT something finds him before the fire does. A roaming spirit takes the body.

THEREFORE Harkin opens his eyes, and the spirit has every one of his memories: their faces, their names, his grudge.

THEREFORE it raises the dead in the churchyard to hunt the three people who put him there.

Read it out loud. You can't stop halfway. Every beat leans into the next one.




Look at what changed:

- Harkin's line is a BUT. It costs the siblings their certainty, and it plants the idea of the dead coming back, which the end of the scene pays off.
- Burning the church is now a choice with a reason: Kyana wants nothing of him left.
- Leaving is now a decision, and a mistake. Marco chose not to watch. That's the crack the spirit gets through. The siblings caused their own nightmare.
- The hunt has a motive. In my world, a spirit keeps its vessel's memories. Harkin's grudge becomes the monster's map.

---

## Turning the chain into clips

This is where it pays off on Higgsfield. Each link in the chain becomes a clip, and each clip ends on the turn the next one picks up:




Clip

	

Opens on

	

Ends on (the turn)




1

	

Harkin dragged up the church path

	

The noose drops over his head




2

	

Harkin on the rope, calm

	

His line: "They all come back."




3

	

Kyana's face reacting

	

She throws the torch




4

	

Harley refusing to mount up

	

Marco: "Let the fire finish it."




5

	

Riders leaving, church burning behind them

	

A red light falls toward the rope




6

	

Harkin's eyes open

	

The first grave starts to break




Every cut lands on cause and effect. Clip 3 has to follow clip 2, because clip 2 ended on a line that demands a reaction. That's what hides the seams between generations.




When I write the Seedance prompt for each clip, the last thing I describe is the turn, and the first thing I describe in the next prompt is its consequence. The prompts are linked the same way the beats are.

---

## The 5 faults I see most in AI scripts

- The "and then" gap. Only time connects two clips. Fix: give the second beat a cause in the first.
- The lore dump. Three or more beats of a character explaining the world while nobody pushes back. Fix: make every fact cost something. The listener has to trade for it, challenge it, or the speaker has to be ashamed to say it.
- The lucky fix. A coincidence solves the problem. Fix: let luck create problems, and let characters solve them by choice.
- The passive hero. Things happen to your character; they never decide anything. Fix: rewrite "is taken / is told / is found" as "chooses, expecting something else."
- The reset. The scene ends where it started. Nobody's worse off. Fix: carry a cost into the next scene: an injury, a broken trust, a lost weapon.

---

## Four tests you can run in five minutes

- Read it aloud as one sentence. "This happens, BUT this, THEREFORE this…" Anywhere you stumble is still weak.
- The removal test. Delete a beat. If the next one still makes sense, the beat you deleted wasn't connected.
- The reorder test. If two scenes could swap places with no loss, they aren't causally linked.
- The choice test. For every "therefore," ask: who chose this, and what did they expect would happen? If the answer is "the writer," you've found your problem.

---

## The checklist (before you spend credits)

- I can say the whole scene as one but / therefore sentence.
- Something resists in every scene. Somebody says no.
- Every major beat is a character's choice, not a plot convenience.
-  Coincidences only create problems, never solve them.
- Every piece of lore costs someone something.
- Each clip ends on a turn, and the next clip opens on its consequence.
- The scene ends in a different place than it started.

It's the cheapest fix in AI filmmaking. Fixing the outline costs nothing. Fixing it after forty generations costs a lot.
# How I Kept a 30-Second MAGI-2 Scene in One Room

https://higgsfield.ai/@muhidmedia/blogs/how-i-kept-a-30-second-magi-2-scene-in-one-room

The part I wanted viewers to remember was the room. In this MUHIDMEDIA scene, a man in a pinstripe suit walks into a grand hall with two colleagues. The conversation stops as figures appear between the columns. The camera picks up speed, but the room still feels like the same place.

Settings: MAGI-2 · 30 seconds selected · 1920 × 1080 · 16:9 · five image references.

## Give the camera landmarks

I used the gilded doors for the opening axis, the columns for the reveals, and the checkerboard floor to show where everyone was. The hall reference set the architecture and palette, not the camera angle. That let me move from a frontal walk-and-talk to closer handheld coverage without asking the model to rebuild the room.

## Keep the lighting and the cast legible

The chandeliers and wall sconces explain why a face briefly catches warm light and then falls back into shadow. I used separate references for the lead, both colleagues and the masked cast. The white costume gives the final beat a clear visual focus against the dark walls. I also used the paper left on the floor as a continuity marker in the prompt.

## MAGI-2 direction prompt

~~~text
Create a 30-second cinematic sequence, 16:9. Aim for one continuous handheld camera move. @Image 1 defines the hall only: its marble columns, dark wood walls, chandeliers, gilded doors and black-and-white checkered floor. @Image 2 defines the suited lead. @Image 3 and @Image 4 define his colleagues. @Image 5 defines the masked cast and the contrast between the dark and white costumes.

Opening: backpedal at chest height as the three colleagues walk out of the gilded doors. Hold a centered view long enough for the audience to learn the room. As figures appear between the columns, let the camera glance left and right, then find the lead again. The colleagues exit screen-left; one sheet of paper falls and stays on the floor.

Middle: keep the checkerboard and columns visible between close views. Convey the staged action with foreground occlusion, moving silhouettes and reactions; keep contact off-screen. Do not change the cast, wardrobe or architecture as the camera passes behind people.

Closer: let the figure in white emerge from shadow and briefly slow the camera and motion for emphasis. End on the lead, then let the room and the reflections settle. Warm practical light from chandeliers and sconces; deep shadows between pools of light. No added text or logos.
~~~




## Reusable continuity prompt

~~~text
For a continuous scene, use one reference for architecture and separate references for each character or costume group. Pick three persistent landmarks. Describe the camera position and what it can see at each beat, and specify what stays fixed as it moves. Use one practical lighting setup, keep background objects in place, and check the first, middle and final frames for identity, wardrobe and layout drift.
~~~




For another scene, I’d keep the same principle: give the model a fixed room, a few landmarks and a camera path it can follow.



If this breakdown helped, give it a like.




MORE FROM MUHIDMEDIA
Follow @muhidmedia

<https://higgsfield.ai/@muhidmedia>
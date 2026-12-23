# How I fixed a train that changed between two Kling 4.5 shots

https://higgsfield.ai/@imsemoo294/blogs/the-last-stitch-kling-4-5-train-continuity

I wanted people to worry about a yellow thread snapping under a train. Then I spotted a chimney.

In the opening of The Last Stitch, a red electric train rolls onto a denim bridge. By the time the camera pulls back for the rescue, a steam engine is pulling the coaches.

<https://higgsfield.ai/@imsemoo294/projects/@id__1424030f-6688-4b1b-8811-ad016e9d6202>

Before (top), a steam engine in the rescue shot. After (bottom), the electric cab and wheels rebuilt from the opening.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3NbgiLNeRkK7hm9BZzoZbkQU0pe%2F76a56df6-47c3-4bed-92b7-eddb534fef66.jpg&w=1280&q=85>)

The film runs for 48 seconds. I used Kling 4.5 Preview in text-to-video mode for an eight-second opening and a forty-second rescue. I could see the change in both the 480p drafts and the linked HD renders.

## What I missed in the prompts

I’d specified the red body, single headlamp and yellow stripe twice. Then I read the two prompts side by side. The first asked for one trailing carriage. The second asked for two coaches.

That explains the mismatch in my instructions. It still leaves the chimney a mystery. For the next film, I’d paste the same short description into every shot where the train appears. Here’s the version I’d test.

One short red electric locomotive with a rounded ivory nose, one circular white headlamp and a thin yellow stitched stripe. Two matching red coaches with eight windows each. The train travels from left to right.

## Three frames from the opening

I already had a train I liked. I went back through the HD opening at 24 fps and pulled out three parts, counting frames from zero.

- Frame 0 gave me the wheel.
- Frame 95 gave me the cab.
- Frame 181 gave me a clean view of a coach.

I used Python to assemble the train with fixed distances between the cars. The wheels could still turn independently. As the camera pulled back, I tracked the rail and scaled the train with it. I used FFmpeg for the final edit.

I turned the frame extraction and compositing steps into Stitch Match, a free tool on GitHub. Run the two-second demo, then try it on your own shot. You mark the positions by hand and the tool moves the cutout between them.

<https://github.com/imsemoo/stitch-match>

## The frame that sells the rescue

Try watching just the bottom edge of the front wheel. If a sliver of daylight opens up between it and the rail, the whole train feels weightless.

Then step through the crossing. The yellow stitch has to close the gap before the wheel reaches it. A few frames in the wrong order and you’re watching a train drive through thin air.

The carriage still looks a little soft in the tightest shot. I kept that trade-off. Now, when the camera pulls back, my eye stays on the thread.

Watch the 48-second film on Higgsfield

<https://higgsfield.ai/@imsemoo294/projects/@id__1424030f-6688-4b1b-8811-ad016e9d6202>
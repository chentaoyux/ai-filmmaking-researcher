# Muse Image 2 on Higgsfield: 100 Film Locations From Five Reference Frames

https://higgsfield.ai/@dosymzhan/blogs/muse-image-2-on-higgsfield-100-film-locations-from-five-reference-frames

Muse Image 2 and Muse Video 2 from Meta are now available on Higgsfield. We tested the image model on a job every film needs: building its locations. Five reference frames set the look, and Muse Image 2 returned 100 locations in that look. The workflow and the prompts are below.

0:00 / 0:00

Fourteen of the 100 locations: six by day, eight by night.

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3HTcCo0RcKm5x9CBUVXE2gojNZi/6b4c7d92-b936-4364-bb2e-30be1b676b1c.mp4>)

---

## What's available

- Muse Image 2. An image model that generates and edits. It takes up to 10 reference images in one request.
- Muse Video 2. A video model for clips from 4 to 30 seconds with sound, in vertical, horizontal and square formats.

Both are in the model list on higgsfield.ai and in the Higgsfield MCP.

<https://higgsfield.ai/mcp>

---

## 100 locations from five reference frames

A film's locations have to look like they were shot for one film. With text prompts alone, each frame comes back with its own colour and light, so we set the look with reference frames.

We made five frames: two by day and three by night. Muse Image 2 turned them into 100 locations of one city, 50 by day and 50 by night. All 100 prompts returned an image, each at 3136 by 1344 pixels in 21:9.

Nine of the 50 day locations.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3HTcCo0RcKm5x9CBUVXE2gojNZi%2F05ff03e1-0047-48fd-8b03-3dd45f77b369.jpg&w=1280&q=85>)

Eight of the 50 night locations.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3HTcCo0RcKm5x9CBUVXE2gojNZi%2Fbf78d9ae-63e3-4e15-ab86-96e8dbb2b5b1.jpg&w=1280&q=85>)

---

## Step 1: Make the reference frames

What it does: the reference frames set the film stock, the colour, the lens and the light. Nothing they show has to appear in the final locations.

We made ours in Higgsfield Soul Cinema at 21:9, with an anamorphic lens and 35mm film quality: visible grain, graded colour, soft corners.

<https://higgsfield.ai/ai/image?model=soul-cinematic>

Make at least one frame for each lighting condition. We used two for day and three for night.

The two day reference frames.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3HTcCo0RcKm5x9CBUVXE2gojNZi%2F8f72e6d9-ac79-4951-b40e-2087faf1084d.jpg&w=1280&q=85>)

One of the three night reference frames.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3HTcCo0RcKm5x9CBUVXE2gojNZi%2F9240ba71-1108-4b15-aaf1-b6f32613eea4.jpg&w=1280&q=85>)

---

## Step 2: Ask your AI agent for the locations

What it does: the agent writes one plain sentence for each location, wraps it in the look prompt and runs the generations on Muse Image 2.

You need: an AI agent with the Higgsfield MCP connected and your reference frames.

<https://higgsfield.ai/mcp>

Attach the frames and say what the world is, how many locations you want and which kinds. A request can be this short:

Request · AI agent

Take the look from the attached reference frames. Generate 30 locations of a small desert town on Muse Image 2 through the Higgsfield MCP, 21:9: streets, buildings from outside, rooms inside. No people. Write one plain sentence for each place and use the same look prompt for all of them. Send five places first and show them next to the reference frames before you run the rest.

Check the first five against the reference frames. If the look holds, let the agent run the rest.

---

## Step 3: The prompt behind each frame

What it does: every prompt has the same parts in the same order, so 100 frames keep one look.

- What to take from the references, named trait by trait: film stock, colour, shadows, corners.
- One sentence that says the place and everything in it are new.
- The world: the city, the weather or the hour.
- One plain sentence about the place, with its light.
- "No people anywhere in the frame." when the place should be empty.

The day prompt for a motel courtyard:

Prompt · Muse Image 2

~~~text
Take from the two reference images the way they are photographed and graded, and match it closely: the same grainy 35mm film stock, the same cross-processed colour with warm yellow-orange light and green-teal shadows, the same deep shadows, the same soft vignetted corners. The place and everything in it are new and come from this text. Las Vegas, Nevada, on a dry hot day. The courtyard of an old two-storey motel with a small kidney-shaped pool, turquoise doors and plastic loungers, in flat white midday sun. No people anywhere in the frame.
~~~

<https://higgsfield.ai/ai/image?model=muse_image_2_0&prompt=Take+from+the+two+reference+images+the+way+they+are+photographed+and+graded%2C+and+match+it+closely%3A+the+same+grainy+35mm+film+stock%2C+the+same+cross-processed+colour+with+warm+yellow-orange+light+and+green-teal+shadows%2C+the+same+deep+shadows%2C+the+same+soft+vignetted+corners.+The+place+and+everything+in+it+are+new+and+come+from+this+text.+Las+Vegas%2C+Nevada%2C+on+a+dry+hot+day.+The+courtyard+of+an+old+two-storey+motel+with+a+small+kidney-shaped+pool%2C+turquoise+doors+and+plastic+loungers%2C+in+flat+white+midday+sun.+No+people+anywhere+in+the+frame.>

Settings: aspect ratio 21:9, resolution 2k, the two day reference frames attached.

The motel courtyard this prompt returned.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3HTcCo0RcKm5x9CBUVXE2gojNZi%2F0082c5d1-ea49-4a8a-80e6-d8597153becb.jpg&w=1280&q=85>)

The night set has its own look, written from the three night frames. The prompt for a wedding chapel:

Prompt · Muse Image 2

~~~text
Take from the three reference images the way they are photographed and graded, and match it closely: the same grainy 35mm film stock, the same deep blacks with saturated coloured light from the lamps and signs in the frame, the same long-lens softness, with something dark or out of focus at the edge of the foreground. The place and everything in it are new and come from this text. Las Vegas, Nevada, on a dry night. Inside a 24-hour wedding chapel at night: white pews, plastic roses and an arch of pink neon. No people anywhere in the frame.
~~~

<https://higgsfield.ai/ai/image?model=muse_image_2_0&prompt=Take+from+the+three+reference+images+the+way+they+are+photographed+and+graded%2C+and+match+it+closely%3A+the+same+grainy+35mm+film+stock%2C+the+same+deep+blacks+with+saturated+coloured+light+from+the+lamps+and+signs+in+the+frame%2C+the+same+long-lens+softness%2C+with+something+dark+or+out+of+focus+at+the+edge+of+the+foreground.+The+place+and+everything+in+it+are+new+and+come+from+this+text.+Las+Vegas%2C+Nevada%2C+on+a+dry+night.+Inside+a+24-hour+wedding+chapel+at+night%3A+white+pews%2C+plastic+roses+and+an+arch+of+pink+neon.+No+people+anywhere+in+the+frame.>

Settings: aspect ratio 21:9, resolution 2k, the three night reference frames attached.

The wedding chapel this prompt returned.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3HTcCo0RcKm5x9CBUVXE2gojNZi%2F1d120c35-4919-43f1-96db-8fd3628952dc.jpg&w=1280&q=85>)

---

## One reference frame, 50 more locations

For a second set we used one frame, a pink-tiled room, and took only its lens, film and light. The colours came from the text of each prompt.

The result was 50 locations of a small Midwest town: 25 interiors and 25 exteriors. None of the 50 took the pink of the reference. The diner has turquoise booths and the bowling alley has orange seats, and both look shot through the same lens.

Prompt · Muse Image 2

~~~text
Take from the reference image only the way it is photographed, and match it closely: the same wide anamorphic lens with clearly visible barrel distortion, straight lines curve toward the edges and the image reaches every corner of the frame; the same soft, slightly hazy 35mm film picture with visible grain, low contrast and a gentle glow around windows and lamps; the same soft diffused light without hard shadows. The place, the objects and the colours are new and come from this text. A small town in the American Midwest in a dry late summer. An empty small-town diner with turquoise vinyl booths, a chrome-edged counter and cream walls, lit by soft overcast daylight through the front windows. No people anywhere in the frame.
~~~

<https://higgsfield.ai/ai/image?model=muse_image_2_0&prompt=Take+from+the+reference+image+only+the+way+it+is+photographed%2C+and+match+it+closely%3A+the+same+wide+anamorphic+lens+with+clearly+visible+barrel+distortion%2C+straight+lines+curve+toward+the+edges+and+the+image+reaches+every+corner+of+the+frame%3B+the+same+soft%2C+slightly+hazy+35mm+film+picture+with+visible+grain%2C+low+contrast+and+a+gentle+glow+around+windows+and+lamps%3B+the+same+soft+diffused+light+without+hard+shadows.+The+place%2C+the+objects+and+the+colours+are+new+and+come+from+this+text.+A+small+town+in+the+American+Midwest+in+a+dry+late+summer.+An+empty+small-town+diner+with+turquoise+vinyl+booths%2C+a+chrome-edged+counter+and+cream+walls%2C+lit+by+soft+overcast+daylight+through+the+front+windows.+No+people+anywhere+in+the+frame.>

Settings: aspect ratio 21:9, resolution 2k, one reference frame attached.

The pink-tiled reference frame (white border) and eleven of the 50 locations made with its lens and film.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3HTcCo0RcKm5x9CBUVXE2gojNZi%2Fffdb1f15-46d7-4f3c-9058-0e346e5fd937.jpg&w=1280&q=85>)

---

## What we learned about prompting it

These rules come from more than 1,100 test images.

- Write one plain sentence for each place. It worked better than a paragraph.
- Put the hour and the light in that sentence: "in flat white midday sun", "under soft even fluorescent light".
- Name the look trait by trait: lens, film, light. A short phrase about the reference carried over weakly.
- Leave out the word "cinematic". It gave us a teal-and-orange trailer grade.
- Keep one set of reference frames for each lighting condition, and send each prompt only the frames of its own set.
- Run a few places before the whole set and check them against the reference frames.

---

## From locations to video

The same frames work as reference images in Muse Video 2. Make the locations in Muse Image 2 at the aspect ratio of your video, then pass them to the video model with each shot so the places stay consistent.

A few things helped our video prompts:

- Describe the scene the way you would brief a crew: who is there, where they are, where the light comes from.
- Give actions as verbs in order, and keep the list short.
- Put lines in quotes and say who speaks and in what tone.
- Describe the sound you want.

---

## Where to try it

Open higgsfield.ai, choose Image in the top menu and pick Muse Image 2 from the model list. To run the whole workflow from your AI agent, connect the Higgsfield MCP.

<https://higgsfield.ai/mcp>

BUILD YOUR FILM'S LOCATIONS WITH MUSE IMAGE 2
Connect Higgsfield MCP

<https://higgsfield.ai/mcp>
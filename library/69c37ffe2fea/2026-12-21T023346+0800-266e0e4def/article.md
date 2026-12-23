# HappyWan Build a Brand Marketing Package: From Logo to Product Ads

https://higgsfield.ai/@adilinthewildtempo/blogs/build-a-brand-marketing-package-with-ai-from-logo-to-product-ads

To use AI for marketing in 2027, you only need to learn a few tools and how to use them together. 
In seven steps, we’ll create a logo, brand book, product images, UGC videos, commercials and a website for a streetwear brand. 
We’ll work in Claude with Higgsfield connected and use the latest video model, HappyWan, to turn our products into marketing content.
If you already have a brand, use your own logo and product photos.

## Before you start

Connect Higgsfield to Claude. To get better results, we recommend using the skills below. Add the relevant skill to Claude before starting each step.

<https://higgsfield.ai/mcp>

HF Logo Skill

hf-logo-skill.skill
SKIL

HF Brandbook Skill

hf-brandbook-skill.skill
SKIL

HF Garment Sheets Skill

hf-garment-sheets-skill.skill
SKIL

HF UGC Skill

hf-ugc-skill.skill
SKIL

HF Website Skill

hf-website-skill.skill
SKIL




## Step 1: Logo

Every brand needs a logo, so that’s where we’ll start. I’m building a streetwear brand with a Y2K feel. I ask Claude to come up with names and generate 12 different logo ideas through Higgsfield MCP. Here are some of the results.

hf-logo-skill.skill
SKIL

~~~text
Make me 12 logos in Y2K style. Random names. Use recraft and give me vectors.
~~~

<https://claude.ai/new?q=Make%20me%2012%20logos%20in%20Y2K%20style.%20Random%20names.%20Use%20recraft%20and%20give%20me%20vectors.&model=claude-fable-5-2>

The original concept is a vector. Download its SVG if you want to inspect or refine the paths.

<https://d8j0ntlcm91z4.cloudfront.net/user_3BnfM5IuwlkvxJvJVf8BiSdVPte/hf_20261201_170312_11f97e66-0179-48e7-85c7-e5ac76ae35ef.svg>



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/d997af5f-1b0b-4b46-8bbf-93a84a41a485.webp>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/caf78bef-f0b4-4d7d-a443-6fb068867ab9.webp>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/72c3d88e-16d9-4897-892c-1879e5fa6d28.webp>)

~~~text
Flat vector logo in the style of an early-2000s Y2K sportswear and denim label. Above: an abstract fluid mark of two sweeping horizontal wave shapes with sharp pointed tips, like a stylised splash or wing in motion, solid warm yellow. Below it: the single word "YUZU" in a very wide, extended, geometric techno sans-serif, all capitals, bold, even letter spacing, denim navy blue. Only this one word, spelled exactly Y-U-Z-U. Centered on a plain white background with generous empty margin. No gradients, no shadows, no mockup, no other text.
~~~

<https://claude.ai/new?q=Flat%20vector%20logo%20in%20the%20style%20of%20an%20early-2000s%20Y2K%20sportswear%20and%20denim%20label.%20Above%3A%20an%20abstract%20fluid%20mark%20of%20two%20sweeping%20horizontal%20wave%20shapes%20with%20sharp%20pointed%20tips%2C%20like%20a%20stylised%20splash%20or%20wing%20in%20motion%2C%20solid%20warm%20yellow.%20Below%20it%3A%20the%20single%20word%20%22YUZU%22%20in%20a%20very%20wide%2C%20extended%2C%20geometric%20techno%20sans-serif%2C%20all%20capitals%2C%20bold%2C%20even%20letter%20spacing%2C%20denim%20navy%20blue.%20Only%20this%20one%20word%2C%20spelled%20exactly%20Y-U-Z-U.%20Centered%20on%20a%20plain%20white%20background%20with%20generous%20empty%20margin.%20No%20gradients%2C%20no%20shadows%2C%20no%20mockup%2C%20no%20other%20text.&model=claude-fable-5-2>

I like the YUZU symbol, but it’s too wide. Let’s fix the shape first.

Attach the HF Logo Skill and the original SVG, then send this request in the same Claude chat.

~~~text
Let’s go with the yuzu one. Remove the name, make the icon more compact and clean up the shape with /logo-vector-redraw. Oh and make it black
~~~

<https://claude.ai/new?q=Let%E2%80%99s%20go%20with%20the%20yuzu%20one.%20Remove%20the%20name%2C%20make%20the%20icon%20more%20compact%20and%20clean%20up%20the%20shape%20with%20%2Flogo-vector-redraw.%20Oh%20and%20make%20it%20black&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F00886705-93d6-4471-a236-1464157b8bc0.png&w=1280&q=85>)

Refined HIGZ symbol. Keep the approved artwork as a separate input; later generations should use it rather than inventing a similar mark.

The symbol is ready. Now I ask Claude to try the name HIGZ in 12 fonts.

~~~text
Keep the icon. The name will be HIGZ. Give that to me in 12 fonts. Use recraft again.
~~~

<https://claude.ai/new?q=Keep%20the%20icon.%20The%20name%20will%20be%20HIGZ.%20Give%20that%20to%20me%20in%2012%20fonts.%20Use%20recraft%20again.&model=claude-fable-5-2>

Here’s the Recraft prompt for the version I chose.

~~~text
Flat one-colour vector wordmark, solid black on off-white. Only the single word "HIGZ" in capitals, set in a very wide, extended, ultra-heavy grotesque sans-serif with flat terminals and tight spacing, like a wide extended display grotesk. The word is large, horizontal, centred. Spelled exactly H-I-G-Z, four letters. No symbol, no icon, no frame, no underline, no other text. Perfectly flat, no gradients, no shadows, no texture, wide empty margin.
~~~

<https://claude.ai/new?q=Flat%20one-colour%20vector%20wordmark%2C%20solid%20black%20on%20off-white.%20Only%20the%20single%20word%20%22HIGZ%22%20in%20capitals%2C%20set%20in%20a%20very%20wide%2C%20extended%2C%20ultra-heavy%20grotesque%20sans-serif%20with%20flat%20terminals%20and%20tight%20spacing%2C%20like%20a%20wide%20extended%20display%20grotesk.%20The%20word%20is%20large%2C%20horizontal%2C%20centred.%20Spelled%20exactly%20H-I-G-Z%2C%20four%20letters.%20No%20symbol%2C%20no%20icon%2C%20no%20frame%2C%20no%20underline%2C%20no%20other%20text.%20Perfectly%20flat%2C%20no%20gradients%2C%20no%20shadows%2C%20no%20texture%2C%20wide%20empty%20margin.&model=claude-fable-5-2>

I like option 2. I ask Claude to make it bold and italic, so it leans the same way as the symbol.




~~~text
I like option 2. Make it bold and italic, use /logo-vector-redraw
~~~

<https://claude.ai/new?q=I%20like%20option%202.%20Make%20it%20bold%20and%20italic%2C%20use%20%2Flogo-vector-redraw&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F200c1920-2486-402a-a395-d8ecf589c405.png&w=1280&q=85>)

Finally, I ask Claude to combine the symbol and the name into versions for the website, clothes and labels. Save the symbol and wordmark separately too: we’ll use them as inputs in the next steps.

~~~text
That works. Now put the icon and the word together: in a row, stacked and on a plate
~~~

<https://claude.ai/new?q=That%20works.%20Now%20put%20the%20icon%20and%20the%20word%20together%3A%20in%20a%20row%2C%20stacked%20and%20on%20a%20plate&model=claude-fable-5-2>



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/f9014426-649d-4be9-b70f-d08a539c97cf.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/aeae0bb9-c098-43bd-b20b-4a900c4c70cb.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/c6ab7331-9a7f-4eee-941d-e68ca0275016.png>)

Here are the finished logo layouts.

## Step 2: Brandbook

A brand book is a guide to how your brand should look. It includes the logo, colors, fonts and examples of how to use them.

In the same chat, add HF Brandbook Skill and give Claude the approved wordmark and icon. Ask it to assemble the brand book, then use the result as a reference for the clothes, content and website.

hf-brandbook-skill.skill
SKIL




~~~text
Error while loadingthe media...
Error while loadingthe media...
/hf-brandbook Assemble a brand book based on the logo and the icon: black on grey, cold pale tones, plain grotesque headlines
~~~

<https://claude.ai/new?q=%2Fhf-brandbook%20Assemble%20a%20brand%20book%20based%20on%20the%20logo%20and%20the%20icon%3A%20black%20on%20grey%2C%20cold%20pale%20tones%2C%20plain%20grotesque%20headlines%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fc62d583c-b09a-4e88-835e-6da8a7c0b6a0_resize.jpg%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F8da682cf-9cbc-4cbe-9d45-3f6c5deebbc9_resize.jpg&model=claude-fable-5-2>

brandbook_higz (1).pdf
PDF



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fff5bafee-eb8a-499b-9735-1a40b3e2c8c5.png&w=1280&q=85>)

## Step 3: Test the logo and generate the clothes

Test the identity on a T-shirt, long sleeve and hoodie before expanding the collection. The HIGZ pieces use a vintage, slightly washed finish. The hoodie and long sleeve show front, back and label detail together on white; the selected T-shirt sheet pairs the front with a close-up of its chest print.

hf-garment-sheets-skill.skill
SKIL

My request is one line:

~~~text
/garment-sheet-prompts Generate a t-shirt, a long sleeve and a hoodie, using our brand book. Give them a vintage, slightly washed-out look. Use Seedream 5.5.
~~~

<https://claude.ai/new?q=%2Fgarment-sheet-prompts%20Generate%20a%20t-shirt%2C%20a%20long%20sleeve%20and%20a%20hoodie%2C%20using%20our%20brand%20book.%20Give%20them%20a%20vintage%2C%20slightly%20washed-out%20look.%20Use%20Seedream%205.5.&model=claude-fable-5-2>

Claude reads the skill and writes a full prompt for each piece:




### Washed T-shirt



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F18be7e85-0ac9-4862-aea6-77b10de0a9c6.png&w=1280&q=85>)

~~~text
Error while loadingthe media...
Error while loadingthe media...
Create one photorealistic HIGZ e-commerce product sheet in landscape 16:9, with exactly two equal-width panels on a continuous solid pure-white #FFFFFF canvas. LEFT: complete front of the T-shirt in a straight overhead flat lay, with both sleeves, neckline and bottom hem fully in frame. RIGHT: tight straight-on close-up of the same chest print on the very same garment, with the full flash silhouette and all four letters visible and sharp, surrounded by a narrow margin of navy jersey. Reveal the cotton knit, fine halftone grain and subtle vintage ink cracks. All exposed margins and the gutter are uniform pure white. No rear view, third panel, captions, lines separating panels, backdrop shadows, people or props.

Design an oversized boxy heavyweight short-sleeve tee in washed ink navy, with dropped shoulders, a broad ribbed crew neck, double-needle hems, and subtle fading along the seams. Both sleeves are plain. A small black woven HIGZ neck label sits inside the neckline.

Use input 1 as the exact standalone HIGZ flash and input 2 as the exact HIGZ wordmark. The chest print consists of exactly TWO elements: a large airbrushed metallic flash in steel blue and icy cyan, and one warm-cream HIGZ wordmark layered horizontally across its middle. Give the flash soft elongated highlights and fine halftone grain within the exact supplied silhouette. Keep the exact outlines, cut-ins, letter spacing, slant and proportions. Bare navy fabric surrounds the combined graphic. No circular seal, no badge, no number 26 or any other numbers, no decorative rules, no registration lines, no underline, no arrows, and no additional graphics or text. Match the artwork, garment wash, and lighting across both panels.
~~~

<https://claude.ai/new?q=Create%20one%20photorealistic%20HIGZ%20e-commerce%20product%20sheet%20in%20landscape%2016%3A9%2C%20with%20exactly%20two%20equal-width%20panels%20on%20a%20continuous%20solid%20pure-white%20%23FFFFFF%20canvas.%20LEFT%3A%20complete%20front%20of%20the%20T-shirt%20in%20a%20straight%20overhead%20flat%20lay%2C%20with%20both%20sleeves%2C%20neckline%20and%20bottom%20hem%20fully%20in%20frame.%20RIGHT%3A%20tight%20straight-on%20close-up%20of%20the%20same%20chest%20print%20on%20the%20very%20same%20garment%2C%20with%20the%20full%20flash%20silhouette%20and%20all%20four%20letters%20visible%20and%20sharp%2C%20surrounded%20by%20a%20narrow%20margin%20of%20navy%20jersey.%20Reveal%20the%20cotton%20knit%2C%20fine%20halftone%20grain%20and%20subtle%20vintage%20ink%20cracks.%20All%20exposed%20margins%20and%20the%20gutter%20are%20uniform%20pure%20white.%20No%20rear%20view%2C%20third%20panel%2C%20captions%2C%20lines%20separating%20panels%2C%20backdrop%20shadows%2C%20people%20or%20props.%0A%0ADesign%20an%20oversized%20boxy%20heavyweight%20short-sleeve%20tee%20in%20washed%20ink%20navy%2C%20with%20dropped%20shoulders%2C%20a%20broad%20ribbed%20crew%20neck%2C%20double-needle%20hems%2C%20and%20subtle%20fading%20along%20the%20seams.%20Both%20sleeves%20are%20plain.%20A%20small%20black%20woven%20HIGZ%20neck%20label%20sits%20inside%20the%20neckline.%0A%0AUse%20input%201%20as%20the%20exact%20standalone%20HIGZ%20flash%20and%20input%202%20as%20the%20exact%20HIGZ%20wordmark.%20The%20chest%20print%20consists%20of%20exactly%20TWO%20elements%3A%20a%20large%20airbrushed%20metallic%20flash%20in%20steel%20blue%20and%20icy%20cyan%2C%20and%20one%20warm-cream%20HIGZ%20wordmark%20layered%20horizontally%20across%20its%20middle.%20Give%20the%20flash%20soft%20elongated%20highlights%20and%20fine%20halftone%20grain%20within%20the%20exact%20supplied%20silhouette.%20Keep%20the%20exact%20outlines%2C%20cut-ins%2C%20letter%20spacing%2C%20slant%20and%20proportions.%20Bare%20navy%20fabric%20surrounds%20the%20combined%20graphic.%20No%20circular%20seal%2C%20no%20badge%2C%20no%20number%2026%20or%20any%20other%20numbers%2C%20no%20decorative%20rules%2C%20no%20registration%20lines%2C%20no%20underline%2C%20no%20arrows%2C%20and%20no%20additional%20graphics%20or%20text.%20Match%20the%20artwork%2C%20garment%20wash%2C%20and%20lighting%20across%20both%20panels.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F8da682cf-9cbc-4cbe-9d45-3f6c5deebbc9.png%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fc62d583c-b09a-4e88-835e-6da8a7c0b6a0_resize.jpg&model=claude-fable-5-2>

### Long sleeve

Seedream 5.5 · 16:9 · 4K. Image 1: HIGZ wordmark. Image 2: standalone symbol.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F5f37938b-2c18-4105-bdfb-e4d36f3adc53.png&w=1280&q=85>)

~~~text
Error while loadingthe media...
Error while loadingthe media...
Create one photoreal 16:9 e-commerce garment character sheet. Three equal-width panels, ordered left to right: full front overhead flat lay, full back overhead flat lay at matching scale and alignment, and a tight in-focus macro of the sewn-in neck label with the entire label visible, including all letters, weave, and attachment stitches. Use a single uniform digital pure white #FFFFFF background across all exposed canvas, gutters and margins. Isolate the garment with clean cutout edges and keep soft shading inside the fabric silhouette. No gradients, texture, cast shadows or contact shadows on the background. The macro can fill its panel with fabric. Entire garments including sleeves and hems fit comfortably. No model, props, borders, captions, hangtags, care labels, side-seam tabs, or other text. Preserve the exact geometry, letterforms and proportions of all supplied artwork. Use references for their artwork only. The only garment label is one small black woven neck label inside the back neckline with the exact HIGZ wordmark from reference 1 woven in white. Only use artwork at the positions specified here.

Oversized boxy long-sleeve tee, dropped shoulders, gently tapered sleeves, ribbed crew neck, slightly curved raw hem, pocket-free chest. Subtle garment wash on cotton jersey, gently lightened shoulders and cuffs, mild collar fray. Vivid cobalt blue with slightly lighter blue fading. Oversized centered faded charcoal HIGZ wordmark from reference 1 across the upper chest, around 75% of the body width. Oversized centered charcoal flash icon from reference 2 across the upper back.
~~~

<https://claude.ai/new?q=Create%20one%20photoreal%2016%3A9%20e-commerce%20garment%20character%20sheet.%20Three%20equal-width%20panels%2C%20ordered%20left%20to%20right%3A%20full%20front%20overhead%20flat%20lay%2C%20full%20back%20overhead%20flat%20lay%20at%20matching%20scale%20and%20alignment%2C%20and%20a%20tight%20in-focus%20macro%20of%20the%20sewn-in%20neck%20label%20with%20the%20entire%20label%20visible%2C%20including%20all%20letters%2C%20weave%2C%20and%20attachment%20stitches.%20Use%20a%20single%20uniform%20digital%20pure%20white%20%23FFFFFF%20background%20across%20all%20exposed%20canvas%2C%20gutters%20and%20margins.%20Isolate%20the%20garment%20with%20clean%20cutout%20edges%20and%20keep%20soft%20shading%20inside%20the%20fabric%20silhouette.%20No%20gradients%2C%20texture%2C%20cast%20shadows%20or%20contact%20shadows%20on%20the%20background.%20The%20macro%20can%20fill%20its%20panel%20with%20fabric.%20Entire%20garments%20including%20sleeves%20and%20hems%20fit%20comfortably.%20No%20model%2C%20props%2C%20borders%2C%20captions%2C%20hangtags%2C%20care%20labels%2C%20side-seam%20tabs%2C%20or%20other%20text.%20Preserve%20the%20exact%20geometry%2C%20letterforms%20and%20proportions%20of%20all%20supplied%20artwork.%20Use%20references%20for%20their%20artwork%20only.%20The%20only%20garment%20label%20is%20one%20small%20black%20woven%20neck%20label%20inside%20the%20back%20neckline%20with%20the%20exact%20HIGZ%20wordmark%20from%20reference%201%20woven%20in%20white.%20Only%20use%20artwork%20at%20the%20positions%20specified%20here.%0A%0AOversized%20boxy%20long-sleeve%20tee%2C%20dropped%20shoulders%2C%20gently%20tapered%20sleeves%2C%20ribbed%20crew%20neck%2C%20slightly%20curved%20raw%20hem%2C%20pocket-free%20chest.%20Subtle%20garment%20wash%20on%20cotton%20jersey%2C%20gently%20lightened%20shoulders%20and%20cuffs%2C%20mild%20collar%20fray.%20Vivid%20cobalt%20blue%20with%20slightly%20lighter%20blue%20fading.%20Oversized%20centered%20faded%20charcoal%20HIGZ%20wordmark%20from%20reference%201%20across%20the%20upper%20chest%2C%20around%2075%25%20of%20the%20body%20width.%20Oversized%20centered%20charcoal%20flash%20icon%20from%20reference%202%20across%20the%20upper%20back.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fc62d583c-b09a-4e88-835e-6da8a7c0b6a0_resize.jpg%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F8da682cf-9cbc-4cbe-9d45-3f6c5deebbc9.png&model=claude-fable-5-2>

### Hoodie

Seedream 5.5 · 16:9 · 4K. Image 1: HIGZ wordmark. Image 2: standalone symbol.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fa4ddad25-5a89-4530-909c-bfcc8affb1ea.png&w=1280&q=85>)

~~~text
Error while loadingthe media...
Error while loadingthe media...
Create a 16:9 landscape garment character sheet with three equal-width panels on a single solid pure-white (#FFFFFF) background. Show the full front on the left, the full back in the center, and a macro close-up of the woven neck label on the right. Keep all exposed background uniformly pure white, including the gaps between panels and the outer margins. No gradients, texture, vignettes, or cast shadows on the background.




Design an oversized pullover hoodie in pale ice blue with a lightly washed finish. Use heavyweight garment-washed cotton fleece with a soft matte surface and subtle tonal variation. Let the shoulders, cuffs, and raised seam edges fade slightly, with a touch more blue in the folds. Give the hoodie a boxy body, dropped shoulders, roomy sleeves, wide ribbed cuffs and hem, a deep double-layer hood without drawstrings, and a low kangaroo pocket.




LEFT PANEL - FRONT. Show the full hoodie in a straight overhead flat lay. Print the exact HIGZ wordmark from Image 1 in deep navy blue, centered across the upper chest and spanning about 75% of the body width. Use matte screen-print ink with a subtly worn finish. Preserve the original letterforms, slant, spacing, and proportions. Print the exact flash icon from Image 2 in the same navy ink on the outer left forearm, just above the ribbed cuff. Arrange the sleeve so the icon is fully visible. Show a small black woven label stitched inside the back neckline with the HIGZ wordmark from Image 1 in white.




CENTER PANEL - BACK. Show the same hoodie at the same scale, with the shoulders and hem aligned to the front view. Keep the back and the outside of the hood plain. Show the subtle wash along the shoulder seams and hood edges.




RIGHT PANEL - NECK LABEL MACRO. Look into the hood opening and tightly frame the same black woven label stitched inside the back neckline. Keep the entire label and all four white HIGZ letters in sharp focus. Show the woven threads, attachment stitches, and surrounding washed ice-blue fleece.




Use soft studio lighting to reveal the fabric texture while keeping the background solid #FFFFFF. Match the fabric, wash, and colors across all three panels. The black woven neck label is the only garment label. Keep the side seams, cuffs, and hem free of tags. No care labels, white fabric tabs, hangtags, models, props, captions, or panel borders.
~~~

<https://claude.ai/new?q=Create%20a%2016%3A9%20landscape%20garment%20character%20sheet%20with%20three%20equal-width%20panels%20on%20a%20single%20solid%20pure-white%20(%23FFFFFF)%20background.%20Show%20the%20full%20front%20on%20the%20left%2C%20the%20full%20back%20in%20the%20center%2C%20and%20a%20macro%20close-up%20of%20the%20woven%20neck%20label%20on%20the%20right.%20Keep%20all%20exposed%20background%20uniformly%20pure%20white%2C%20including%20the%20gaps%20between%20panels%20and%20the%20outer%20margins.%20No%20gradients%2C%20texture%2C%20vignettes%2C%20or%20cast%20shadows%20on%20the%20background.%0A%0A%0A%0A%0ADesign%20an%20oversized%20pullover%20hoodie%20in%20pale%20ice%20blue%20with%20a%20lightly%20washed%20finish.%20Use%20heavyweight%20garment-washed%20cotton%20fleece%20with%20a%20soft%20matte%20surface%20and%20subtle%20tonal%20variation.%20Let%20the%20shoulders%2C%20cuffs%2C%20and%20raised%20seam%20edges%20fade%20slightly%2C%20with%20a%20touch%20more%20blue%20in%20the%20folds.%20Give%20the%20hoodie%20a%20boxy%20body%2C%20dropped%20shoulders%2C%20roomy%20sleeves%2C%20wide%20ribbed%20cuffs%20and%20hem%2C%20a%20deep%20double-layer%20hood%20without%20drawstrings%2C%20and%20a%20low%20kangaroo%20pocket.%0A%0A%0A%0A%0ALEFT%20PANEL%20-%20FRONT.%20Show%20the%20full%20hoodie%20in%20a%20straight%20overhead%20flat%20lay.%20Print%20the%20exact%20HIGZ%20wordmark%20from%20Image%201%20in%20deep%20navy%20blue%2C%20centered%20across%20the%20upper%20chest%20and%20spanning%20about%2075%25%20of%20the%20body%20width.%20Use%20matte%20screen-print%20ink%20with%20a%20subtly%20worn%20finish.%20Preserve%20the%20original%20letterforms%2C%20slant%2C%20spacing%2C%20and%20proportions.%20Print%20the%20exact%20flash%20icon%20from%20Image%202%20in%20the%20same%20navy%20ink%20on%20the%20outer%20left%20forearm%2C%20just%20above%20the%20ribbed%20cuff.%20Arrange%20the%20sleeve%20so%20the%20icon%20is%20fully%20visible.%20Show%20a%20small%20black%20woven%20label%20stitched%20inside%20the%20back%20neckline%20with%20the%20HIGZ%20wordmark%20from%20Image%201%20in%20white.%0A%0A%0A%0A%0ACENTER%20PANEL%20-%20BACK.%20Show%20the%20same%20hoodie%20at%20the%20same%20scale%2C%20with%20the%20shoulders%20and%20hem%20aligned%20to%20the%20front%20view.%20Keep%20the%20back%20and%20the%20outside%20of%20the%20hood%20plain.%20Show%20the%20subtle%20wash%20along%20the%20shoulder%20seams%20and%20hood%20edges.%0A%0A%0A%0A%0ARIGHT%20PANEL%20-%20NECK%20LABEL%20MACRO.%20Look%20into%20the%20hood%20opening%20and%20tightly%20frame%20the%20same%20black%20woven%20label%20stitched%20inside%20the%20back%20neckline.%20Keep%20the%20entire%20label%20and%20all%20four%20white%20HIGZ%20letters%20in%20sharp%20focus.%20Show%20the%20woven%20threads%2C%20attachment%20stitches%2C%20and%20surrounding%20washed%20ice-blue%20fleece.%0A%0A%0A%0A%0AUse%20soft%20studio%20lighting%20to%20reveal%20the%20fabric%20texture%20while%20keeping%20the%20background%20solid%20%23FFFFFF.%20Match%20the%20fabric%2C%20wash%2C%20and%20colors%20across%20all%20three%20panels.%20The%20black%20woven%20neck%20label%20is%20the%20only%20garment%20label.%20Keep%20the%20side%20seams%2C%20cuffs%2C%20and%20hem%20free%20of%20tags.%20No%20care%20labels%2C%20white%20fabric%20tabs%2C%20hangtags%2C%20models%2C%20props%2C%20captions%2C%20or%20panel%20borders.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fc62d583c-b09a-4e88-835e-6da8a7c0b6a0_resize.jpg%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F8da682cf-9cbc-4cbe-9d45-3f6c5deebbc9_resize.jpg&model=claude-fable-5-2>

Compare the print with the original logo, then inspect the same detail across the views. A back print should stay on the back; the label should keep the same lettering; a washed finish should change the fabric without redrawing the mark. If a detail is wrong, name the garment and the detail in your follow-up. Approve these three tests before expanding the collection.

### Build the collection

These sheets become the product references for the rest of the guide. A front view establishes the main design; a back view tells the video model what to show when the person turns; a close-up makes the lettering and material easier to specify. For an existing business, build this set from photographs of the products it actually sells.

Here are six more pieces from the HIGZ collection.



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/1dd105a6-fe5a-4c31-ae00-b07e6d09fffd.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/e02b2848-545d-4ab4-bbe6-7d3181e16b3a.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/144ac231-a295-4e15-ae94-e282431ee5eb_resize.jpg>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/a5c298df-3fd1-4bc8-9d6f-48f9d877d23b_resize.jpg>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/82eee654-9897-4ec4-b7c8-186ba3c41040_resize.jpg>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/f94a37d4-4d72-4052-9899-92d0f61c90d2_resize.jpg>)

## Step 4: UGC

The clothes are ready. Now let’s show someone wearing them. Add the HF UGC Skill to Claude: it casts Ivy with SOUL 2, builds her character sheet and her outfits with Seedream 5.5, makes the room with SOUL Cinema and films the 30-second video on HappyWan.

hf-ugc-skill.skill
SKIL






[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fc874db39-31b8-43cc-97fc-1fdd3e9485fb.png&w=1280&q=85>)

~~~text
A 16:9 photorealistic three-panel fashion reference sheet of one woman, Ivy, 20, a very beautiful young fashion model with soft, delicate, harmonious features and fresh natural beauty, tall and slim, 177 cm, fair skin with a healthy natural glow. Long straight light-blonde hair with a centre part, falling behind the shoulders and tucked behind both ears. Blue-grey eyes. A calm, serene, relaxed face with soft eyes and lips gently closed, bare natural look. She wears a plain black fitted crew-neck T-shirt, black relaxed straight-leg trousers and plain black low-profile sneakers, all in matte fabric; no logos, no graphics, no jewellery.




The three panels sit side by side in one horizontal 16:9 frame, separated by thin white gutters, on a seamless mid-gray studio backdrop that curves smoothly into a matching mid-gray floor - the same gray value in every panel, no horizon line, no props, no text, no labels.




LEFT PANEL - long shot, full-length front view, eye level perspective: the whole body from above the head to below the shoes, standing naturally and at ease facing the camera, feet close together, weight resting slightly on one leg, shoulders loose, arms hanging softly against the body with relaxed hands, eyes to camera. Camera at 1.1 m height, 4.5 m from the subject, 50 mm lens, roughly 40° horizontal field of view, the figure filling about 85% of the panel height.




CENTER PANEL - long shot, true straight-on back view, not a three-quarter or profile view: the whole body from directly behind, standing naturally and at ease, feet close together, arms hanging softly against the body, head facing directly away. Same camera: 1.1 m height, 4.5 m distance, 50 mm, the figure at about 85% of the panel height, hair fall and back of the wardrobe fully visible.




RIGHT PANEL - close-up portrait, eye level perspective: head and shoulders, face straight to camera, head level, both ears equally visible, eyes to camera, the same calm soft expression. Camera at eye height, 1.5 m from the subject, 85 mm lens, roughly 24° horizontal field of view, the face sharp with natural skin texture.




Lighting: soft overcast-window daylight from high and slightly camera-left, wrapping evenly, one window-shaped catchlight in each eye, gentle natural shadow, no hard shadows, no rim light, no coloured light. Neutral colour foundation: true skin tone, true wardrobe colour, mid-gray exactly neutral, no colour cast, no vignette, no grain, no film look.




Realistic natural fashion casting photography, soft and clean, 4K, high resolution, sharp focus, natural.




Exactly one person repeated in three panels - the same face, hair, body, wardrobe and skin in all three. No other people, no props, no text, no logos, no watermark.
~~~

<https://claude.ai/new?q=A%2016%3A9%20photorealistic%20three-panel%20fashion%20reference%20sheet%20of%20one%20woman%2C%20Ivy%2C%2020%2C%20a%20very%20beautiful%20young%20fashion%20model%20with%20soft%2C%20delicate%2C%20harmonious%20features%20and%20fresh%20natural%20beauty%2C%20tall%20and%20slim%2C%20177%20cm%2C%20fair%20skin%20with%20a%20healthy%20natural%20glow.%20Long%20straight%20light-blonde%20hair%20with%20a%20centre%20part%2C%20falling%20behind%20the%20shoulders%20and%20tucked%20behind%20both%20ears.%20Blue-grey%20eyes.%20A%20calm%2C%20serene%2C%20relaxed%20face%20with%20soft%20eyes%20and%20lips%20gently%20closed%2C%20bare%20natural%20look.%20She%20wears%20a%20plain%20black%20fitted%20crew-neck%20T-shirt%2C%20black%20relaxed%20straight-leg%20trousers%20and%20plain%20black%20low-profile%20sneakers%2C%20all%20in%20matte%20fabric%3B%20no%20logos%2C%20no%20graphics%2C%20no%20jewellery.%0A%0A%0A%0A%0AThe%20three%20panels%20sit%20side%20by%20side%20in%20one%20horizontal%2016%3A9%20frame%2C%20separated%20by%20thin%20white%20gutters%2C%20on%20a%20seamless%20mid-gray%20studio%20backdrop%20that%20curves%20smoothly%20into%20a%20matching%20mid-gray%20floor%20-%20the%20same%20gray%20value%20in%20every%20panel%2C%20no%20horizon%20line%2C%20no%20props%2C%20no%20text%2C%20no%20labels.%0A%0A%0A%0A%0ALEFT%20PANEL%20-%20long%20shot%2C%20full-length%20front%20view%2C%20eye%20level%20perspective%3A%20the%20whole%20body%20from%20above%20the%20head%20to%20below%20the%20shoes%2C%20standing%20naturally%20and%20at%20ease%20facing%20the%20camera%2C%20feet%20close%20together%2C%20weight%20resting%20slightly%20on%20one%20leg%2C%20shoulders%20loose%2C%20arms%20hanging%20softly%20against%20the%20body%20with%20relaxed%20hands%2C%20eyes%20to%20camera.%20Camera%20at%201.1%20m%20height%2C%204.5%20m%20from%20the%20subject%2C%2050%20mm%20lens%2C%20roughly%2040%C2%B0%20horizontal%20field%20of%20view%2C%20the%20figure%20filling%20about%2085%25%20of%20the%20panel%20height.%0A%0A%0A%0A%0ACENTER%20PANEL%20-%20long%20shot%2C%20true%20straight-on%20back%20view%2C%20not%20a%20three-quarter%20or%20profile%20view%3A%20the%20whole%20body%20from%20directly%20behind%2C%20standing%20naturally%20and%20at%20ease%2C%20feet%20close%20together%2C%20arms%20hanging%20softly%20against%20the%20body%2C%20head%20facing%20directly%20away.%20Same%20camera%3A%201.1%20m%20height%2C%204.5%20m%20distance%2C%2050%20mm%2C%20the%20figure%20at%20about%2085%25%20of%20the%20panel%20height%2C%20hair%20fall%20and%20back%20of%20the%20wardrobe%20fully%20visible.%0A%0A%0A%0A%0ARIGHT%20PANEL%20-%20close-up%20portrait%2C%20eye%20level%20perspective%3A%20head%20and%20shoulders%2C%20face%20straight%20to%20camera%2C%20head%20level%2C%20both%20ears%20equally%20visible%2C%20eyes%20to%20camera%2C%20the%20same%20calm%20soft%20expression.%20Camera%20at%20eye%20height%2C%201.5%20m%20from%20the%20subject%2C%2085%20mm%20lens%2C%20roughly%2024%C2%B0%20horizontal%20field%20of%20view%2C%20the%20face%20sharp%20with%20natural%20skin%20texture.%0A%0A%0A%0A%0ALighting%3A%20soft%20overcast-window%20daylight%20from%20high%20and%20slightly%20camera-left%2C%20wrapping%20evenly%2C%20one%20window-shaped%20catchlight%20in%20each%20eye%2C%20gentle%20natural%20shadow%2C%20no%20hard%20shadows%2C%20no%20rim%20light%2C%20no%20coloured%20light.%20Neutral%20colour%20foundation%3A%20true%20skin%20tone%2C%20true%20wardrobe%20colour%2C%20mid-gray%20exactly%20neutral%2C%20no%20colour%20cast%2C%20no%20vignette%2C%20no%20grain%2C%20no%20film%20look.%0A%0A%0A%0A%0ARealistic%20natural%20fashion%20casting%20photography%2C%20soft%20and%20clean%2C%204K%2C%20high%20resolution%2C%20sharp%20focus%2C%20natural.%0A%0A%0A%0A%0AExactly%20one%20person%20repeated%20in%20three%20panels%20-%20the%20same%20face%2C%20hair%2C%20body%2C%20wardrobe%20and%20skin%20in%20all%20three.%20No%20other%20people%2C%20no%20props%2C%20no%20text%2C%20no%20logos%2C%20no%20watermark.&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fbe8b186e-2e33-4ae8-83a5-d3b7da05de63.png&w=1280&q=85>)



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F442a14ad-9bfc-4ea0-b41f-f6039c02f341.png&w=1280&q=85>)

Next, I make her bedroom with SOUL Cinema.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Ff304b06a-993d-412b-b420-0c12d52a697a.png&w=1280&q=85>)

I give HappyWan the references and ask for a 30-second try-on. Ivy needs help choosing between two jackets, shows both, then decides to keep them. The dialogue, actions and outfit changes are generated together.

### The finished try-on



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/2bb411b0-e7a7-4ecc-b16a-2caae7c9a07a.mp4>)

~~~text
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Sound: one girl's close phone-microphone voice with her laughs and gasps, action sounds and quiet natural room ambience only; no music of any kind.

Vertical 9:16 authentic UGC fit-check video, 30 seconds, filmed by a girl on her own iPhone, propped at chest height on a shelf in her bedroom. The phone stays where she propped it for the whole video; she moves relative to it - right up to the lens to talk, back onto the open floor in front of the desk to show the outfit. Three hard jump cuts inside the same frame, at 10, 17 and 24 seconds. The recording phone IS the camera - it is never visible in frame. No phone in her hands, no second phone, no other camera anywhere on screen. Only this one girl exists in frame.

Reference media: four images and one audio; zero video references.
Image 1 is the girl, Ivy, in outfit one - keep her face, long blonde hair, the pastel check HIGZ puffer jacket worn open, the white HIGZ tee, the beige HIGZ sweatpants and the grey sneakers exactly as shown.
Image 2 is the second HIGZ puffer jacket on its own, in a multicolour patchwork check - keep its colours, check pattern, zip and the large HIGZ mark on its back exactly as shown.
Image 3 is her bedroom from exactly this view - keep everything where it is in every part of the video. She stands and moves only on the open floor in front of the dark wooden shelf and desk, left of centre; the bed in the lower right foreground stays clear. Soft bright window daylight from behind the camera lights her face and the room evenly; the paper lantern is unlit; both mirrors show only the wall and the room's own things.
Image 4 is the same girl, Ivy, in outfit two - keep the multicolour check puffer from Image 2 worn open, the plaid trapper hat, the white tee and the dark jeans exactly as shown.
She carries no bag anywhere in this video.
Audio 1 supplies vocal TIMBRE only; replace its pacing and mood with the delivery described below.

Character: Ivy talks to the lens the way she talks to her best friend on a video call - with her whole body, faster than the room around her, grabbing clothes roughly and fondly by the collar. She blinks naturally and regularly throughout, with soft, lively micro-expressions.
VOICE - IVY: uses the voice timbre from Audio 1; natural American English; bright and quick; she laughs easily in the middle of a sentence, and her pitch jumps on the word she cares about.

ACTING TASK - IVY (she is fully invested in her tactic; the work happens in her eyes):
SCENE DIRECTION (shared with the friend behind the lens, unspoken): this is a real emergency between best friends, and it is fun.
MOTIVE (her fuel): she is in love with both jackets and cannot bear to send either one back.
GOAL: to get her friend to tell her she may keep the two of them.
OBSTACLE: she promised herself only one; every time she looks at either jacket she falls for it again.
TACTIC: she pretends to ask for a verdict and oversells both jackets to her friend, searching the lens after every point the way you search a friend's face - did that land, are you with me, are you laughing too - and she gets carried away by her own pitch.
Her gaze is always engaged in this task, alive and moving between the clothes and her friend's face; she blinks now and then.

FIRST FRAME: the whole bedroom from Image 3. Ivy stands RIGHT in front of the lens, two steps away on the open floor in front of the desk, left of centre, seen from the knees up, dressed as in Image 1. She is already mid-throw and already laughing: her weight is on her front foot, both arms are flung straight at the lens, her mouth is open in a laugh and her eyes are bright on the lens. The multicolour check jacket from Image 2 has just left her hands and hangs spread open in the air between her and the lens.

HOOK (0-3s): She whips the jacket straight INTO the camera - violent blur, patchwork check fabric fills the whole frame, a soft thump, the frame bumps and wobbles and goes dark. Her hand yanks the jacket off the lens by its collar: light floods back, autofocus hunts for a beat and locks on her face, right up close to the lens, chest-up, out of breath and laughing.
IVY (breathless, laughing through the words, grabbing her friend's attention): "Okay WAIT- you guys, I need help."

(3-10s): She holds the multicolour jacket up beside her face by its collar, right next to the pastel one she is wearing, and looks from the jacket to the lens to see if her friend sees the problem.
IVY (fast, complaining to her friend, almost laughing at how unfair it is): "Same Higz puffer, two colours, and I can only keep ONE. So you're picking."
On the last sentence her free hand points straight at the lens, and she waits, grinning, to see how her friend takes it.

JUMP CUT at 10s - OPTION ONE (10-17s): the same frame and the same room. Ivy is three steps back on the open floor in front of the desk, her whole figure in frame from head to sneakers, in outfit one from Image 1, her hands empty. She is already mid-spin and laughing over her shoulder at the lens, the back of the pastel jacket to the lens exactly as in the back view of Image 1. She finishes the playful spin facing the lens, shoves both hands into the jacket pockets and pops one hip.
IVY (selling it to her friend, bright, drawing out the stressed word): "Option one, the pastel. SO soft, goes with literally everything. I've lived in it all week."
After the last sentence she does a little happy shimmy inside the jacket and checks the lens: did that land?

JUMP CUT at 17s - OPTION TWO (17-24s): the same frame and the same room. Ivy, in outfit two from Image 4, is already popping up into frame from below the lens, right in front of it, her hands empty; she bounces back one step, seen from the hips up. She grabs the open jacket by both lapels and pulls it wide toward the lens, pushing the check at her friend.
IVY (gasps at her own jacket, louder, the words tumbling out): "Option two- look at THIS. Every colour I own in one jacket. I'm obsessed."
On the last two words she lets go of the lapels, presses both hands to her chest and shakes her head with a short laugh - she has just sold it to herself.

JUMP CUT at 24s - THE TURN (24-30s): the same frame and the same room. Ivy is one step from the lens, chest-up, in outfit one from Image 1 again. She is already hugging the multicolour jacket from Image 2 to her chest with both arms and already shaking her head at herself, mid-laugh, her eyes on the lens.
IVY (groans, then gives up and confesses to her friend, giddy): "Okay, no, I can't. I'm keeping BOTH."
She squeezes the jacket tighter and bounces once on her toes.
IVY (quick, handing the choice over, one hand lets go for a finger-gun at the lens): "Link in bio - go pick yours."
At 28 seconds the same hand reaches toward the lens - the frame goes shaky for a split second before cutting.

Each line is spoken once, by Ivy, in this order. Her eyes are on the lens whenever she speaks.

Style: fast, excited, talking-to-your-best-friend speech energy, with real little pauses, laughs and breaths between the sentences. Emotional arc: mock-panic -> selling energy -> obsession -> giddy surrender; her face and body change with every beat. Soft bright daylight from behind the camera. Matte real skin - visible pores, texture, faint redness, flyaway baby hairs, NO smooth skin, NO glare, no retouch. Phone-quality image: slight grain, compression, imperfect framing, no beauty filter, no cinematic grading. The HIGZ logos stay sharp and correctly spelled. No captions, no on-screen text, no watermark.

Audio: only Ivy's spoken lines with her own laughs, gasps and breaths, the soft thump of the jacket landing on the phone, her steps on the wooden floor, cloth rustling, and quiet natural room ambience at a low, constant level. No music, background music, BGM, score, soundtrack, instrumental, melody, synth, ambient pad, drone or swelling tone. No narration. No subtitles. One close phone-microphone female voice, precise lip sync, clear standard pronunciation.
~~~

<https://claude.ai/new?q=Sound%3A%20one%20girl%27s%20close%20phone-microphone%20voice%20with%20her%20laughs%20and%20gasps%2C%20action%20sounds%20and%20quiet%20natural%20room%20ambience%20only%3B%20no%20music%20of%20any%20kind.%0A%0AVertical%209%3A16%20authentic%20UGC%20fit-check%20video%2C%2030%20seconds%2C%20filmed%20by%20a%20girl%20on%20her%20own%20iPhone%2C%20propped%20at%20chest%20height%20on%20a%20shelf%20in%20her%20bedroom.%20The%20phone%20stays%20where%20she%20propped%20it%20for%20the%20whole%20video%3B%20she%20moves%20relative%20to%20it%20-%20right%20up%20to%20the%20lens%20to%20talk%2C%20back%20onto%20the%20open%20floor%20in%20front%20of%20the%20desk%20to%20show%20the%20outfit.%20Three%20hard%20jump%20cuts%20inside%20the%20same%20frame%2C%20at%2010%2C%2017%20and%2024%20seconds.%20The%20recording%20phone%20IS%20the%20camera%20-%20it%20is%20never%20visible%20in%20frame.%20No%20phone%20in%20her%20hands%2C%20no%20second%20phone%2C%20no%20other%20camera%20anywhere%20on%20screen.%20Only%20this%20one%20girl%20exists%20in%20frame.%0A%0AReference%20media%3A%20four%20images%20and%20one%20audio%3B%20zero%20video%20references.%0AImage%201%20is%20the%20girl%2C%20Ivy%2C%20in%20outfit%20one%20-%20keep%20her%20face%2C%20long%20blonde%20hair%2C%20the%20pastel%20check%20HIGZ%20puffer%20jacket%20worn%20open%2C%20the%20white%20HIGZ%20tee%2C%20the%20beige%20HIGZ%20sweatpants%20and%20the%20grey%20sneakers%20exactly%20as%20shown.%0AImage%202%20is%20the%20second%20HIGZ%20puffer%20jacket%20on%20its%20own%2C%20in%20a%20multicolour%20patchwork%20check%20-%20keep%20its%20colours%2C%20check%20pattern%2C%20zip%20and%20the%20large%20HIGZ%20mark%20on%20its%20back%20exactly%20as%20shown.%0AImage%203%20is%20her%20bedroom%20from%20exactly%20this%20view%20-%20keep%20everything%20where%20it%20is%20in%20every%20part%20of%20the%20video.%20She%20stands%20and%20moves%20only%20on%20the%20open%20floor%20in%20front%20of%20the%20dark%20wooden%20shelf%20and%20desk%2C%20left%20of%20centre%3B%20the%20bed%20in%20the%20lower%20right%20foreground%20stays%20clear.%20Soft%20bright%20window%20daylight%20from%20behind%20the%20camera%20lights%20her%20face%20and%20the%20room%20evenly%3B%20the%20paper%20lantern%20is%20unlit%3B%20both%20mirrors%20show%20only%20the%20wall%20and%20the%20room%27s%20own%20things.%0AImage%204%20is%20the%20same%20girl%2C%20Ivy%2C%20in%20outfit%20two%20-%20keep%20the%20multicolour%20check%20puffer%20from%20Image%202%20worn%20open%2C%20the%20plaid%20trapper%20hat%2C%20the%20white%20tee%20and%20the%20dark%20jeans%20exactly%20as%20shown.%0AShe%20carries%20no%20bag%20anywhere%20in%20this%20video.%0AAudio%201%20supplies%20vocal%20TIMBRE%20only%3B%20replace%20its%20pacing%20and%20mood%20with%20the%20delivery%20described%20below.%0A%0ACharacter%3A%20Ivy%20talks%20to%20the%20lens%20the%20way%20she%20talks%20to%20her%20best%20friend%20on%20a%20video%20call%20-%20with%20her%20whole%20body%2C%20faster%20than%20the%20room%20around%20her%2C%20grabbing%20clothes%20roughly%20and%20fondly%20by%20the%20collar.%20She%20blinks%20naturally%20and%20regularly%20throughout%2C%20with%20soft%2C%20lively%20micro-expressions.%0AVOICE%20-%20IVY%3A%20uses%20the%20voice%20timbre%20from%20Audio%201%3B%20natural%20American%20English%3B%20bright%20and%20quick%3B%20she%20laughs%20easily%20in%20the%20middle%20of%20a%20sentence%2C%20and%20her%20pitch%20jumps%20on%20the%20word%20she%20cares%20about.%0A%0AACTING%20TASK%20-%20IVY%20(she%20is%20fully%20invested%20in%20her%20tactic%3B%20the%20work%20happens%20in%20her%20eyes)%3A%0ASCENE%20DIRECTION%20(shared%20with%20the%20friend%20behind%20the%20lens%2C%20unspoken)%3A%20this%20is%20a%20real%20emergency%20between%20best%20friends%2C%20and%20it%20is%20fun.%0AMOTIVE%20(her%20fuel)%3A%20she%20is%20in%20love%20with%20both%20jackets%20and%20cannot%20bear%20to%20send%20either%20one%20back.%0AGOAL%3A%20to%20get%20her%20friend%20to%20tell%20her%20she%20may%20keep%20the%20two%20of%20them.%0AOBSTACLE%3A%20she%20promised%20herself%20only%20one%3B%20every%20time%20she%20looks%20at%20either%20jacket%20she%20falls%20for%20it%20again.%0ATACTIC%3A%20she%20pretends%20to%20ask%20for%20a%20verdict%20and%20oversells%20both%20jackets%20to%20her%20friend%2C%20searching%20the%20lens%20after%20every%20point%20the%20way%20you%20search%20a%20friend%27s%20face%20-%20did%20that%20land%2C%20are%20you%20with%20me%2C%20are%20you%20laughing%20too%20-%20and%20she%20gets%20carried%20away%20by%20her%20own%20pitch.%0AHer%20gaze%20is%20always%20engaged%20in%20this%20task%2C%20alive%20and%20moving%20between%20the%20clothes%20and%20her%20friend%27s%20face%3B%20she%20blinks%20now%20and%20then.%0A%0AFIRST%20FRAME%3A%20the%20whole%20bedroom%20from%20Image%203.%20Ivy%20stands%20RIGHT%20in%20front%20of%20the%20lens%2C%20two%20steps%20away%20on%20the%20open%20floor%20in%20front%20of%20the%20desk%2C%20left%20of%20centre%2C%20seen%20from%20the%20knees%20up%2C%20dressed%20as%20in%20Image%201.%20She%20is%20already%20mid-throw%20and%20already%20laughing%3A%20her%20weight%20is%20on%20her%20front%20foot%2C%20both%20arms%20are%20flung%20straight%20at%20the%20lens%2C%20her%20mouth%20is%20open%20in%20a%20laugh%20and%20her%20eyes%20are%20bright%20on%20the%20lens.%20The%20multicolour%20check%20jacket%20from%20Image%202%20has%20just%20left%20her%20hands%20and%20hangs%20spread%20open%20in%20the%20air%20between%20her%20and%20the%20lens.%0A%0AHOOK%20(0-3s)%3A%20She%20whips%20the%20jacket%20straight%20INTO%20the%20camera%20-%20violent%20blur%2C%20patchwork%20check%20fabric%20fills%20the%20whole%20frame%2C%20a%20soft%20thump%2C%20the%20frame%20bumps%20and%20wobbles%20and%20goes%20dark.%20Her%20hand%20yanks%20the%20jacket%20off%20the%20lens%20by%20its%20collar%3A%20light%20floods%20back%2C%20autofocus%20hunts%20for%20a%20beat%20and%20locks%20on%20her%20face%2C%20right%20up%20close%20to%20the%20lens%2C%20chest-up%2C%20out%20of%20breath%20and%20laughing.%0AIVY%20(breathless%2C%20laughing%20through%20the%20words%2C%20grabbing%20her%20friend%27s%20attention)%3A%20%22Okay%20WAIT-%20you%20guys%2C%20I%20need%20help.%22%0A%0A(3-10s)%3A%20She%20holds%20the%20multicolour%20jacket%20up%20beside%20her%20face%20by%20its%20collar%2C%20right%20next%20to%20the%20pastel%20one%20she%20is%20wearing%2C%20and%20looks%20from%20the%20jacket%20to%20the%20lens%20to%20see%20if%20her%20friend%20sees%20the%20problem.%0AIVY%20(fast%2C%20complaining%20to%20her%20friend%2C%20almost%20laughing%20at%20how%20unfair%20it%20is)%3A%20%22Same%20Higz%20puffer%2C%20two%20colours%2C%20and%20I%20can%20only%20keep%20ONE.%20So%20you%27re%20picking.%22%0AOn%20the%20last%20sentence%20her%20free%20hand%20points%20straight%20at%20the%20lens%2C%20and%20she%20waits%2C%20grinning%2C%20to%20see%20how%20her%20friend%20takes%20it.%0A%0AJUMP%20CUT%20at%2010s%20-%20OPTION%20ONE%20(10-17s)%3A%20the%20same%20frame%20and%20the%20same%20room.%20Ivy%20is%20three%20steps%20back%20on%20the%20open%20floor%20in%20front%20of%20the%20desk%2C%20her%20whole%20figure%20in%20frame%20from%20head%20to%20sneakers%2C%20in%20outfit%20one%20from%20Image%201%2C%20her%20hands%20empty.%20She%20is%20already%20mid-spin%20and%20laughing%20over%20her%20shoulder%20at%20the%20lens%2C%20the%20back%20of%20the%20pastel%20jacket%20to%20the%20lens%20exactly%20as%20in%20the%20back%20view%20of%20Image%201.%20She%20finishes%20the%20playful%20spin%20facing%20the%20lens%2C%20shoves%20both%20hands%20into%20the%20jacket%20pockets%20and%20pops%20one%20hip.%0AIVY%20(selling%20it%20to%20her%20friend%2C%20bright%2C%20drawing%20out%20the%20stressed%20word)%3A%20%22Option%20one%2C%20the%20pastel.%20SO%20soft%2C%20goes%20with%20literally%20everything.%20I%27ve%20lived%20in%20it%20all%20week.%22%0AAfter%20the%20last%20sentence%20she%20does%20a%20little%20happy%20shimmy%20inside%20the%20jacket%20and%20checks%20the%20lens%3A%20did%20that%20land%3F%0A%0AJUMP%20CUT%20at%2017s%20-%20OPTION%20TWO%20(17-24s)%3A%20the%20same%20frame%20and%20the%20same%20room.%20Ivy%2C%20in%20outfit%20two%20from%20Image%204%2C%20is%20already%20popping%20up%20into%20frame%20from%20below%20the%20lens%2C%20right%20in%20front%20of%20it%2C%20her%20hands%20empty%3B%20she%20bounces%20back%20one%20step%2C%20seen%20from%20the%20hips%20up.%20She%20grabs%20the%20open%20jacket%20by%20both%20lapels%20and%20pulls%20it%20wide%20toward%20the%20lens%2C%20pushing%20the%20check%20at%20her%20friend.%0AIVY%20(gasps%20at%20her%20own%20jacket%2C%20louder%2C%20the%20words%20tumbling%20out)%3A%20%22Option%20two-%20look%20at%20THIS.%20Every%20colour%20I%20own%20in%20one%20jacket.%20I%27m%20obsessed.%22%0AOn%20the%20last%20two%20words%20she%20lets%20go%20of%20the%20lapels%2C%20presses%20both%20hands%20to%20her%20chest%20and%20shakes%20her%20head%20with%20a%20short%20laugh%20-%20she%20has%20just%20sold%20it%20to%20herself.%0A%0AJUMP%20CUT%20at%2024s%20-%20THE%20TURN%20(24-30s)%3A%20the%20same%20frame%20and%20the%20same%20room.%20Ivy%20is%20one%20step%20from%20the%20lens%2C%20chest-up%2C%20in%20outfit%20one%20from%20Image%201%20again.%20She%20is%20already%20hugging%20the%20multicolour%20jacket%20from%20Image%202%20to%20her%20chest%20with%20both%20arms%20and%20already%20shaking%20her%20head%20at%20herself%2C%20mid-laugh%2C%20her%20eyes%20on%20the%20lens.%0AIVY%20(groans%2C%20then%20gives%20up%20and%20confesses%20to%20her%20friend%2C%20giddy)%3A%20%22Okay%2C%20no%2C%20I%20can%27t.%20I%27m%20keeping%20BOTH.%22%0AShe%20squeezes%20the%20jacket%20tighter%20and%20bounces%20once%20on%20her%20toes.%0AIVY%20(quick%2C%20handing%20the%20choice%20over%2C%20one%20hand%20lets%20go%20for%20a%20finger-gun%20at%20the%20lens)%3A%20%22Link%20in%20bio%20-%20go%20pick%20yours.%22%0AAt%2028%20seconds%20the%20same%20hand%20reaches%20toward%20the%20lens%20-%20the%20frame%20goes%20shaky%20for%20a%20split%20second%20before%20cutting.%0A%0AEach%20line%20is%20spoken%20once%2C%20by%20Ivy%2C%20in%20this%20order.%20Her%20eyes%20are%20on%20the%20lens%20whenever%20she%20speaks.%0A%0AStyle%3A%20fast%2C%20excited%2C%20talking-to-your-best-friend%20speech%20energy%2C%20with%20real%20little%20pauses%2C%20laughs%20and%20breaths%20between%20the%20sentences.%20Emotional%20arc%3A%20mock-panic%20-%3E%20selling%20energy%20-%3E%20obsession%20-%3E%20giddy%20surrender%3B%20her%20face%20and%20body%20change%20with%20every%20beat.%20Soft%20bright%20daylight%20from%20behind%20the%20camera.%20Matte%20real%20skin%20-%20visible%20pores%2C%20texture%2C%20faint%20redness%2C%20flyaway%20baby%20hairs%2C%20NO%20smooth%20skin%2C%20NO%20glare%2C%20no%20retouch.%20Phone-quality%20image%3A%20slight%20grain%2C%20compression%2C%20imperfect%20framing%2C%20no%20beauty%20filter%2C%20no%20cinematic%20grading.%20The%20HIGZ%20logos%20stay%20sharp%20and%20correctly%20spelled.%20No%20captions%2C%20no%20on-screen%20text%2C%20no%20watermark.%0A%0AAudio%3A%20only%20Ivy%27s%20spoken%20lines%20with%20her%20own%20laughs%2C%20gasps%20and%20breaths%2C%20the%20soft%20thump%20of%20the%20jacket%20landing%20on%20the%20phone%2C%20her%20steps%20on%20the%20wooden%20floor%2C%20cloth%20rustling%2C%20and%20quiet%20natural%20room%20ambience%20at%20a%20low%2C%20constant%20level.%20No%20music%2C%20background%20music%2C%20BGM%2C%20score%2C%20soundtrack%2C%20instrumental%2C%20melody%2C%20synth%2C%20ambient%20pad%2C%20drone%20or%20swelling%20tone.%20No%20narration.%20No%20subtitles.%20One%20close%20phone-microphone%20female%20voice%2C%20precise%20lip%20sync%2C%20clear%20standard%20pronunciation.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fbe8b186e-2e33-4ae8-83a5-d3b7da05de63.png%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F442a14ad-9bfc-4ea0-b41f-f6039c02f341.png%0A-%20Image%203%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Ff304b06a-993d-412b-b420-0c12d52a697a.png%0A-%20Image%204%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fda0d32b8-fee9-4de2-8852-d96da340a95f.jpg%0A-%20Audio%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fea637e48-d117-4240-a7d5-58e54d085a38.wav&model=claude-fable-5-2>

Use the four images in the order shown, plus a voice reference. Check the face, prints and clothing when she turns or gets close to the camera.

## Step 5: Trend videos

We’ve shown two jackets. Now let’s show more of the collection in one video. Use the HF UGC Skill to prepare a consistent dancer and outfit references, then use the HappyWan prompt below for the dance.

hf-ugc-skill.skill
SKIL

For this one, I use three outfit sheets, the dancer and a Paris location. HappyWan makes a 30-second dance with the outfits changing on the beat.

### Three looks in Paris



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/6cf42c91-bba1-49b5-a395-48315a88eaf1.mp4>)

~~~text
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Sound: one instrumental afrobeats track at 120 BPM from the first frame to the last - log-drum bass, shakers, talking drum, a crisp clap on every downbeat - plus her sneakers on stone, cloth snaps, and one deep bass drop with a whoosh on each match cut; distant Paris city air; free of voices.

SCENE CONTEXT

Vertical 9:16 fashion dance film for the streetwear brand HIGZ, 30 seconds, one location: the Trocadero terrace in Paris with the Eiffel Tower across the river, on a bright, sunny late morning. One dancer, Valeria, dances to afrobeats in three complete outfits; the outfits change on two match cuts.

Reference media: five images; zero video and zero audio references.

Image 1 is Valeria in LOOK 1: olive-and-charcoal hooded shell jacket half-zipped over a black tee, charcoal technical trousers with the lime "HIGZ" wordmark down the leg, teal beanie with a lime cuff, charcoal-and-lime trail sneakers - face and outfit exactly as shown.

Image 2 is Valeria in LOOK 2: oxblood quilted hooded puffer zipped up, oxblood waist bag with the ice-blue flash across her chest, oxblood sweatpants with the ice-blue "HIGZ" wordmark down the leg, silver-and-plum sneakers, bare head - face and outfit exactly as shown.

Image 3 is Valeria in LOOK 3: cobalt-and-navy hooded puffer with the large ice-blue HIGZ flash across its front, cobalt-and-cream HIGZ trucker cap, cobalt sweatpants with the white "HIGZ" wordmark down the leg, white-and-cobalt sneakers - face and outfit exactly as shown.

Image 4 is her face: the same face, warm golden-tan skin, freckles, gold hoops, sleek jet-black chin-length bob with a centre part, in every frame.

These photos give identity and outfit only; their grey wall and their light never appear.

Image 5 is the place: the pale limestone Trocadero terrace with the Eiffel Tower across the river under a clean blue sky, kept exactly as photographed, otherwise empty.

LIGHT: only the natural late-morning sunlight of Image 5, the sun high behind the camera and out of frame: the same sunlight on her face, skin and clothes as on the stone around her, crisp natural shadows falling away from the lens. No added light on her: no key light, no reflector, no rim light, no glow. Her skin stays matte and natural with no shine and no blown highlights; the exposure keeps full detail in her face and in the bright stone. The sun itself is never in the frame in any shot - no sun disc, no sunburst, no lens flare; the sky stays an even, clean blue.

CAMERA: handheld gimbal at hip height, slightly low, 28mm, moving with the groove, circling her and pushing in and out on the beat; she fills about two thirds of the frame height; the Eiffel Tower stays visible behind her.

FORMAT MODE

Three continuous dance shots joined by two match cuts, at 9.0 s and 17.0 s, each exactly on a downbeat. Each match cut happens in the middle of one sharp dance move: on the last frame before and the first frame after the cut her body is in the very same pose and the same place in frame; only the camera angle and the outfit change, instantly and totally.

FIRST FRAME: Image 5 with Valeria in LOOK 1 standing in the middle of the terrace, whole figure, head to sneakers, the tower above her right shoulder, chin down, arms loose, waiting for the beat.

ACTION

0.0-2.0 s LOOK 1: the beat drops; she snaps her head up and starts an afrobeats groove - bouncing knees, rolling shoulders, a Shaku Shaku arm swing.

2.0-9.0 s LOOK 1: fast legwork - Zanku leg kicks, quick cross-steps, heel taps, a shoulder shimmy toward the lens; the camera circles from her left side to her front.

9.0 s MATCH CUT 1: on the downbeat she hops, lands both feet with a hard stomp and swipes one arm across her body - cut in the middle of the swipe from the front to a low angle from her right side: the same stomp and swipe complete in LOOK 2.

9.0-17.0 s LOOK 2: a lower, heavier groove - Gwara Gwara shoulder rolls, hip sways, a slow body wave, her bob swinging; she turns her back to the camera for one beat and spins back; the waist bag bounces on her chest.

17.0 s MATCH CUT 2: on the downbeat she spins a full turn and claps her hands above her head - cut in the middle of the spin from the side to a straight-on front angle, a little wider: the same spin completes and the clap lands in LOOK 3.

17.0-24.0 s LOOK 3: the energy peaks - Azonto steps, quick footwork; she pulls the cap brim down and points at the lens on a clap, then pushes toward the lens so the large ice-blue HIGZ flash across the front of the cobalt puffer fills the camera for one beat, and steps back.

24.0 s: the music hits a final accent; she plants her feet shoulder-wide, crosses her arms over her chest, lifts her chin and holds a proud grin straight into the lens.

24.0-30.0 s: she holds the pose, only breathing and a small smile; the camera slowly dollies straight back and rises a little, revealing the whole terrace and the full Eiffel Tower above her; the music plays on to the end.

PERFORMANCE: Valeria dances with joy and swagger, loose and exactly on the beat; real, natural skin, living eyes, natural blinking.

POSITIVE LOCKS

One dancer only, the same face and the same black bob in every frame. Exactly three outfits in this order: LOOK 1, LOOK 2, LOOK 3, each complete from headwear to sneakers; each change happens only on its match cut, instant and total, never a blend. The place stays the same sunny Trocadero with the Eiffel Tower. Every HIGZ mark stays sharp and correctly spelled; nothing else carries a brand, a letter or a number. No captions, no on-screen text, no watermark.

Audio: afrobeats instrumental, sneakers on stone, cloth, a whoosh and a bass drop on each match cut. No dialogue, no vocals, no narration. No subtitles.
~~~

<https://claude.ai/new?q=Sound%3A%20one%20instrumental%20afrobeats%20track%20at%20120%20BPM%20from%20the%20first%20frame%20to%20the%20last%20-%20log-drum%20bass%2C%20shakers%2C%20talking%20drum%2C%20a%20crisp%20clap%20on%20every%20downbeat%20-%20plus%20her%20sneakers%20on%20stone%2C%20cloth%20snaps%2C%20and%20one%20deep%20bass%20drop%20with%20a%20whoosh%20on%20each%20match%20cut%3B%20distant%20Paris%20city%20air%3B%20free%20of%20voices.%0A%0ASCENE%20CONTEXT%0A%0AVertical%209%3A16%20fashion%20dance%20film%20for%20the%20streetwear%20brand%20HIGZ%2C%2030%20seconds%2C%20one%20location%3A%20the%20Trocadero%20terrace%20in%20Paris%20with%20the%20Eiffel%20Tower%20across%20the%20river%2C%20on%20a%20bright%2C%20sunny%20late%20morning.%20One%20dancer%2C%20Valeria%2C%20dances%20to%20afrobeats%20in%20three%20complete%20outfits%3B%20the%20outfits%20change%20on%20two%20match%20cuts.%0A%0AReference%20media%3A%20five%20images%3B%20zero%20video%20and%20zero%20audio%20references.%0A%0AImage%201%20is%20Valeria%20in%20LOOK%201%3A%20olive-and-charcoal%20hooded%20shell%20jacket%20half-zipped%20over%20a%20black%20tee%2C%20charcoal%20technical%20trousers%20with%20the%20lime%20%22HIGZ%22%20wordmark%20down%20the%20leg%2C%20teal%20beanie%20with%20a%20lime%20cuff%2C%20charcoal-and-lime%20trail%20sneakers%20-%20face%20and%20outfit%20exactly%20as%20shown.%0A%0AImage%202%20is%20Valeria%20in%20LOOK%202%3A%20oxblood%20quilted%20hooded%20puffer%20zipped%20up%2C%20oxblood%20waist%20bag%20with%20the%20ice-blue%20flash%20across%20her%20chest%2C%20oxblood%20sweatpants%20with%20the%20ice-blue%20%22HIGZ%22%20wordmark%20down%20the%20leg%2C%20silver-and-plum%20sneakers%2C%20bare%20head%20-%20face%20and%20outfit%20exactly%20as%20shown.%0A%0AImage%203%20is%20Valeria%20in%20LOOK%203%3A%20cobalt-and-navy%20hooded%20puffer%20with%20the%20large%20ice-blue%20HIGZ%20flash%20across%20its%20front%2C%20cobalt-and-cream%20HIGZ%20trucker%20cap%2C%20cobalt%20sweatpants%20with%20the%20white%20%22HIGZ%22%20wordmark%20down%20the%20leg%2C%20white-and-cobalt%20sneakers%20-%20face%20and%20outfit%20exactly%20as%20shown.%0A%0AImage%204%20is%20her%20face%3A%20the%20same%20face%2C%20warm%20golden-tan%20skin%2C%20freckles%2C%20gold%20hoops%2C%20sleek%20jet-black%20chin-length%20bob%20with%20a%20centre%20part%2C%20in%20every%20frame.%0A%0AThese%20photos%20give%20identity%20and%20outfit%20only%3B%20their%20grey%20wall%20and%20their%20light%20never%20appear.%0A%0AImage%205%20is%20the%20place%3A%20the%20pale%20limestone%20Trocadero%20terrace%20with%20the%20Eiffel%20Tower%20across%20the%20river%20under%20a%20clean%20blue%20sky%2C%20kept%20exactly%20as%20photographed%2C%20otherwise%20empty.%0A%0ALIGHT%3A%20only%20the%20natural%20late-morning%20sunlight%20of%20Image%205%2C%20the%20sun%20high%20behind%20the%20camera%20and%20out%20of%20frame%3A%20the%20same%20sunlight%20on%20her%20face%2C%20skin%20and%20clothes%20as%20on%20the%20stone%20around%20her%2C%20crisp%20natural%20shadows%20falling%20away%20from%20the%20lens.%20No%20added%20light%20on%20her%3A%20no%20key%20light%2C%20no%20reflector%2C%20no%20rim%20light%2C%20no%20glow.%20Her%20skin%20stays%20matte%20and%20natural%20with%20no%20shine%20and%20no%20blown%20highlights%3B%20the%20exposure%20keeps%20full%20detail%20in%20her%20face%20and%20in%20the%20bright%20stone.%20The%20sun%20itself%20is%20never%20in%20the%20frame%20in%20any%20shot%20-%20no%20sun%20disc%2C%20no%20sunburst%2C%20no%20lens%20flare%3B%20the%20sky%20stays%20an%20even%2C%20clean%20blue.%0A%0ACAMERA%3A%20handheld%20gimbal%20at%20hip%20height%2C%20slightly%20low%2C%2028mm%2C%20moving%20with%20the%20groove%2C%20circling%20her%20and%20pushing%20in%20and%20out%20on%20the%20beat%3B%20she%20fills%20about%20two%20thirds%20of%20the%20frame%20height%3B%20the%20Eiffel%20Tower%20stays%20visible%20behind%20her.%0A%0AFORMAT%20MODE%0A%0AThree%20continuous%20dance%20shots%20joined%20by%20two%20match%20cuts%2C%20at%209.0%20s%20and%2017.0%20s%2C%20each%20exactly%20on%20a%20downbeat.%20Each%20match%20cut%20happens%20in%20the%20middle%20of%20one%20sharp%20dance%20move%3A%20on%20the%20last%20frame%20before%20and%20the%20first%20frame%20after%20the%20cut%20her%20body%20is%20in%20the%20very%20same%20pose%20and%20the%20same%20place%20in%20frame%3B%20only%20the%20camera%20angle%20and%20the%20outfit%20change%2C%20instantly%20and%20totally.%0A%0AFIRST%20FRAME%3A%20Image%205%20with%20Valeria%20in%20LOOK%201%20standing%20in%20the%20middle%20of%20the%20terrace%2C%20whole%20figure%2C%20head%20to%20sneakers%2C%20the%20tower%20above%20her%20right%20shoulder%2C%20chin%20down%2C%20arms%20loose%2C%20waiting%20for%20the%20beat.%0A%0AACTION%0A%0A0.0-2.0%20s%20LOOK%201%3A%20the%20beat%20drops%3B%20she%20snaps%20her%20head%20up%20and%20starts%20an%20afrobeats%20groove%20-%20bouncing%20knees%2C%20rolling%20shoulders%2C%20a%20Shaku%20Shaku%20arm%20swing.%0A%0A2.0-9.0%20s%20LOOK%201%3A%20fast%20legwork%20-%20Zanku%20leg%20kicks%2C%20quick%20cross-steps%2C%20heel%20taps%2C%20a%20shoulder%20shimmy%20toward%20the%20lens%3B%20the%20camera%20circles%20from%20her%20left%20side%20to%20her%20front.%0A%0A9.0%20s%20MATCH%20CUT%201%3A%20on%20the%20downbeat%20she%20hops%2C%20lands%20both%20feet%20with%20a%20hard%20stomp%20and%20swipes%20one%20arm%20across%20her%20body%20-%20cut%20in%20the%20middle%20of%20the%20swipe%20from%20the%20front%20to%20a%20low%20angle%20from%20her%20right%20side%3A%20the%20same%20stomp%20and%20swipe%20complete%20in%20LOOK%202.%0A%0A9.0-17.0%20s%20LOOK%202%3A%20a%20lower%2C%20heavier%20groove%20-%20Gwara%20Gwara%20shoulder%20rolls%2C%20hip%20sways%2C%20a%20slow%20body%20wave%2C%20her%20bob%20swinging%3B%20she%20turns%20her%20back%20to%20the%20camera%20for%20one%20beat%20and%20spins%20back%3B%20the%20waist%20bag%20bounces%20on%20her%20chest.%0A%0A17.0%20s%20MATCH%20CUT%202%3A%20on%20the%20downbeat%20she%20spins%20a%20full%20turn%20and%20claps%20her%20hands%20above%20her%20head%20-%20cut%20in%20the%20middle%20of%20the%20spin%20from%20the%20side%20to%20a%20straight-on%20front%20angle%2C%20a%20little%20wider%3A%20the%20same%20spin%20completes%20and%20the%20clap%20lands%20in%20LOOK%203.%0A%0A17.0-24.0%20s%20LOOK%203%3A%20the%20energy%20peaks%20-%20Azonto%20steps%2C%20quick%20footwork%3B%20she%20pulls%20the%20cap%20brim%20down%20and%20points%20at%20the%20lens%20on%20a%20clap%2C%20then%20pushes%20toward%20the%20lens%20so%20the%20large%20ice-blue%20HIGZ%20flash%20across%20the%20front%20of%20the%20cobalt%20puffer%20fills%20the%20camera%20for%20one%20beat%2C%20and%20steps%20back.%0A%0A24.0%20s%3A%20the%20music%20hits%20a%20final%20accent%3B%20she%20plants%20her%20feet%20shoulder-wide%2C%20crosses%20her%20arms%20over%20her%20chest%2C%20lifts%20her%20chin%20and%20holds%20a%20proud%20grin%20straight%20into%20the%20lens.%0A%0A24.0-30.0%20s%3A%20she%20holds%20the%20pose%2C%20only%20breathing%20and%20a%20small%20smile%3B%20the%20camera%20slowly%20dollies%20straight%20back%20and%20rises%20a%20little%2C%20revealing%20the%20whole%20terrace%20and%20the%20full%20Eiffel%20Tower%20above%20her%3B%20the%20music%20plays%20on%20to%20the%20end.%0A%0APERFORMANCE%3A%20Valeria%20dances%20with%20joy%20and%20swagger%2C%20loose%20and%20exactly%20on%20the%20beat%3B%20real%2C%20natural%20skin%2C%20living%20eyes%2C%20natural%20blinking.%0A%0APOSITIVE%20LOCKS%0A%0AOne%20dancer%20only%2C%20the%20same%20face%20and%20the%20same%20black%20bob%20in%20every%20frame.%20Exactly%20three%20outfits%20in%20this%20order%3A%20LOOK%201%2C%20LOOK%202%2C%20LOOK%203%2C%20each%20complete%20from%20headwear%20to%20sneakers%3B%20each%20change%20happens%20only%20on%20its%20match%20cut%2C%20instant%20and%20total%2C%20never%20a%20blend.%20The%20place%20stays%20the%20same%20sunny%20Trocadero%20with%20the%20Eiffel%20Tower.%20Every%20HIGZ%20mark%20stays%20sharp%20and%20correctly%20spelled%3B%20nothing%20else%20carries%20a%20brand%2C%20a%20letter%20or%20a%20number.%20No%20captions%2C%20no%20on-screen%20text%2C%20no%20watermark.%0A%0AAudio%3A%20afrobeats%20instrumental%2C%20sneakers%20on%20stone%2C%20cloth%2C%20a%20whoosh%20and%20a%20bass%20drop%20on%20each%20match%20cut.%20No%20dialogue%2C%20no%20vocals%2C%20no%20narration.%20No%20subtitles.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fa7f9e9cc-fcde-42f6-9c57-33025fb39bd4.png%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fc3e3919a-43a7-4d80-996a-945ef432e948.png%0A-%20Image%203%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F0a958c3d-0217-42c2-8d6f-1b5750a9253a.png%0A-%20Image%204%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F09c5046a-f188-4ffc-a54d-f091ad0e4f55.png%0A-%20Image%205%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F51a7e14c-9415-4058-b835-e331909e7df9.png&model=claude-fable-5-2>

I also made a 45-second treadmill video, where the outfits and seasons change while the mannequin keeps walking.



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/e82e1a9b-ed78-4eb4-945f-e07c00167f6a.mp4>)

Here is the prompt for a 30-second version with ten looks. The thirty product sheets below are its references: attach them in this order.

Image 1 = Hoodie

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/41c31a8a-1692-4fee-9a68-698032ec2bbd.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/1b658c81-5a74-4f22-a4d7-a9d50472a94f.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/5b59c95a-a600-4455-bbaf-e94c11db3f88.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/1fb5d706-0363-4d78-b0f7-47bd1b45cd53.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/18e1d0c8-20a6-459f-a8e9-fcbdcac22b93.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/10c74811-c30c-4e3e-a275-d542d8c950b6.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/24369d3c-3a5f-4c24-9267-b6b2ca356be3.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/c423ad0d-4fc0-45fb-8609-cbb0eb409995.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/78e4861d-44e8-4d09-bd48-ace5a3202b00.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/b2b65e98-656c-4c80-a552-6080831f9b08.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/37be1906-5c3d-47df-a2eb-6112e3b16ff7.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/01d43e98-1f06-4290-a914-8ef6dcb7efb4.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/9bf11d11-ef3d-4434-8f10-b7cd261f017b.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/8fe828dd-932c-442b-99f3-6539576e30ae.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/4335975e-d6e0-40ef-ad10-526d5126b313.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/5b805d8f-a165-4045-af5f-a22f0a885ac8.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/34a29c41-fe0b-46c9-aea0-4e0664f92cf9.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/d8333634-fc24-4e5f-8999-6073436f5598.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/cf91ece0-0870-464d-a3b9-614424a74e7b.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/a912d12d-4929-4811-aaea-ff8c805ec5c1.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/5ff20691-7139-4dca-aab5-0c6879a10837.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/d9c32ca6-8892-49bd-95fa-232467398a45.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/f75cf346-e855-417f-a786-9704584dbdc6.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/4327995f-8bf1-43e0-bf96-cd02d953e48f.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/a8fb6b80-562a-4582-a0ea-cc9a0039043b.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/b05bc669-4b96-45a8-9c14-d2300f6ee4af.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/bd51a2dd-c0cd-48ff-a037-374842a38f5a.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/18f0bc56-be21-4e92-8ff4-7526a1d3fa52.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/f702ca09-aa45-42a7-8b80-173e6a8b6fe2.png>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/c01ed494-3e75-4ac7-8bf2-5134409ed892.png>)

~~~text
ACTIVE REFERENCES
Every image below is a white-background product sheet of ONE item. It defines that item's shape, colours, materials, prints and logo placement only; the sheet layout and extra views are not inherited.
Error while loadingthe media...@Image 1 = Hoodie
Error while loadingthe media...
Error while loadingthe media...@Image 2 = IcePuffer
Error while loadingthe media...
Error while loadingthe media...@Image 3 = NavyTrapper
Error while loadingthe media...
Error while loadingthe media...@Image 4 = LightJeans
Error while loadingthe media...
Error while loadingthe media...@Image 5 = WhiteSneakers
Error while loadingthe media...
Error while loadingthe media...@Image 6 = Crossbody
Error while loadingthe media...
Error while loadingthe media...@Image 7 = CreamTee
Error while loadingthe media...
Error while loadingthe media...@Image 8 = BluePuffer
Error while loadingthe media...
Error while loadingthe media...@Image 9 = BlueCap
Error while loadingthe media...
Error while loadingthe media...@Image 10 = DarkJeans
Error while loadingthe media...
Error while loadingthe media...@Image 11 = BlueRunners
Error while loadingthe media...
Error while loadingthe media...@Image 12 = CanvasTote
Error while loadingthe media...
Error while loadingthe media...@Image 13 = LimeTee
Error while loadingthe media...
Error while loadingthe media...@Image 14 = BlackPuffer
Error while loadingthe media...
Error while loadingthe media...@Image 15 = BlackBeanie
Error while loadingthe media...
Error while loadingthe media...@Image 16 = GreySweats
Error while loadingthe media...
Error while loadingthe media...@Image 17 = LimeRunners
Error while loadingthe media...
Error while loadingthe media...@Image 18 = OliveTee
Error while loadingthe media...
Error while loadingthe media...@Image 19 = EarthCheckPuffer
Error while loadingthe media...
Error while loadingthe media...@Image 20 = BrownCap
Error while loadingthe media...
Error while loadingthe media...@Image 21 = OliveWaistBag
Error while loadingthe media...
Error while loadingthe media...@Image 22 = BurgundyTee
Error while loadingthe media...
Error while loadingthe media...@Image 23 = Vest
Error while loadingthe media...
Error while loadingthe media...@Image 24 = BurgundySocks
Error while loadingthe media...
Error while loadingthe media...@Image 25 = TartanTote
Error while loadingthe media...
Error while loadingthe media...@Image 26 = BlueLongsleeve
Error while loadingthe media...
Error while loadingthe media...@Image 27 = BlueShell
Error while loadingthe media...
Error while loadingthe media...@Image 28 = BlueSweats
Error while loadingthe media...
Error while loadingthe media...@Image 29 = WhiteSocks
Error while loadingthe media...
Error while loadingthe media...@Image 30 = BlueWaistBag
Error while loadingthe media...

STYLE
Vertical minimalist streetwear lookbook worn by one faceless, all-black living mannequin, photorealistic, crisp editorial look, filmed as one locked-off full-length shot in which the season changes with the clothes.
Location: one spot in a wide, empty mountain valley, seen in four seasons. On the right third a slim matte-black treadmill pad without handrails sits on a low concrete slab, angled toward the lower left corner. On the left third grows one big old tree; behind them an open field runs to far mountains. The pad, the slab, the tree, the mountains and the framing are identical in every season.

LIGHTING
Sun from the upper left in every season, with a real shadow side on every fold; the WALKER's soft shadow lies on the slab.

COLOR
Each season in its own clean palette around a matte-black figure; the clothes keep their true colours.

CAMERA
30 seconds, one locked-off shot on a tripod from the first frame to the last: a full-length wide shot from hip height, the frame rock-steady. All the movement is the WALKER's own, at real speed: one bar of music per look.
The pad's belt runs backward under the sneakers, so the WALKER stays on one spot on the right third, body in three-quarter view, left shoulder and left leg nearer the lens, the black head pointing to screen-left.
PACE: in every look the WALKER walks at an unhurried, even pace, one easy step on every beat, arms swinging low and loose. Only in the sport looks marked JOG does it break into a light, easy jog, elbows bent.
STRIDE CUT: a hard cut on the downbeat at the instant the left heel lands on the belt: the WALKER is in the next look and the valley is in the season that look names, on the same spot; pad, slab, tree, mountains and camera unchanged.

RULES
1. The WALKER is the only figure in the film and the same one in every look: a living mannequin sealed in matte black. Its head, neck and hands are black fabric in every frame; skin, hair and facial features never show. Each look is worn over the black suit; 'bare black head' means no headwear.
2. An item is worn only in the looks that name it; the look and the season change only on a STRIDE CUT, always together.
3. Every item matches its reference in colour, print and logo placement. The only lettering in the film is the wordmark HIGZ on the items.

CHARACTERS
WALKER — a living mannequin: a tall athletic figure sealed from head to toe in a seamless matte-black morphsuit. The head is a smooth black egg with no eyes, nose, mouth or hair; the neck is black; the hands are in black gloves. It moves loosely and naturally, the chest rising with breath.

SEASONS
WINTER: deep snow on the field, the tree bare and white with frost, a pale low sun, slow snowflakes falling.
SPRING: fresh short grass, the tree in white blossom, petals drifting on a light wind, a soft bright sky.
SUMMER: tall green grass with red poppies, the tree in full dark-green leaf, a high warm sun, a deep blue sky with white clouds.
AUTUMN: the grass gone golden, the tree in orange and red leaf, leaves falling and blowing across the slab, a low amber sun and thin mist.

ACTION TIMING
0-2.5s — SHOT 1 — BARE SUIT, GREY MIST, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: The WALKER walks on the pad at an unhurried, even pace, one easy step on every beat, in the bare black morphsuit and WhiteSneakers, in a grey dawn mist that hides the season: rolls the shoulders, shakes out both gloved hands, then lifts the right hand and snaps its fingers on the downbeat. END STATE: the snap.

2.5-5s — SHOT 2 — LOOK 1, WINTER, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: STRIDE CUT into WINTER. Look 1 on the black WALKER: NavyTrapper, IcePuffer open over the light-blue Hoodie, LightJeans, WhiteSneakers. Walking on at the same even pace, arms loose, the WALKER tugs both earflaps of NavyTrapper down, then shoves both hands into the pockets of IcePuffer, the Hoodie print showing between its open fronts.

5-7.5s — SHOT 3 — LOOK 2, SPRING, JOG, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: STRIDE CUT into SPRING. Look 2 on the black WALKER: BlackBeanie, LimeTee, GreySweats, LimeRunners. JOG: the WALKER breaks into a light, easy jog, elbows bent, black forearms bare below the sleeves; the lime leg print of GreySweats flashes on the near leg at every stride, the lime mark of LimeTee on the chest.

7.5-10s — SHOT 4 — LOOK 3, AUTUMN, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: STRIDE CUT into AUTUMN. Look 3 on the black WALKER: BrownCap, EarthCheckPuffer zipped, DarkJeans, BlueRunners. The WALKER flips the collar of EarthCheckPuffer up with both gloved hands, brushes a fallen leaf off one shoulder and tips the brim of BrownCap down.

10-12.5s — SHOT 5 — LOOK 4, SUMMER, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: STRIDE CUT into SUMMER. Look 4 on the black WALKER, bare black head: BurgundyTee, LightJeans, BurgundySocks, WhiteSneakers, TartanTote on the shoulder. The WALKER lets TartanTote slide off the shoulder into one hand and swings it like a pendulum in time with the stride; BurgundySocks show above WhiteSneakers at every step.

12.5-15s — SHOT 6 — LOOK 5, WINTER, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: STRIDE CUT into WINTER, the snow falling thicker. Look 5 on the black WALKER: BlueCap, BluePuffer zipped, DarkJeans, BlueRunners, CanvasTote in one hand. The WALKER lifts CanvasTote in both hands to chest height, its red HIGZ print toward the lens, drops it back to one hand and turns the brim of BlueCap to the side.

15-17.5s — SHOT 7 — LOOK 6, SUMMER, JOG, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: STRIDE CUT into SUMMER. Look 6 on the black WALKER, bare black head: OliveTee, GreySweats, LimeRunners, OliveWaistBag across the chest. JOG: a light, easy jog, OliveWaistBag snug across the chest over the gold mark of OliveTee; the WALKER throws two soft jabs with its black fists and jogs on.

17.5-20s — SHOT 8 — LOOK 7, WINTER, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: STRIDE CUT into WINTER, a hard wind driving the snow from the left. Look 7 on the black WALKER: BlackBeanie, BlackPuffer zipped, DarkJeans, LimeRunners. The WALKER drags the zip of BlackPuffer up to the chin, pulls BlackBeanie low and digs both fists into the puffer pockets, shoulders leaning into the wind.

20-22.5s — SHOT 9 — LOOK 8, SUMMER, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: STRIDE CUT into SUMMER. Look 8 on the black WALKER, bare black head: CreamTee, BlueSweats, WhiteSocks, WhiteSneakers, Crossbody. At the same even pace the WALKER swings Crossbody round from the hip to the chest and hooks both thumbs in the pockets of BlueSweats, the white leg print and WhiteSocks showing above WhiteSneakers.

22.5-25s — SHOT 10 — LOOK 9, AUTUMN, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: STRIDE CUT into AUTUMN. Look 9 on the black WALKER, bare black head: Vest zipped over BlueLongsleeve, LightJeans, WhiteSneakers. The WALKER drags the zip of Vest down, opening it on the print of BlueLongsleeve, and pushes both sleeves up to the black elbows.

25-30s — SHOT 11 — LOOK 10, SPRING RAIN, JOG, FACELESS BLACK WALKER, RIGHT THIRD, FIELD BEYOND: STRIDE CUT into SPRING under a grey sky and steady rain. Look 10 on the black WALKER, bare black head: BlueShell zipped, BlueSweats, WhiteSocks, BlueRunners, BlueWaistBag at the hip. 25-27.5s: JOG: a light, easy jog in the rain; the WALKER pops the collar of BlueShell up round its black neck, rain beading on the shell and on the smooth black head, and taps BlueWaistBag at the hip. 27.5-30s: it slows to a calm walk, turns the black head to the lens and opens both arms wide, gloved palms up to the rain, on the last downbeat. END STATE: the WALKER walking on, unhurried, in Look 10 in the rain.

AUDIO
[Music] a laid-back hip-hop beat at 96 BPM, one bar per look; every STRIDE CUT lands on a downbeat.
[Sound design] the hum of the pad's belt, sneaker steps in time, fabric swish, zips, one finger snap. [Dialogue] none.

HOLD FOR THE FULL TIMELINE
One faceless matte-black figure from the first frame to the last: black egg head, black neck, black gloves under every look; the valley holds no one else.
One locked-off full-length frame for the whole film; only the clothes and the season change, on the beat. A calm walk; a light jog only in the three looks marked JOG.
Clean picture: free of subtitles and watermarks.
~~~

<https://claude.ai/new?q=ACTIVE%20REFERENCES%0AEvery%20image%20below%20is%20a%20white-background%20product%20sheet%20of%20ONE%20item.%20It%20defines%20that%20item%27s%20shape%2C%20colours%2C%20materials%2C%20prints%20and%20logo%20placement%20only%3B%20the%20sheet%20layout%20and%20extra%20views%20are%20not%20inherited.%0AImage%201%20%3D%20Hoodie%0AImage%202%20%3D%20IcePuffer%0AImage%203%20%3D%20NavyTrapper%0AImage%204%20%3D%20LightJeans%0AImage%205%20%3D%20WhiteSneakers%0AImage%206%20%3D%20Crossbody%0AImage%207%20%3D%20CreamTee%0AImage%208%20%3D%20BluePuffer%0AImage%209%20%3D%20BlueCap%0AImage%2010%20%3D%20DarkJeans%0AImage%2011%20%3D%20BlueRunners%0AImage%2012%20%3D%20CanvasTote%0AImage%2013%20%3D%20LimeTee%0AImage%2014%20%3D%20BlackPuffer%0AImage%2015%20%3D%20BlackBeanie%0AImage%2016%20%3D%20GreySweats%0AImage%2017%20%3D%20LimeRunners%0AImage%2018%20%3D%20OliveTee%0AImage%2019%20%3D%20EarthCheckPuffer%0AImage%2020%20%3D%20BrownCap%0AImage%2021%20%3D%20OliveWaistBag%0AImage%2022%20%3D%20BurgundyTee%0AImage%2023%20%3D%20Vest%0AImage%2024%20%3D%20BurgundySocks%0AImage%2025%20%3D%20TartanTote%0AImage%2026%20%3D%20BlueLongsleeve%0AImage%2027%20%3D%20BlueShell%0AImage%2028%20%3D%20BlueSweats%0AImage%2029%20%3D%20WhiteSocks%0AImage%2030%20%3D%20BlueWaistBag%0A%0ASTYLE%0AVertical%20minimalist%20streetwear%20lookbook%20worn%20by%20one%20faceless%2C%20all-black%20living%20mannequin%2C%20photorealistic%2C%20crisp%20editorial%20look%2C%20filmed%20as%20one%20locked-off%20full-length%20shot%20in%20which%20the%20season%20changes%20with%20the%20clothes.%0ALocation%3A%20one%20spot%20in%20a%20wide%2C%20empty%20mountain%20valley%2C%20seen%20in%20four%20seasons.%20On%20the%20right%20third%20a%20slim%20matte-black%20treadmill%20pad%20without%20handrails%20sits%20on%20a%20low%20concrete%20slab%2C%20angled%20toward%20the%20lower%20left%20corner.%20On%20the%20left%20third%20grows%20one%20big%20old%20tree%3B%20behind%20them%20an%20open%20field%20runs%20to%20far%20mountains.%20The%20pad%2C%20the%20slab%2C%20the%20tree%2C%20the%20mountains%20and%20the%20framing%20are%20identical%20in%20every%20season.%0A%0ALIGHTING%0ASun%20from%20the%20upper%20left%20in%20every%20season%2C%20with%20a%20real%20shadow%20side%20on%20every%20fold%3B%20the%20WALKER%27s%20soft%20shadow%20lies%20on%20the%20slab.%0A%0ACOLOR%0AEach%20season%20in%20its%20own%20clean%20palette%20around%20a%20matte-black%20figure%3B%20the%20clothes%20keep%20their%20true%20colours.%0A%0ACAMERA%0A30%20seconds%2C%20one%20locked-off%20shot%20on%20a%20tripod%20from%20the%20first%20frame%20to%20the%20last%3A%20a%20full-length%20wide%20shot%20from%20hip%20height%2C%20the%20frame%20rock-steady.%20All%20the%20movement%20is%20the%20WALKER%27s%20own%2C%20at%20real%20speed%3A%20one%20bar%20of%20music%20per%20look.%0AThe%20pad%27s%20belt%20runs%20backward%20under%20the%20sneakers%2C%20so%20the%20WALKER%20stays%20on%20one%20spot%20on%20the%20right%20third%2C%20body%20in%20three-quarter%20view%2C%20left%20shoulder%20and%20left%20leg%20nearer%20the%20lens%2C%20the%20black%20head%20pointing%20to%20screen-left.%0APACE%3A%20in%20every%20look%20the%20WALKER%20walks%20at%20an%20unhurried%2C%20even%20pace%2C%20one%20easy%20step%20on%20every%20beat%2C%20arms%20swinging%20low%20and%20loose.%20Only%20in%20the%20sport%20looks%20marked%20JOG%20does%20it%20break%20into%20a%20light%2C%20easy%20jog%2C%20elbows%20bent.%0ASTRIDE%20CUT%3A%20a%20hard%20cut%20on%20the%20downbeat%20at%20the%20instant%20the%20left%20heel%20lands%20on%20the%20belt%3A%20the%20WALKER%20is%20in%20the%20next%20look%20and%20the%20valley%20is%20in%20the%20season%20that%20look%20names%2C%20on%20the%20same%20spot%3B%20pad%2C%20slab%2C%20tree%2C%20mountains%20and%20camera%20unchanged.%0A%0ARULES%0A1.%20The%20WALKER%20is%20the%20only%20figure%20in%20the%20film%20and%20the%20same%20one%20in%20every%20look%3A%20a%20living%20mannequin%20sealed%20in%20matte%20black.%20Its%20head%2C%20neck%20and%20hands%20are%20black%20fabric%20in%20every%20frame%3B%20skin%2C%20hair%20and%20facial%20features%20never%20show.%20Each%20look%20is%20worn%20over%20the%20black%20suit%3B%20%27bare%20black%20head%27%20means%20no%20headwear.%0A2.%20An%20item%20is%20worn%20only%20in%20the%20looks%20that%20name%20it%3B%20the%20look%20and%20the%20season%20change%20only%20on%20a%20STRIDE%20CUT%2C%20always%20together.%0A3.%20Every%20item%20matches%20its%20reference%20in%20colour%2C%20print%20and%20logo%20placement.%20The%20only%20lettering%20in%20the%20film%20is%20the%20wordmark%20HIGZ%20on%20the%20items.%0A%0ACHARACTERS%0AWALKER%20%E2%80%94%20a%20living%20mannequin%3A%20a%20tall%20athletic%20figure%20sealed%20from%20head%20to%20toe%20in%20a%20seamless%20matte-black%20morphsuit.%20The%20head%20is%20a%20smooth%20black%20egg%20with%20no%20eyes%2C%20nose%2C%20mouth%20or%20hair%3B%20the%20neck%20is%20black%3B%20the%20hands%20are%20in%20black%20gloves.%20It%20moves%20loosely%20and%20naturally%2C%20the%20chest%20rising%20with%20breath.%0A%0ASEASONS%0AWINTER%3A%20deep%20snow%20on%20the%20field%2C%20the%20tree%20bare%20and%20white%20with%20frost%2C%20a%20pale%20low%20sun%2C%20slow%20snowflakes%20falling.%0ASPRING%3A%20fresh%20short%20grass%2C%20the%20tree%20in%20white%20blossom%2C%20petals%20drifting%20on%20a%20light%20wind%2C%20a%20soft%20bright%20sky.%0ASUMMER%3A%20tall%20green%20grass%20with%20red%20poppies%2C%20the%20tree%20in%20full%20dark-green%20leaf%2C%20a%20high%20warm%20sun%2C%20a%20deep%20blue%20sky%20with%20white%20clouds.%0AAUTUMN%3A%20the%20grass%20gone%20golden%2C%20the%20tree%20in%20orange%20and%20red%20leaf%2C%20leaves%20falling%20and%20blowing%20across%20the%20slab%2C%20a%20low%20amber%20sun%20and%20thin%20mist.%0A%0AACTION%20TIMING%0A0-2.5s%20%E2%80%94%20SHOT%201%20%E2%80%94%20BARE%20SUIT%2C%20GREY%20MIST%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20The%20WALKER%20walks%20on%20the%20pad%20at%20an%20unhurried%2C%20even%20pace%2C%20one%20easy%20step%20on%20every%20beat%2C%20in%20the%20bare%20black%20morphsuit%20and%20WhiteSneakers%2C%20in%20a%20grey%20dawn%20mist%20that%20hides%20the%20season%3A%20rolls%20the%20shoulders%2C%20shakes%20out%20both%20gloved%20hands%2C%20then%20lifts%20the%20right%20hand%20and%20snaps%20its%20fingers%20on%20the%20downbeat.%20END%20STATE%3A%20the%20snap.%0A%0A2.5-5s%20%E2%80%94%20SHOT%202%20%E2%80%94%20LOOK%201%2C%20WINTER%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20STRIDE%20CUT%20into%20WINTER.%20Look%201%20on%20the%20black%20WALKER%3A%20NavyTrapper%2C%20IcePuffer%20open%20over%20the%20light-blue%20Hoodie%2C%20LightJeans%2C%20WhiteSneakers.%20Walking%20on%20at%20the%20same%20even%20pace%2C%20arms%20loose%2C%20the%20WALKER%20tugs%20both%20earflaps%20of%20NavyTrapper%20down%2C%20then%20shoves%20both%20hands%20into%20the%20pockets%20of%20IcePuffer%2C%20the%20Hoodie%20print%20showing%20between%20its%20open%20fronts.%0A%0A5-7.5s%20%E2%80%94%20SHOT%203%20%E2%80%94%20LOOK%202%2C%20SPRING%2C%20JOG%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20STRIDE%20CUT%20into%20SPRING.%20Look%202%20on%20the%20black%20WALKER%3A%20BlackBeanie%2C%20LimeTee%2C%20GreySweats%2C%20LimeRunners.%20JOG%3A%20the%20WALKER%20breaks%20into%20a%20light%2C%20easy%20jog%2C%20elbows%20bent%2C%20black%20forearms%20bare%20below%20the%20sleeves%3B%20the%20lime%20leg%20print%20of%20GreySweats%20flashes%20on%20the%20near%20leg%20at%20every%20stride%2C%20the%20lime%20mark%20of%20LimeTee%20on%20the%20chest.%0A%0A7.5-10s%20%E2%80%94%20SHOT%204%20%E2%80%94%20LOOK%203%2C%20AUTUMN%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20STRIDE%20CUT%20into%20AUTUMN.%20Look%203%20on%20the%20black%20WALKER%3A%20BrownCap%2C%20EarthCheckPuffer%20zipped%2C%20DarkJeans%2C%20BlueRunners.%20The%20WALKER%20flips%20the%20collar%20of%20EarthCheckPuffer%20up%20with%20both%20gloved%20hands%2C%20brushes%20a%20fallen%20leaf%20off%20one%20shoulder%20and%20tips%20the%20brim%20of%20BrownCap%20down.%0A%0A10-12.5s%20%E2%80%94%20SHOT%205%20%E2%80%94%20LOOK%204%2C%20SUMMER%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20STRIDE%20CUT%20into%20SUMMER.%20Look%204%20on%20the%20black%20WALKER%2C%20bare%20black%20head%3A%20BurgundyTee%2C%20LightJeans%2C%20BurgundySocks%2C%20WhiteSneakers%2C%20TartanTote%20on%20the%20shoulder.%20The%20WALKER%20lets%20TartanTote%20slide%20off%20the%20shoulder%20into%20one%20hand%20and%20swings%20it%20like%20a%20pendulum%20in%20time%20with%20the%20stride%3B%20BurgundySocks%20show%20above%20WhiteSneakers%20at%20every%20step.%0A%0A12.5-15s%20%E2%80%94%20SHOT%206%20%E2%80%94%20LOOK%205%2C%20WINTER%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20STRIDE%20CUT%20into%20WINTER%2C%20the%20snow%20falling%20thicker.%20Look%205%20on%20the%20black%20WALKER%3A%20BlueCap%2C%20BluePuffer%20zipped%2C%20DarkJeans%2C%20BlueRunners%2C%20CanvasTote%20in%20one%20hand.%20The%20WALKER%20lifts%20CanvasTote%20in%20both%20hands%20to%20chest%20height%2C%20its%20red%20HIGZ%20print%20toward%20the%20lens%2C%20drops%20it%20back%20to%20one%20hand%20and%20turns%20the%20brim%20of%20BlueCap%20to%20the%20side.%0A%0A15-17.5s%20%E2%80%94%20SHOT%207%20%E2%80%94%20LOOK%206%2C%20SUMMER%2C%20JOG%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20STRIDE%20CUT%20into%20SUMMER.%20Look%206%20on%20the%20black%20WALKER%2C%20bare%20black%20head%3A%20OliveTee%2C%20GreySweats%2C%20LimeRunners%2C%20OliveWaistBag%20across%20the%20chest.%20JOG%3A%20a%20light%2C%20easy%20jog%2C%20OliveWaistBag%20snug%20across%20the%20chest%20over%20the%20gold%20mark%20of%20OliveTee%3B%20the%20WALKER%20throws%20two%20soft%20jabs%20with%20its%20black%20fists%20and%20jogs%20on.%0A%0A17.5-20s%20%E2%80%94%20SHOT%208%20%E2%80%94%20LOOK%207%2C%20WINTER%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20STRIDE%20CUT%20into%20WINTER%2C%20a%20hard%20wind%20driving%20the%20snow%20from%20the%20left.%20Look%207%20on%20the%20black%20WALKER%3A%20BlackBeanie%2C%20BlackPuffer%20zipped%2C%20DarkJeans%2C%20LimeRunners.%20The%20WALKER%20drags%20the%20zip%20of%20BlackPuffer%20up%20to%20the%20chin%2C%20pulls%20BlackBeanie%20low%20and%20digs%20both%20fists%20into%20the%20puffer%20pockets%2C%20shoulders%20leaning%20into%20the%20wind.%0A%0A20-22.5s%20%E2%80%94%20SHOT%209%20%E2%80%94%20LOOK%208%2C%20SUMMER%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20STRIDE%20CUT%20into%20SUMMER.%20Look%208%20on%20the%20black%20WALKER%2C%20bare%20black%20head%3A%20CreamTee%2C%20BlueSweats%2C%20WhiteSocks%2C%20WhiteSneakers%2C%20Crossbody.%20At%20the%20same%20even%20pace%20the%20WALKER%20swings%20Crossbody%20round%20from%20the%20hip%20to%20the%20chest%20and%20hooks%20both%20thumbs%20in%20the%20pockets%20of%20BlueSweats%2C%20the%20white%20leg%20print%20and%20WhiteSocks%20showing%20above%20WhiteSneakers.%0A%0A22.5-25s%20%E2%80%94%20SHOT%2010%20%E2%80%94%20LOOK%209%2C%20AUTUMN%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20STRIDE%20CUT%20into%20AUTUMN.%20Look%209%20on%20the%20black%20WALKER%2C%20bare%20black%20head%3A%20Vest%20zipped%20over%20BlueLongsleeve%2C%20LightJeans%2C%20WhiteSneakers.%20The%20WALKER%20drags%20the%20zip%20of%20Vest%20down%2C%20opening%20it%20on%20the%20print%20of%20BlueLongsleeve%2C%20and%20pushes%20both%20sleeves%20up%20to%20the%20black%20elbows.%0A%0A25-30s%20%E2%80%94%20SHOT%2011%20%E2%80%94%20LOOK%2010%2C%20SPRING%20RAIN%2C%20JOG%2C%20FACELESS%20BLACK%20WALKER%2C%20RIGHT%20THIRD%2C%20FIELD%20BEYOND%3A%20STRIDE%20CUT%20into%20SPRING%20under%20a%20grey%20sky%20and%20steady%20rain.%20Look%2010%20on%20the%20black%20WALKER%2C%20bare%20black%20head%3A%20BlueShell%20zipped%2C%20BlueSweats%2C%20WhiteSocks%2C%20BlueRunners%2C%20BlueWaistBag%20at%20the%20hip.%2025-27.5s%3A%20JOG%3A%20a%20light%2C%20easy%20jog%20in%20the%20rain%3B%20the%20WALKER%20pops%20the%20collar%20of%20BlueShell%20up%20round%20its%20black%20neck%2C%20rain%20beading%20on%20the%20shell%20and%20on%20the%20smooth%20black%20head%2C%20and%20taps%20BlueWaistBag%20at%20the%20hip.%2027.5-30s%3A%20it%20slows%20to%20a%20calm%20walk%2C%20turns%20the%20black%20head%20to%20the%20lens%20and%20opens%20both%20arms%20wide%2C%20gloved%20palms%20up%20to%20the%20rain%2C%20on%20the%20last%20downbeat.%20END%20STATE%3A%20the%20WALKER%20walking%20on%2C%20unhurried%2C%20in%20Look%2010%20in%20the%20rain.%0A%0AAUDIO%0A%5BMusic%5D%20a%20laid-back%20hip-hop%20beat%20at%2096%20BPM%2C%20one%20bar%20per%20look%3B%20every%20STRIDE%20CUT%20lands%20on%20a%20downbeat.%0A%5BSound%20design%5D%20the%20hum%20of%20the%20pad%27s%20belt%2C%20sneaker%20steps%20in%20time%2C%20fabric%20swish%2C%20zips%2C%20one%20finger%20snap.%20%5BDialogue%5D%20none.%0A%0AHOLD%20FOR%20THE%20FULL%20TIMELINE%0AOne%20faceless%20matte-black%20figure%20from%20the%20first%20frame%20to%20the%20last%3A%20black%20egg%20head%2C%20black%20neck%2C%20black%20gloves%20under%20every%20look%3B%20the%20valley%20holds%20no%20one%20else.%0AOne%20locked-off%20full-length%20frame%20for%20the%20whole%20film%3B%20only%20the%20clothes%20and%20the%20season%20change%2C%20on%20the%20beat.%20A%20calm%20walk%3B%20a%20light%20jog%20only%20in%20the%20three%20looks%20marked%20JOG.%0AClean%20picture%3A%20free%20of%20subtitles%20and%20watermarks.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fd997af5f-1b0b-4b46-8bbf-93a84a41a485.webp%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fcaf78bef-f0b4-4d7d-a443-6fb068867ab9.webp%0A-%20Image%203%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F72c3d88e-16d9-4897-892c-1879e5fa6d28.webp%0A-%20Image%204%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F00886705-93d6-4471-a236-1464157b8bc0.png%0A-%20Image%205%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F200c1920-2486-402a-a395-d8ecf589c405.png%0A-%20Image%206%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Ff9014426-649d-4be9-b70f-d08a539c97cf.png%0A-%20Image%207%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Faeae0bb9-c098-43bd-b20b-4a900c4c70cb.png%0A-%20Image%208%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fc6ab7331-9a7f-4eee-941d-e68ca0275016.png%0A-%20Image%209%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fff5bafee-eb8a-499b-9735-1a40b3e2c8c5.png%0A-%20Image%2010%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F18be7e85-0ac9-4862-aea6-77b10de0a9c6.png%0A-%20Image%2011%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F5f37938b-2c18-4105-bdfb-e4d36f3adc53.png%0A-%20Image%2012%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fa4ddad25-5a89-4530-909c-bfcc8affb1ea.png%0A-%20Image%2013%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F1dd105a6-fe5a-4c31-ae00-b07e6d09fffd.png%0A-%20Image%2014%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fe02b2848-545d-4ab4-bbe6-7d3181e16b3a.png%0A-%20Image%2015%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F144ac231-a295-4e15-ae94-e282431ee5eb_resize.jpg%0A-%20Image%2016%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fa5c298df-3fd1-4bc8-9d6f-48f9d877d23b_resize.jpg%0A-%20Image%2017%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F82eee654-9897-4ec4-b7c8-186ba3c41040_resize.jpg%0A-%20Image%2018%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Ff94a37d4-4d72-4052-9899-92d0f61c90d2_resize.jpg%0A-%20Image%2019%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fc874db39-31b8-43cc-97fc-1fdd3e9485fb.png%0A-%20Image%2020%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fbe8b186e-2e33-4ae8-83a5-d3b7da05de63.png%0A-%20Image%2021%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F442a14ad-9bfc-4ea0-b41f-f6039c02f341.png%0A-%20Image%2022%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Ff304b06a-993d-412b-b420-0c12d52a697a.png%0A-%20Image%2023%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F41c31a8a-1692-4fee-9a68-698032ec2bbd.png%0A-%20Image%2024%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F1b658c81-5a74-4f22-a4d7-a9d50472a94f.png%0A-%20Image%2025%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F5b59c95a-a600-4455-bbaf-e94c11db3f88.png%0A-%20Image%2026%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F1fb5d706-0363-4d78-b0f7-47bd1b45cd53.png%0A-%20Image%2027%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F18e1d0c8-20a6-459f-a8e9-fcbdcac22b93.png%0A-%20Image%2028%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F10c74811-c30c-4e3e-a275-d542d8c950b6.png%0A-%20Image%2029%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F24369d3c-3a5f-4c24-9267-b6b2ca356be3.png%0A-%20Image%2030%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fc423ad0d-4fc0-45fb-8609-cbb0eb409995.png&model=claude-fable-5-2>




## Step 6: Commercial ads

Next, let’s make a commercial. Here are three different directions for the same brand: a studio lookbook, a sports ad and a looping video banner. Use the HF Garment Sheets Skill to prepare the front, back and detail views of each product, then attach the matching sheets to the video prompt.

hf-garment-sheets-skill.skill
SKIL






[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/48f5e4e5-fd2a-4287-8d8a-dc17a75443f5.mp4>)




For this 45-second sports ad, I give HappyWan four athlete references and four locations, then describe the action, camera movements and cuts. The video below is the edited final version.

### A 45-second sports ad



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/91d00748-e925-48b6-98d2-0e496e8c864b.mp4>)

~~~text
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Sound: one driving cinematic sports anthem at 140 BPM from the first frame to the last - heavy taiko drums, distorted sub bass, a rising synth-brass hook - hitting hard on every scene change, plus sound effects on their frames: wind and snow roar, skis carving, trail footsteps and steady breathing, skateboard wheels on concrete and the pop of the tail, chalk slaps on rock; free of voices.

SCENE CONTEXT

Vertical 9:16 spec commercial for the streetwear brand HIGZ, 45 seconds: four athletes in four extreme places, all wearing HIGZ. Epic, fast, physical, cut hard on the beat.

Reference media: eight images; zero video and zero audio references.

Image 1 is ERIK, the freeride skier - copper-red beard, wind-burned face; ice-blue hooded HIGZ puffer, navy trapper hat with the ice-blue flash, navy technical trousers, teal backpack with the ice-blue flash. Exactly as shown, plus skis and ski poles.

Image 2 is NIA, the trail runner - close-cropped hair, nose stud, very dark skin; cobalt-and-navy HIGZ windbreaker, navy beanie with the ice-blue flash, cobalt waist bag with the lime flash across her chest, navy trousers with the light-blue "HIGZ" wordmark down the leg, cobalt running shoes with yellow outlines. Exactly as shown.

Image 3 is KARIM, the climber - short buzz-cut hair, thick short black beard, forearm tattoos, taped fingers; black tee with the chrome "HIGZ" graphic, camo beanie, olive waist bag with the tan flash, olive trousers with the tan "HIGZ" wordmark down the leg, navy-and-yellow shoes. Exactly as shown.

Image 4 is JUN, the skateboarder - choppy bleached blond mullet, thin mustache, eyebrow ring, clean skin; open multicolour checkerboard patchwork HIGZ puffer, oxblood long-sleeve with the chrome "HIGZ" graphic, black-washed baggy jeans, brown-and-orange HIGZ trucker cap, navy-and-orange sneakers, plus a plain black skateboard. Exactly as shown.

These photos give identity and outfit only; their grey wall never appears.

Image 5 the alpine powder couloir, Erik's place. Image 6 the sunny Dolomites ridge trail above the clouds, Nia's place. Image 7 the orange desert sandstone overhang, Karim's place. Image 8 the bright concrete plaza with the stair set, Jun's place. Each place kept exactly as photographed, otherwise empty.

CAMERA: FPV drone, long-lens tracking and low handheld, always moving; every athlete stays large in frame so the cloth and every HIGZ mark read clearly. Real-time action except the shots marked SLOW MOTION. Hard cuts only.

FIRST FRAME: Image 5, extreme close-up on Erik at the top of the couloir: the navy trapper hat, his frosted red beard and his breath steaming in the bright daylight.

ACTION

0.0-1.25 s: Erik snaps the ear flaps of the trapper hat down, eyes on the drop.

1.25-2.5 s: HARD CUT to Image 6: low close on Nia's cobalt running shoes digging into the dirt at the start of the ridge.

2.5-3.75 s: HARD CUT to Image 7: Karim claps chalk off his hands, a white cloud in the sun, camo beanie low.

3.75-5.0 s: HARD CUT to Image 8: Jun drops his board on the concrete, the tail snaps up into his hand.

5.0-14.0 s SKI: HARD CUT. Erik drops into the couloir: the FPV drone chases him from behind and low as he slashes huge turns, powder exploding over his ice-blue puffer; at 9.0 s the drone swings to his side; 10.5-12.5 s SLOW MOTION: he launches off a wind lip, powder hanging in the air like smoke, the ice-blue flash on his backpack facing the lens; 12.5-14.0 s he lands in an explosion of snow and keeps going.

14.0-22.0 s RUN: HARD CUT. Nia sprints along the knife-edge ridge above the sea of clouds; a long lens tracks her from the side, the pale peaks behind; at 16.5 s low close on her legs and the light-blue HIGZ letters striding past; 18.5-20.0 s SLOW MOTION: she leaps a gap between two rocks, arms wide, windbreaker snapping; 20.0-22.0 s she lands and runs on down toward the lens, breathing steadily.

22.0-30.0 s SKATE: HARD CUT. In Image 8, Jun pushes hard across the bright plaza; the camera rolls beside him at board height; 25.0-27.5 s SLOW MOTION: he kickflips down the whole stair set, the open patchwork puffer flaring like wings, the board spinning under him; 27.5-30.0 s he lands, the wheels crack on the concrete, he rolls away and glances back at the lens with a calm half smile.

30.0-38.0 s CLIMB: HARD CUT. Karim hangs in the splitter crack under the orange overhang, deep shadow above, blazing rock beside; the camera orbits him; 32.5-34.5 s SLOW MOTION: he dynos, lets go with both hands and flies to the lip, chalk bursting from his fingers; 34.5-38.0 s he catches it with one hand, swings once over the drop, and pulls himself up with a slow, controlled breath.

38.0-42.0 s FINISH: four hard cuts on the beat, one second each, each athlete in their own place:

38.0 s, Image 5: Erik skids to a stop in a wall of spray, lets out one slow breath and gives a small, satisfied smile.

39.0 s, Image 6: Nia stands on the summit of the ridge, hands on her hips, catching her breath, a quiet, content smile, eyes on the sea of clouds.

40.0 s, Image 8, at the foot of the stair set: Jun flips his board up into his hand and gives one calm, satisfied nod.

41.0 s, Image 7: Karim stands on top of the orange cliff against the deep blue sky, chalky hands loose at his sides, looking out over the desert with a calm, content look.

42.0-45.0 s FINAL: HARD CUT back to Image 5 at the foot of the couloir: Erik stands with his back to the lens, skis on his shoulder, the snow settling around him; the camera pushes straight in until the large ice-blue HIGZ flash on his teal backpack fills the frame, and holds for the last second.

PERFORMANCE: real effort in the action - sweat, breath, frost, chalk, strain; living eyes and natural blinking. Every finish is quiet: calm, satisfied and content, steady breathing, relaxed shoulders, small closed-mouth smiles.

POSITIVE LOCKS

Four athletes only, each always in their own place and their own complete outfit, the same faces in every shot: Erik only in the couloir, Nia only on the ridge, Karim only on the sandstone cliff, Jun only in the concrete plaza. Jun's face stays clean. The cloth moves like real cloth in wind, snow and speed. Every logo in the film is HIGZ, sharp and correctly spelled; nothing else carries a brand, a letter or a number. No captions, no on-screen text, no watermark.

Audio: the driving sports anthem plus the sound effects above. No dialogue, no vocals, no shouting, no narration. No subtitles.
~~~

<https://claude.ai/new?q=Sound%3A%20one%20driving%20cinematic%20sports%20anthem%20at%20140%20BPM%20from%20the%20first%20frame%20to%20the%20last%20-%20heavy%20taiko%20drums%2C%20distorted%20sub%20bass%2C%20a%20rising%20synth-brass%20hook%20-%20hitting%20hard%20on%20every%20scene%20change%2C%20plus%20sound%20effects%20on%20their%20frames%3A%20wind%20and%20snow%20roar%2C%20skis%20carving%2C%20trail%20footsteps%20and%20steady%20breathing%2C%20skateboard%20wheels%20on%20concrete%20and%20the%20pop%20of%20the%20tail%2C%20chalk%20slaps%20on%20rock%3B%20free%20of%20voices.%0A%0ASCENE%20CONTEXT%0A%0AVertical%209%3A16%20spec%20commercial%20for%20the%20streetwear%20brand%20HIGZ%2C%2045%20seconds%3A%20four%20athletes%20in%20four%20extreme%20places%2C%20all%20wearing%20HIGZ.%20Epic%2C%20fast%2C%20physical%2C%20cut%20hard%20on%20the%20beat.%0A%0AReference%20media%3A%20eight%20images%3B%20zero%20video%20and%20zero%20audio%20references.%0A%0AImage%201%20is%20ERIK%2C%20the%20freeride%20skier%20-%20copper-red%20beard%2C%20wind-burned%20face%3B%20ice-blue%20hooded%20HIGZ%20puffer%2C%20navy%20trapper%20hat%20with%20the%20ice-blue%20flash%2C%20navy%20technical%20trousers%2C%20teal%20backpack%20with%20the%20ice-blue%20flash.%20Exactly%20as%20shown%2C%20plus%20skis%20and%20ski%20poles.%0A%0AImage%202%20is%20NIA%2C%20the%20trail%20runner%20-%20close-cropped%20hair%2C%20nose%20stud%2C%20very%20dark%20skin%3B%20cobalt-and-navy%20HIGZ%20windbreaker%2C%20navy%20beanie%20with%20the%20ice-blue%20flash%2C%20cobalt%20waist%20bag%20with%20the%20lime%20flash%20across%20her%20chest%2C%20navy%20trousers%20with%20the%20light-blue%20%22HIGZ%22%20wordmark%20down%20the%20leg%2C%20cobalt%20running%20shoes%20with%20yellow%20outlines.%20Exactly%20as%20shown.%0A%0AImage%203%20is%20KARIM%2C%20the%20climber%20-%20short%20buzz-cut%20hair%2C%20thick%20short%20black%20beard%2C%20forearm%20tattoos%2C%20taped%20fingers%3B%20black%20tee%20with%20the%20chrome%20%22HIGZ%22%20graphic%2C%20camo%20beanie%2C%20olive%20waist%20bag%20with%20the%20tan%20flash%2C%20olive%20trousers%20with%20the%20tan%20%22HIGZ%22%20wordmark%20down%20the%20leg%2C%20navy-and-yellow%20shoes.%20Exactly%20as%20shown.%0A%0AImage%204%20is%20JUN%2C%20the%20skateboarder%20-%20choppy%20bleached%20blond%20mullet%2C%20thin%20mustache%2C%20eyebrow%20ring%2C%20clean%20skin%3B%20open%20multicolour%20checkerboard%20patchwork%20HIGZ%20puffer%2C%20oxblood%20long-sleeve%20with%20the%20chrome%20%22HIGZ%22%20graphic%2C%20black-washed%20baggy%20jeans%2C%20brown-and-orange%20HIGZ%20trucker%20cap%2C%20navy-and-orange%20sneakers%2C%20plus%20a%20plain%20black%20skateboard.%20Exactly%20as%20shown.%0A%0AThese%20photos%20give%20identity%20and%20outfit%20only%3B%20their%20grey%20wall%20never%20appears.%0A%0AImage%205%20the%20alpine%20powder%20couloir%2C%20Erik%27s%20place.%20Image%206%20the%20sunny%20Dolomites%20ridge%20trail%20above%20the%20clouds%2C%20Nia%27s%20place.%20Image%207%20the%20orange%20desert%20sandstone%20overhang%2C%20Karim%27s%20place.%20Image%208%20the%20bright%20concrete%20plaza%20with%20the%20stair%20set%2C%20Jun%27s%20place.%20Each%20place%20kept%20exactly%20as%20photographed%2C%20otherwise%20empty.%0A%0ACAMERA%3A%20FPV%20drone%2C%20long-lens%20tracking%20and%20low%20handheld%2C%20always%20moving%3B%20every%20athlete%20stays%20large%20in%20frame%20so%20the%20cloth%20and%20every%20HIGZ%20mark%20read%20clearly.%20Real-time%20action%20except%20the%20shots%20marked%20SLOW%20MOTION.%20Hard%20cuts%20only.%0A%0AFIRST%20FRAME%3A%20Image%205%2C%20extreme%20close-up%20on%20Erik%20at%20the%20top%20of%20the%20couloir%3A%20the%20navy%20trapper%20hat%2C%20his%20frosted%20red%20beard%20and%20his%20breath%20steaming%20in%20the%20bright%20daylight.%0A%0AACTION%0A%0A0.0-1.25%20s%3A%20Erik%20snaps%20the%20ear%20flaps%20of%20the%20trapper%20hat%20down%2C%20eyes%20on%20the%20drop.%0A%0A1.25-2.5%20s%3A%20HARD%20CUT%20to%20Image%206%3A%20low%20close%20on%20Nia%27s%20cobalt%20running%20shoes%20digging%20into%20the%20dirt%20at%20the%20start%20of%20the%20ridge.%0A%0A2.5-3.75%20s%3A%20HARD%20CUT%20to%20Image%207%3A%20Karim%20claps%20chalk%20off%20his%20hands%2C%20a%20white%20cloud%20in%20the%20sun%2C%20camo%20beanie%20low.%0A%0A3.75-5.0%20s%3A%20HARD%20CUT%20to%20Image%208%3A%20Jun%20drops%20his%20board%20on%20the%20concrete%2C%20the%20tail%20snaps%20up%20into%20his%20hand.%0A%0A5.0-14.0%20s%20SKI%3A%20HARD%20CUT.%20Erik%20drops%20into%20the%20couloir%3A%20the%20FPV%20drone%20chases%20him%20from%20behind%20and%20low%20as%20he%20slashes%20huge%20turns%2C%20powder%20exploding%20over%20his%20ice-blue%20puffer%3B%20at%209.0%20s%20the%20drone%20swings%20to%20his%20side%3B%2010.5-12.5%20s%20SLOW%20MOTION%3A%20he%20launches%20off%20a%20wind%20lip%2C%20powder%20hanging%20in%20the%20air%20like%20smoke%2C%20the%20ice-blue%20flash%20on%20his%20backpack%20facing%20the%20lens%3B%2012.5-14.0%20s%20he%20lands%20in%20an%20explosion%20of%20snow%20and%20keeps%20going.%0A%0A14.0-22.0%20s%20RUN%3A%20HARD%20CUT.%20Nia%20sprints%20along%20the%20knife-edge%20ridge%20above%20the%20sea%20of%20clouds%3B%20a%20long%20lens%20tracks%20her%20from%20the%20side%2C%20the%20pale%20peaks%20behind%3B%20at%2016.5%20s%20low%20close%20on%20her%20legs%20and%20the%20light-blue%20HIGZ%20letters%20striding%20past%3B%2018.5-20.0%20s%20SLOW%20MOTION%3A%20she%20leaps%20a%20gap%20between%20two%20rocks%2C%20arms%20wide%2C%20windbreaker%20snapping%3B%2020.0-22.0%20s%20she%20lands%20and%20runs%20on%20down%20toward%20the%20lens%2C%20breathing%20steadily.%0A%0A22.0-30.0%20s%20SKATE%3A%20HARD%20CUT.%20In%20Image%208%2C%20Jun%20pushes%20hard%20across%20the%20bright%20plaza%3B%20the%20camera%20rolls%20beside%20him%20at%20board%20height%3B%2025.0-27.5%20s%20SLOW%20MOTION%3A%20he%20kickflips%20down%20the%20whole%20stair%20set%2C%20the%20open%20patchwork%20puffer%20flaring%20like%20wings%2C%20the%20board%20spinning%20under%20him%3B%2027.5-30.0%20s%20he%20lands%2C%20the%20wheels%20crack%20on%20the%20concrete%2C%20he%20rolls%20away%20and%20glances%20back%20at%20the%20lens%20with%20a%20calm%20half%20smile.%0A%0A30.0-38.0%20s%20CLIMB%3A%20HARD%20CUT.%20Karim%20hangs%20in%20the%20splitter%20crack%20under%20the%20orange%20overhang%2C%20deep%20shadow%20above%2C%20blazing%20rock%20beside%3B%20the%20camera%20orbits%20him%3B%2032.5-34.5%20s%20SLOW%20MOTION%3A%20he%20dynos%2C%20lets%20go%20with%20both%20hands%20and%20flies%20to%20the%20lip%2C%20chalk%20bursting%20from%20his%20fingers%3B%2034.5-38.0%20s%20he%20catches%20it%20with%20one%20hand%2C%20swings%20once%20over%20the%20drop%2C%20and%20pulls%20himself%20up%20with%20a%20slow%2C%20controlled%20breath.%0A%0A38.0-42.0%20s%20FINISH%3A%20four%20hard%20cuts%20on%20the%20beat%2C%20one%20second%20each%2C%20each%20athlete%20in%20their%20own%20place%3A%0A%0A38.0%20s%2C%20Image%205%3A%20Erik%20skids%20to%20a%20stop%20in%20a%20wall%20of%20spray%2C%20lets%20out%20one%20slow%20breath%20and%20gives%20a%20small%2C%20satisfied%20smile.%0A%0A39.0%20s%2C%20Image%206%3A%20Nia%20stands%20on%20the%20summit%20of%20the%20ridge%2C%20hands%20on%20her%20hips%2C%20catching%20her%20breath%2C%20a%20quiet%2C%20content%20smile%2C%20eyes%20on%20the%20sea%20of%20clouds.%0A%0A40.0%20s%2C%20Image%208%2C%20at%20the%20foot%20of%20the%20stair%20set%3A%20Jun%20flips%20his%20board%20up%20into%20his%20hand%20and%20gives%20one%20calm%2C%20satisfied%20nod.%0A%0A41.0%20s%2C%20Image%207%3A%20Karim%20stands%20on%20top%20of%20the%20orange%20cliff%20against%20the%20deep%20blue%20sky%2C%20chalky%20hands%20loose%20at%20his%20sides%2C%20looking%20out%20over%20the%20desert%20with%20a%20calm%2C%20content%20look.%0A%0A42.0-45.0%20s%20FINAL%3A%20HARD%20CUT%20back%20to%20Image%205%20at%20the%20foot%20of%20the%20couloir%3A%20Erik%20stands%20with%20his%20back%20to%20the%20lens%2C%20skis%20on%20his%20shoulder%2C%20the%20snow%20settling%20around%20him%3B%20the%20camera%20pushes%20straight%20in%20until%20the%20large%20ice-blue%20HIGZ%20flash%20on%20his%20teal%20backpack%20fills%20the%20frame%2C%20and%20holds%20for%20the%20last%20second.%0A%0APERFORMANCE%3A%20real%20effort%20in%20the%20action%20-%20sweat%2C%20breath%2C%20frost%2C%20chalk%2C%20strain%3B%20living%20eyes%20and%20natural%20blinking.%20Every%20finish%20is%20quiet%3A%20calm%2C%20satisfied%20and%20content%2C%20steady%20breathing%2C%20relaxed%20shoulders%2C%20small%20closed-mouth%20smiles.%0A%0APOSITIVE%20LOCKS%0A%0AFour%20athletes%20only%2C%20each%20always%20in%20their%20own%20place%20and%20their%20own%20complete%20outfit%2C%20the%20same%20faces%20in%20every%20shot%3A%20Erik%20only%20in%20the%20couloir%2C%20Nia%20only%20on%20the%20ridge%2C%20Karim%20only%20on%20the%20sandstone%20cliff%2C%20Jun%20only%20in%20the%20concrete%20plaza.%20Jun%27s%20face%20stays%20clean.%20The%20cloth%20moves%20like%20real%20cloth%20in%20wind%2C%20snow%20and%20speed.%20Every%20logo%20in%20the%20film%20is%20HIGZ%2C%20sharp%20and%20correctly%20spelled%3B%20nothing%20else%20carries%20a%20brand%2C%20a%20letter%20or%20a%20number.%20No%20captions%2C%20no%20on-screen%20text%2C%20no%20watermark.%0A%0AAudio%3A%20the%20driving%20sports%20anthem%20plus%20the%20sound%20effects%20above.%20No%20dialogue%2C%20no%20vocals%2C%20no%20shouting%2C%20no%20narration.%20No%20subtitles.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F68e55094-5624-4587-869e-5935e94827b0.png%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F70bc3671-f886-4d50-a734-1152075280ce.png%0A-%20Image%203%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F5684a158-f676-4ae6-896c-c5c88cad671f.png%0A-%20Image%204%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F4daec6d5-8ccc-4f46-9784-7713aaf8f6f4.png%0A-%20Image%205%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F1c161cf0-d87b-45f5-86fb-076add9bd4de.png%0A-%20Image%206%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fd016ba5a-b900-4dad-9a09-c25c5af0e125.png%0A-%20Image%207%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F9a5c1171-eb8a-44b7-abb7-9c55ea4fa7db.png%0A-%20Image%208%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Ffbcaa95b-0286-419f-af38-d34a821ec507.png&model=claude-fable-5-2>

For this video banner, the camera follows her uphill while each gust of snow hides an outfit change. To make it loop, I ask HappyWan to start and end with snow covering the lens.

### Looping video banner



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/8469588c-0bcf-4cee-a02f-7de6877f92eb.mp4>)




~~~text
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
Error while loadingthe media...
REFERENCES. Image 1 is the location: a long, steep snow-covered mountain slope rising diagonally from the lower left to the upper right, dark rocks and cloud-wrapped granite faces above. Image 2 is the woman's character sheet (front, back and a close-up of her face): keep her exact face, olive skin with natural texture and pores, dark brown eyes, strong dark brows, long softly wavy dark brown hair and tall slim build; her grey base outfit from image 2 never appears. Images 3 to 14 are product photos of real garments (each shows front, back and a close-up); reproduce every garment exactly - colours, quilting, patchwork, hood, chest patch, lightning-bolt logo and HIGZ print placement - and add no other logos or text. LOOK A = image 3 bright pink hooded puffer jacket, image 4 pink and lilac plaid beanie with a black cuff, image 5 bright blue trousers with the vertical white HIGZ print, image 6 magenta and teal trail shoes. LOOK B = image 7 multicoloured checkerboard patchwork puffer jacket, image 8 orange and navy plaid trapper hat with ear flaps, image 9 sage-green trousers with the vertical orange HIGZ print, image 10 mustard-yellow and navy trail shoes. LOOK C = image 11 cobalt blue hooded puffer with navy shoulders, image 12 teal beanie with the lime cuff, image 13 washed black trousers with the vertical lime HIGZ print, image 14 lime and black trail shoes. Every puffer is zipped all the way up to her chin, so only the puffer shows on her torso.

SHOT. One continuous take for all 15 seconds, no cuts. She climbs the slope alone, walking steadily uphill from the lower left toward the upper right, leaning slightly into the slope, each step sinking into the deep snow and leaving footprints behind her. The camera travels slowly up the slope alongside her at her exact pace on a smooth track, in a three-quarter side view, so she stays full length head to toe, large in the frame, at the same size and in the same place, about 80 percent of the frame height. 50mm lens at hip height, natural moderate depth of field: she is the sharpest thing in frame and the rock faces are softened by the snow. She is a real woman physically inside the scene, not composited: natural, imperfect skin with a cold flush on her cheeks and nose, lit only by the same soft, shadowless overcast sky light as the snow around her; her steps kick up loose powder. A light snowfall drifts down the whole time, soft flakes falling at every depth, near the lens and far away, and a gentle wind carries them sideways, lifts strands of her long dark hair and presses the puffer fabric on her windward side; her breath shows as faint vapour. No sun anywhere in frame, no sunlight, no lens flare. The world is graded in a refined, expensive deep blue - blue-white snow, steel-blue and slate shadows, a cool cyan tint in the highlights - while every garment keeps its true, vivid colour and pops brightly against it.

GAZE. From the start until the third look she never looks at the camera: her eyes stay on the slope ahead and up toward the summit, focused on the climb.

0 to 1 s: the video opens on the lens completely covered by a thick layer of packed snow, the whole frame solid soft textured white. A gust of wind blows the snow off the glass from left to right, the white clumps sliding and scattering away to reveal the scene.

1 to 5 s: LOOK A. She climbs steadily in profile and three-quarter, eyes on the slope ahead, the whole pink puffer, plaid beanie, blue HIGZ trousers and shoes clearly visible as she walks.

5 to 6 s: a violent gust hurls a dense wall of snow straight onto the lens; the entire frame turns solid white, a complete white-out in which she and the landscape disappear.

6 to 10 s: the white-out blows away and she is climbing in exactly the same place and size, now fully dressed in LOOK B, still looking ahead up the slope; she pulls the trapper hat down over her ears with one hand as she walks.

10 to 11 s: a second violent gust hurls the same dense wall of snow onto the lens; the entire frame turns solid white, a complete white-out.

11 to 14 s: the white-out clears on LOOK C, same place and size. She takes two last steps, stops and stands still on the slope, turns her body to the camera, full length, and for the first time looks straight into the lens with a calm, confident gaze, hair lifting in the wind, holding the pose.

14 to 15 s: one last gust throws a thick clump of snow straight onto the lens; it spreads across the glass and covers the entire frame, ending on solid soft textured white, exactly like the opening frame, so the end flows straight back into the start as a seamless loop.

Each look is complete and fully assembled, garments never mix between looks, and the outfit changes only during the full white-outs. Photoreal luxury outerwear campaign, true-to-life skin, fine film grain.

SOUND: mountain wind, soft hiss of falling and blowing snow, crunch of each step in deep snow, nylon puffer rustling, a deep heavy whoosh on each white-out and a soft muffled thud as snow hits the lens at the end; no music, no dialogue.
~~~

<https://claude.ai/new?q=REFERENCES.%20Image%201%20is%20the%20location%3A%20a%20long%2C%20steep%20snow-covered%20mountain%20slope%20rising%20diagonally%20from%20the%20lower%20left%20to%20the%20upper%20right%2C%20dark%20rocks%20and%20cloud-wrapped%20granite%20faces%20above.%20Image%202%20is%20the%20woman%27s%20character%20sheet%20(front%2C%20back%20and%20a%20close-up%20of%20her%20face)%3A%20keep%20her%20exact%20face%2C%20olive%20skin%20with%20natural%20texture%20and%20pores%2C%20dark%20brown%20eyes%2C%20strong%20dark%20brows%2C%20long%20softly%20wavy%20dark%20brown%20hair%20and%20tall%20slim%20build%3B%20her%20grey%20base%20outfit%20from%20image%202%20never%20appears.%20Images%203%20to%2014%20are%20product%20photos%20of%20real%20garments%20(each%20shows%20front%2C%20back%20and%20a%20close-up)%3B%20reproduce%20every%20garment%20exactly%20-%20colours%2C%20quilting%2C%20patchwork%2C%20hood%2C%20chest%20patch%2C%20lightning-bolt%20logo%20and%20HIGZ%20print%20placement%20-%20and%20add%20no%20other%20logos%20or%20text.%20LOOK%20A%20%3D%20image%203%20bright%20pink%20hooded%20puffer%20jacket%2C%20image%204%20pink%20and%20lilac%20plaid%20beanie%20with%20a%20black%20cuff%2C%20image%205%20bright%20blue%20trousers%20with%20the%20vertical%20white%20HIGZ%20print%2C%20image%206%20magenta%20and%20teal%20trail%20shoes.%20LOOK%20B%20%3D%20image%207%20multicoloured%20checkerboard%20patchwork%20puffer%20jacket%2C%20image%208%20orange%20and%20navy%20plaid%20trapper%20hat%20with%20ear%20flaps%2C%20image%209%20sage-green%20trousers%20with%20the%20vertical%20orange%20HIGZ%20print%2C%20image%2010%20mustard-yellow%20and%20navy%20trail%20shoes.%20LOOK%20C%20%3D%20image%2011%20cobalt%20blue%20hooded%20puffer%20with%20navy%20shoulders%2C%20image%2012%20teal%20beanie%20with%20the%20lime%20cuff%2C%20image%2013%20washed%20black%20trousers%20with%20the%20vertical%20lime%20HIGZ%20print%2C%20image%2014%20lime%20and%20black%20trail%20shoes.%20Every%20puffer%20is%20zipped%20all%20the%20way%20up%20to%20her%20chin%2C%20so%20only%20the%20puffer%20shows%20on%20her%20torso.%0A%0ASHOT.%20One%20continuous%20take%20for%20all%2015%20seconds%2C%20no%20cuts.%20She%20climbs%20the%20slope%20alone%2C%20walking%20steadily%20uphill%20from%20the%20lower%20left%20toward%20the%20upper%20right%2C%20leaning%20slightly%20into%20the%20slope%2C%20each%20step%20sinking%20into%20the%20deep%20snow%20and%20leaving%20footprints%20behind%20her.%20The%20camera%20travels%20slowly%20up%20the%20slope%20alongside%20her%20at%20her%20exact%20pace%20on%20a%20smooth%20track%2C%20in%20a%20three-quarter%20side%20view%2C%20so%20she%20stays%20full%20length%20head%20to%20toe%2C%20large%20in%20the%20frame%2C%20at%20the%20same%20size%20and%20in%20the%20same%20place%2C%20about%2080%20percent%20of%20the%20frame%20height.%2050mm%20lens%20at%20hip%20height%2C%20natural%20moderate%20depth%20of%20field%3A%20she%20is%20the%20sharpest%20thing%20in%20frame%20and%20the%20rock%20faces%20are%20softened%20by%20the%20snow.%20She%20is%20a%20real%20woman%20physically%20inside%20the%20scene%2C%20not%20composited%3A%20natural%2C%20imperfect%20skin%20with%20a%20cold%20flush%20on%20her%20cheeks%20and%20nose%2C%20lit%20only%20by%20the%20same%20soft%2C%20shadowless%20overcast%20sky%20light%20as%20the%20snow%20around%20her%3B%20her%20steps%20kick%20up%20loose%20powder.%20A%20light%20snowfall%20drifts%20down%20the%20whole%20time%2C%20soft%20flakes%20falling%20at%20every%20depth%2C%20near%20the%20lens%20and%20far%20away%2C%20and%20a%20gentle%20wind%20carries%20them%20sideways%2C%20lifts%20strands%20of%20her%20long%20dark%20hair%20and%20presses%20the%20puffer%20fabric%20on%20her%20windward%20side%3B%20her%20breath%20shows%20as%20faint%20vapour.%20No%20sun%20anywhere%20in%20frame%2C%20no%20sunlight%2C%20no%20lens%20flare.%20The%20world%20is%20graded%20in%20a%20refined%2C%20expensive%20deep%20blue%20-%20blue-white%20snow%2C%20steel-blue%20and%20slate%20shadows%2C%20a%20cool%20cyan%20tint%20in%20the%20highlights%20-%20while%20every%20garment%20keeps%20its%20true%2C%20vivid%20colour%20and%20pops%20brightly%20against%20it.%0A%0AGAZE.%20From%20the%20start%20until%20the%20third%20look%20she%20never%20looks%20at%20the%20camera%3A%20her%20eyes%20stay%20on%20the%20slope%20ahead%20and%20up%20toward%20the%20summit%2C%20focused%20on%20the%20climb.%0A%0A0%20to%201%20s%3A%20the%20video%20opens%20on%20the%20lens%20completely%20covered%20by%20a%20thick%20layer%20of%20packed%20snow%2C%20the%20whole%20frame%20solid%20soft%20textured%20white.%20A%20gust%20of%20wind%20blows%20the%20snow%20off%20the%20glass%20from%20left%20to%20right%2C%20the%20white%20clumps%20sliding%20and%20scattering%20away%20to%20reveal%20the%20scene.%0A%0A1%20to%205%20s%3A%20LOOK%20A.%20She%20climbs%20steadily%20in%20profile%20and%20three-quarter%2C%20eyes%20on%20the%20slope%20ahead%2C%20the%20whole%20pink%20puffer%2C%20plaid%20beanie%2C%20blue%20HIGZ%20trousers%20and%20shoes%20clearly%20visible%20as%20she%20walks.%0A%0A5%20to%206%20s%3A%20a%20violent%20gust%20hurls%20a%20dense%20wall%20of%20snow%20straight%20onto%20the%20lens%3B%20the%20entire%20frame%20turns%20solid%20white%2C%20a%20complete%20white-out%20in%20which%20she%20and%20the%20landscape%20disappear.%0A%0A6%20to%2010%20s%3A%20the%20white-out%20blows%20away%20and%20she%20is%20climbing%20in%20exactly%20the%20same%20place%20and%20size%2C%20now%20fully%20dressed%20in%20LOOK%20B%2C%20still%20looking%20ahead%20up%20the%20slope%3B%20she%20pulls%20the%20trapper%20hat%20down%20over%20her%20ears%20with%20one%20hand%20as%20she%20walks.%0A%0A10%20to%2011%20s%3A%20a%20second%20violent%20gust%20hurls%20the%20same%20dense%20wall%20of%20snow%20onto%20the%20lens%3B%20the%20entire%20frame%20turns%20solid%20white%2C%20a%20complete%20white-out.%0A%0A11%20to%2014%20s%3A%20the%20white-out%20clears%20on%20LOOK%20C%2C%20same%20place%20and%20size.%20She%20takes%20two%20last%20steps%2C%20stops%20and%20stands%20still%20on%20the%20slope%2C%20turns%20her%20body%20to%20the%20camera%2C%20full%20length%2C%20and%20for%20the%20first%20time%20looks%20straight%20into%20the%20lens%20with%20a%20calm%2C%20confident%20gaze%2C%20hair%20lifting%20in%20the%20wind%2C%20holding%20the%20pose.%0A%0A14%20to%2015%20s%3A%20one%20last%20gust%20throws%20a%20thick%20clump%20of%20snow%20straight%20onto%20the%20lens%3B%20it%20spreads%20across%20the%20glass%20and%20covers%20the%20entire%20frame%2C%20ending%20on%20solid%20soft%20textured%20white%2C%20exactly%20like%20the%20opening%20frame%2C%20so%20the%20end%20flows%20straight%20back%20into%20the%20start%20as%20a%20seamless%20loop.%0A%0AEach%20look%20is%20complete%20and%20fully%20assembled%2C%20garments%20never%20mix%20between%20looks%2C%20and%20the%20outfit%20changes%20only%20during%20the%20full%20white-outs.%20Photoreal%20luxury%20outerwear%20campaign%2C%20true-to-life%20skin%2C%20fine%20film%20grain.%0A%0ASOUND%3A%20mountain%20wind%2C%20soft%20hiss%20of%20falling%20and%20blowing%20snow%2C%20crunch%20of%20each%20step%20in%20deep%20snow%2C%20nylon%20puffer%20rustling%2C%20a%20deep%20heavy%20whoosh%20on%20each%20white-out%20and%20a%20soft%20muffled%20thud%20as%20snow%20hits%20the%20lens%20at%20the%20end%3B%20no%20music%2C%20no%20dialogue.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fafb7f611-67cc-44a4-876c-54a89cfee805.png%0A-%20Image%202%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F933ba9f8-5e0d-47b2-9aab-4a942c46d416.png%0A-%20Image%203%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F6287069c-9e41-4713-8f7f-ed4a6e6f77b3.webp%0A-%20Image%204%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F655e2e38-e463-4b15-950d-c3f543664c5a.webp%0A-%20Image%205%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F46e047da-5e7f-41fd-937c-094014ededee.webp%0A-%20Image%206%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F813eb096-bc3a-417b-a6d7-a50edb4da1da.webp%0A-%20Image%207%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F6e8ff567-7538-4128-9588-a89b2ac0e9cd.webp%0A-%20Image%208%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F9a041565-86b9-4b14-87e3-d540c5f5844b.webp%0A-%20Image%209%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F67905ba3-e54b-4cad-b1a4-06dbf3b9059f.webp%0A-%20Image%2010%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F8f0f2abb-cd6a-4491-8a1a-b248ea5ea0c5.webp%0A-%20Image%2011%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F1bcc25c8-51a6-41ca-bf49-da2d492cbfa8.webp%0A-%20Image%2012%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Ff370d627-5d9c-4662-a266-07d9da126ab0.webp%0A-%20Image%2013%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F4798a832-a7ca-4b68-b467-664fcb4cca82.webp%0A-%20Image%2014%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F13cf9b79-6249-4d0e-b18f-efd18c4f3141.webp&model=claude-fable-5-2>

## Bonus - CGI ads

We can also use the product photos for CGI ads. Use the HF Garment Sheets Skill to prepare a clear product reference with the correct front and back. Here’s a 15-second video of our T-shirt flying between skyscrapers, carried by a helicopter.

hf-garment-sheets-skill.skill
SKIL




I give HappyWan the T-shirt photo and describe its size, location and movement. The handheld phone camera makes it feel like someone spotted it on the street.

### A giant T-shirt between skyscrapers



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/0a3e449a-b751-4b76-bb7b-f2f64e36f6ad.mp4>)

~~~text
Error while loadingthe media...
Sound: action sounds and natural ambience only; no dialogue, no music of any kind.

The reference image shows THE TEE: a washed black short-sleeve t-shirt with a large silver chrome jagged emblem and the white word HIGZ across the chest on a white studio backdrop. It gives only the product's look; the backdrop is not part of the film, and the place comes from this text.

CAMERA: one continuous take with no cut, filmed by a passer-by on an iPhone held upright, with natural hand sway and small bumps for the whole take. The phone keeps one fixed wide lens from the first frame to the last, with no zoom; the picture changes only because the person filming walks or turns the phone. Natural phone colour, bright midday sun, a clear deep-blue sky with no clouds.

PLACE: a modern downtown avenue between tall glass towers.

FIRST FRAME: vertical shot from the sidewalk, the phone tilted up between two glass towers. A black helicopter is small in the upper right of the sky, flying toward us along the avenue. Under it, on four long cables and a steel hanger bar, hangs THE TEE, enormous, three times as wide as the helicopter is long, its chest print toward us. The glass facade of the nearer tower fills the left third; the blue sky fills the rest. At the bottom edge a man is seen from behind, the nape of his neck toward the camera, lifting his phone to the sky.

ACTION:
Stage 1, 0-5 s. The helicopter comes nearer along the avenue. The tee swings a little under it and ripples in the wash of the rotor.
Stage 2, 5-10 s. It passes low overhead: the phone tilts up and turns to follow it, the tee fills most of the picture, and its reflection slides across the glass facade.
Stage 3, 10-15 s. The helicopter flies on away from us down the avenue; now the plain black back of the tee is toward us, and it grows small between the towers. The man lowers his phone and looks after it.

LIFE: Everyone in this take breathes and blinks at a natural, uneven rate, and each person has one thing to do. All eyes stay inside the scene. One light, steady wind moves loose cloth and hair, all the same way.

Lock: there is one helicopter and one tee, and the tee's colour, emblem and lettering stay as in the reference image. The sky stays clear and blue to the last frame.

Audio: no dialogue. Only the helicopter's rotor passing overhead, cloth snapping in the rotor wash, wind and far city traffic, at a low, constant level. No music, background music, BGM, score, soundtrack, instrumental, melody, synth, ambient pad, drone or swelling tone. No narration. No subtitles.
~~~

<https://claude.ai/new?q=Sound%3A%20action%20sounds%20and%20natural%20ambience%20only%3B%20no%20dialogue%2C%20no%20music%20of%20any%20kind.%0A%0AThe%20reference%20image%20shows%20THE%20TEE%3A%20a%20washed%20black%20short-sleeve%20t-shirt%20with%20a%20large%20silver%20chrome%20jagged%20emblem%20and%20the%20white%20word%20HIGZ%20across%20the%20chest%20on%20a%20white%20studio%20backdrop.%20It%20gives%20only%20the%20product%27s%20look%3B%20the%20backdrop%20is%20not%20part%20of%20the%20film%2C%20and%20the%20place%20comes%20from%20this%20text.%0A%0ACAMERA%3A%20one%20continuous%20take%20with%20no%20cut%2C%20filmed%20by%20a%20passer-by%20on%20an%20iPhone%20held%20upright%2C%20with%20natural%20hand%20sway%20and%20small%20bumps%20for%20the%20whole%20take.%20The%20phone%20keeps%20one%20fixed%20wide%20lens%20from%20the%20first%20frame%20to%20the%20last%2C%20with%20no%20zoom%3B%20the%20picture%20changes%20only%20because%20the%20person%20filming%20walks%20or%20turns%20the%20phone.%20Natural%20phone%20colour%2C%20bright%20midday%20sun%2C%20a%20clear%20deep-blue%20sky%20with%20no%20clouds.%0A%0APLACE%3A%20a%20modern%20downtown%20avenue%20between%20tall%20glass%20towers.%0A%0AFIRST%20FRAME%3A%20vertical%20shot%20from%20the%20sidewalk%2C%20the%20phone%20tilted%20up%20between%20two%20glass%20towers.%20A%20black%20helicopter%20is%20small%20in%20the%20upper%20right%20of%20the%20sky%2C%20flying%20toward%20us%20along%20the%20avenue.%20Under%20it%2C%20on%20four%20long%20cables%20and%20a%20steel%20hanger%20bar%2C%20hangs%20THE%20TEE%2C%20enormous%2C%20three%20times%20as%20wide%20as%20the%20helicopter%20is%20long%2C%20its%20chest%20print%20toward%20us.%20The%20glass%20facade%20of%20the%20nearer%20tower%20fills%20the%20left%20third%3B%20the%20blue%20sky%20fills%20the%20rest.%20At%20the%20bottom%20edge%20a%20man%20is%20seen%20from%20behind%2C%20the%20nape%20of%20his%20neck%20toward%20the%20camera%2C%20lifting%20his%20phone%20to%20the%20sky.%0A%0AACTION%3A%0AStage%201%2C%200-5%20s.%20The%20helicopter%20comes%20nearer%20along%20the%20avenue.%20The%20tee%20swings%20a%20little%20under%20it%20and%20ripples%20in%20the%20wash%20of%20the%20rotor.%0AStage%202%2C%205-10%20s.%20It%20passes%20low%20overhead%3A%20the%20phone%20tilts%20up%20and%20turns%20to%20follow%20it%2C%20the%20tee%20fills%20most%20of%20the%20picture%2C%20and%20its%20reflection%20slides%20across%20the%20glass%20facade.%0AStage%203%2C%2010-15%20s.%20The%20helicopter%20flies%20on%20away%20from%20us%20down%20the%20avenue%3B%20now%20the%20plain%20black%20back%20of%20the%20tee%20is%20toward%20us%2C%20and%20it%20grows%20small%20between%20the%20towers.%20The%20man%20lowers%20his%20phone%20and%20looks%20after%20it.%0A%0ALIFE%3A%20Everyone%20in%20this%20take%20breathes%20and%20blinks%20at%20a%20natural%2C%20uneven%20rate%2C%20and%20each%20person%20has%20one%20thing%20to%20do.%20All%20eyes%20stay%20inside%20the%20scene.%20One%20light%2C%20steady%20wind%20moves%20loose%20cloth%20and%20hair%2C%20all%20the%20same%20way.%0A%0ALock%3A%20there%20is%20one%20helicopter%20and%20one%20tee%2C%20and%20the%20tee%27s%20colour%2C%20emblem%20and%20lettering%20stay%20as%20in%20the%20reference%20image.%20The%20sky%20stays%20clear%20and%20blue%20to%20the%20last%20frame.%0A%0AAudio%3A%20no%20dialogue.%20Only%20the%20helicopter%27s%20rotor%20passing%20overhead%2C%20cloth%20snapping%20in%20the%20rotor%20wash%2C%20wind%20and%20far%20city%20traffic%2C%20at%20a%20low%2C%20constant%20level.%20No%20music%2C%20background%20music%2C%20BGM%2C%20score%2C%20soundtrack%2C%20instrumental%2C%20melody%2C%20synth%2C%20ambient%20pad%2C%20drone%20or%20swelling%20tone.%20No%20narration.%20No%20subtitles.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fbcc5667b-5d10-4c36-9924-728daa16e306.jpg&model=claude-fable-5-2>

The same workflow gives us three more ideas: tote bags on a viaduct, bags above a harbour and a hoodie hanging from the Eiffel Tower.

### Tote bags crossing a viaduct



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/41539e8c-091a-475e-920d-7d5de697bcb0.mp4>)

~~~text
Error while loadingthe media...
Sound: action sounds and natural ambience only; no dialogue, no music of any kind.

The reference image shows THE TOTE BAG, seen from the front and from the back: a charcoal canvas tote bag with dark handles, a neon-lime jagged emblem on the front and the neon-lime word HIGZ on the back, on a white studio backdrop; it gives only the product's look, and the place comes from this text.

CAMERA: one continuous take with no cut, handheld phone footage shot upright with natural hand sway; one fixed wide lens, no zoom; the camera and the hands holding it are never in the frame. Bright midday sun, a clear deep-blue sky with no clouds.

FIRST FRAME: vertical shot from a meadow at the bottom of a green valley, tilted up at a tall stone railway viaduct that crosses the frame from the upper left to the right. On the viaduct, where a train would be, a line of GIANT TOTE BAGS rolls in from the left: each bag is as big as a railway carriage, sits upright on a low steel wheel frame and is coupled to the next, handles up, the neon-lime emblem on each bag toward us. A stream and two grazing cows are in the meadow at the bottom, and the blue sky fills the top.

ACTION:
Stage 1, 0-5 s. The line of bags rolls out onto the viaduct, one arch after another.
Stage 2, 5-10 s. It crosses high above us; the handles sway and the canvas ripples in the wind of its own speed; the cows lift their heads.
Stage 3, 10-15 s. The last bag passes; the line runs off the viaduct to the right, and the cows go back to grazing.

All people stay at ground level, each busy with one thing, and all eyes stay inside the scene. All the bags are the same charcoal tote, and their colours and emblem stay as in the reference image. The sky stays clear and blue to the last frame.

Audio: no dialogue. Only steel wheels on the rails of the viaduct, canvas flapping, the stream, cowbells and wind, at a low, constant level. No music, background music, score, soundtrack, melody, synth, ambient pad or drone. No narration. No subtitles.
~~~

<https://claude.ai/new?q=Sound%3A%20action%20sounds%20and%20natural%20ambience%20only%3B%20no%20dialogue%2C%20no%20music%20of%20any%20kind.%0A%0AThe%20reference%20image%20shows%20THE%20TOTE%20BAG%2C%20seen%20from%20the%20front%20and%20from%20the%20back%3A%20a%20charcoal%20canvas%20tote%20bag%20with%20dark%20handles%2C%20a%20neon-lime%20jagged%20emblem%20on%20the%20front%20and%20the%20neon-lime%20word%20HIGZ%20on%20the%20back%2C%20on%20a%20white%20studio%20backdrop%3B%20it%20gives%20only%20the%20product%27s%20look%2C%20and%20the%20place%20comes%20from%20this%20text.%0A%0ACAMERA%3A%20one%20continuous%20take%20with%20no%20cut%2C%20handheld%20phone%20footage%20shot%20upright%20with%20natural%20hand%20sway%3B%20one%20fixed%20wide%20lens%2C%20no%20zoom%3B%20the%20camera%20and%20the%20hands%20holding%20it%20are%20never%20in%20the%20frame.%20Bright%20midday%20sun%2C%20a%20clear%20deep-blue%20sky%20with%20no%20clouds.%0A%0AFIRST%20FRAME%3A%20vertical%20shot%20from%20a%20meadow%20at%20the%20bottom%20of%20a%20green%20valley%2C%20tilted%20up%20at%20a%20tall%20stone%20railway%20viaduct%20that%20crosses%20the%20frame%20from%20the%20upper%20left%20to%20the%20right.%20On%20the%20viaduct%2C%20where%20a%20train%20would%20be%2C%20a%20line%20of%20GIANT%20TOTE%20BAGS%20rolls%20in%20from%20the%20left%3A%20each%20bag%20is%20as%20big%20as%20a%20railway%20carriage%2C%20sits%20upright%20on%20a%20low%20steel%20wheel%20frame%20and%20is%20coupled%20to%20the%20next%2C%20handles%20up%2C%20the%20neon-lime%20emblem%20on%20each%20bag%20toward%20us.%20A%20stream%20and%20two%20grazing%20cows%20are%20in%20the%20meadow%20at%20the%20bottom%2C%20and%20the%20blue%20sky%20fills%20the%20top.%0A%0AACTION%3A%0AStage%201%2C%200-5%20s.%20The%20line%20of%20bags%20rolls%20out%20onto%20the%20viaduct%2C%20one%20arch%20after%20another.%0AStage%202%2C%205-10%20s.%20It%20crosses%20high%20above%20us%3B%20the%20handles%20sway%20and%20the%20canvas%20ripples%20in%20the%20wind%20of%20its%20own%20speed%3B%20the%20cows%20lift%20their%20heads.%0AStage%203%2C%2010-15%20s.%20The%20last%20bag%20passes%3B%20the%20line%20runs%20off%20the%20viaduct%20to%20the%20right%2C%20and%20the%20cows%20go%20back%20to%20grazing.%0A%0AAll%20people%20stay%20at%20ground%20level%2C%20each%20busy%20with%20one%20thing%2C%20and%20all%20eyes%20stay%20inside%20the%20scene.%20All%20the%20bags%20are%20the%20same%20charcoal%20tote%2C%20and%20their%20colours%20and%20emblem%20stay%20as%20in%20the%20reference%20image.%20The%20sky%20stays%20clear%20and%20blue%20to%20the%20last%20frame.%0A%0AAudio%3A%20no%20dialogue.%20Only%20steel%20wheels%20on%20the%20rails%20of%20the%20viaduct%2C%20canvas%20flapping%2C%20the%20stream%2C%20cowbells%20and%20wind%2C%20at%20a%20low%2C%20constant%20level.%20No%20music%2C%20background%20music%2C%20score%2C%20soundtrack%2C%20melody%2C%20synth%2C%20ambient%20pad%20or%20drone.%20No%20narration.%20No%20subtitles.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fd1606cbf-0ed2-4b1d-bdab-ff9a8ffc8ae3.jpg&model=claude-fable-5-2>

### Tote bags above a harbour



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/0c48c858-f0db-4632-8678-935ee137ed44.mp4>)

~~~text
Error while loadingthe media...
Sound: action sounds and natural ambience only; no dialogue, no music of any kind.

The reference image shows THE TOTE BAG, seen from the front and from the back: a cream canvas tote bag with two cream handles and the royal-blue word HIGZ on its front, on a white studio backdrop; it gives only the product's look, and the place comes from this text.

CAMERA: one continuous take with no cut, handheld phone footage shot upright with natural hand sway; one fixed wide lens, no zoom; the camera and the hands holding it are never in the frame. Bright midday sun, a clear deep-blue sky with no clouds.

FIRST FRAME: vertical shot from a harbour quay, tilted up. A cable-car line crosses the harbour from a hill on the left to a tower on the right. On the cable, where the cabins would be, hang four GIANT TOTE BAGS spaced far apart, each as big as a cable-car cabin, held by its two handles from a steel grip on the cable, the blue word HIGZ toward us. Fishing boats and their masts fill the bottom of the frame, and the blue sky fills the rest.

ACTION:
Stage 1, 0-5 s. The bags glide slowly along the cable from left to right, swaying a little.
Stage 2, 5-10 s. The nearest bag passes above the masts; its canvas sides breathe in and out in the wind. A fisherman on a boat deck, his hand on a rope, tips his head back to it.
Stage 3, 10-15 s. The bags move on toward the tower, and the next one comes into the frame from the left at the same slow speed.

All people stay at ground level, each busy with one thing, and all eyes stay inside the scene. All the bags are the same cream tote, hanging only from the cable, and their colour and the word HIGZ stay as in the reference image. The sky stays clear and blue to the last frame.

Audio: no dialogue. Only the cable running over its wheels, rigging tapping on the masts, water against the quay and gulls far away, at a low, constant level. No music, background music, score, soundtrack, melody, synth, ambient pad or drone. No narration. No subtitles.
~~~

<https://claude.ai/new?q=Sound%3A%20action%20sounds%20and%20natural%20ambience%20only%3B%20no%20dialogue%2C%20no%20music%20of%20any%20kind.%0A%0AThe%20reference%20image%20shows%20THE%20TOTE%20BAG%2C%20seen%20from%20the%20front%20and%20from%20the%20back%3A%20a%20cream%20canvas%20tote%20bag%20with%20two%20cream%20handles%20and%20the%20royal-blue%20word%20HIGZ%20on%20its%20front%2C%20on%20a%20white%20studio%20backdrop%3B%20it%20gives%20only%20the%20product%27s%20look%2C%20and%20the%20place%20comes%20from%20this%20text.%0A%0ACAMERA%3A%20one%20continuous%20take%20with%20no%20cut%2C%20handheld%20phone%20footage%20shot%20upright%20with%20natural%20hand%20sway%3B%20one%20fixed%20wide%20lens%2C%20no%20zoom%3B%20the%20camera%20and%20the%20hands%20holding%20it%20are%20never%20in%20the%20frame.%20Bright%20midday%20sun%2C%20a%20clear%20deep-blue%20sky%20with%20no%20clouds.%0A%0AFIRST%20FRAME%3A%20vertical%20shot%20from%20a%20harbour%20quay%2C%20tilted%20up.%20A%20cable-car%20line%20crosses%20the%20harbour%20from%20a%20hill%20on%20the%20left%20to%20a%20tower%20on%20the%20right.%20On%20the%20cable%2C%20where%20the%20cabins%20would%20be%2C%20hang%20four%20GIANT%20TOTE%20BAGS%20spaced%20far%20apart%2C%20each%20as%20big%20as%20a%20cable-car%20cabin%2C%20held%20by%20its%20two%20handles%20from%20a%20steel%20grip%20on%20the%20cable%2C%20the%20blue%20word%20HIGZ%20toward%20us.%20Fishing%20boats%20and%20their%20masts%20fill%20the%20bottom%20of%20the%20frame%2C%20and%20the%20blue%20sky%20fills%20the%20rest.%0A%0AACTION%3A%0AStage%201%2C%200-5%20s.%20The%20bags%20glide%20slowly%20along%20the%20cable%20from%20left%20to%20right%2C%20swaying%20a%20little.%0AStage%202%2C%205-10%20s.%20The%20nearest%20bag%20passes%20above%20the%20masts%3B%20its%20canvas%20sides%20breathe%20in%20and%20out%20in%20the%20wind.%20A%20fisherman%20on%20a%20boat%20deck%2C%20his%20hand%20on%20a%20rope%2C%20tips%20his%20head%20back%20to%20it.%0AStage%203%2C%2010-15%20s.%20The%20bags%20move%20on%20toward%20the%20tower%2C%20and%20the%20next%20one%20comes%20into%20the%20frame%20from%20the%20left%20at%20the%20same%20slow%20speed.%0A%0AAll%20people%20stay%20at%20ground%20level%2C%20each%20busy%20with%20one%20thing%2C%20and%20all%20eyes%20stay%20inside%20the%20scene.%20All%20the%20bags%20are%20the%20same%20cream%20tote%2C%20hanging%20only%20from%20the%20cable%2C%20and%20their%20colour%20and%20the%20word%20HIGZ%20stay%20as%20in%20the%20reference%20image.%20The%20sky%20stays%20clear%20and%20blue%20to%20the%20last%20frame.%0A%0AAudio%3A%20no%20dialogue.%20Only%20the%20cable%20running%20over%20its%20wheels%2C%20rigging%20tapping%20on%20the%20masts%2C%20water%20against%20the%20quay%20and%20gulls%20far%20away%2C%20at%20a%20low%2C%20constant%20level.%20No%20music%2C%20background%20music%2C%20score%2C%20soundtrack%2C%20melody%2C%20synth%2C%20ambient%20pad%20or%20drone.%20No%20narration.%20No%20subtitles.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F3ede5ae2-ced6-4238-aa25-bd9ca2b8dc88.jpg&model=claude-fable-5-2>

### A hoodie on the Eiffel Tower



[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3DiY2MbHSIvzM3FG2DOgC6Cf2MM/15c83539-0108-4d98-88ab-51f43b4d8a9f.mp4>)

~~~text
Error while loadingthe media...
Sound: action sounds and natural ambience only; no dialogue, no music of any kind.

The reference image shows THE HOODIE, seen from the front and from the back: a washed pale-blue hooded sweatshirt with the navy word HIGZ across the chest, a kangaroo pocket and a plain back on a white studio backdrop. It gives only the product's look; the backdrop is not part of the film, and the place comes from this text.

CAMERA: one continuous take with no cut, filmed by a passer-by on an iPhone held upright, with natural hand sway and small bumps for the whole take. The phone keeps one fixed wide lens from the first frame to the last, with no zoom; the picture changes only because the person filming walks or turns the phone. Natural phone colour, bright midday sun, a clear deep-blue sky with no clouds.

PLACE: Paris, the Seine and the Eiffel Tower.

FIRST FRAME: vertical shot from the stone quay across the river, at a three-quarter angle to the tower, so that two of its sides show. The Eiffel Tower rises on the right third. A giant wooden clothes hanger with a steel hook is hooked over the edge of the tower's second platform, and on it hangs THE HOODIE, enormous, its shoulders as wide as the tower at that level and its hem reaching down to the first platform, the chest word toward us. The river, a row of green trees and the blue sky fill the left two thirds.

ACTION:
Stage 1, 0-5 s. The person filming walks a few steps along the quay. The hoodie sways slowly on the hanger; its sleeves, hood and drawstrings move in the wind.
Stage 2, 5-10 s. A white river boat passes from left to right. In the lower left corner two tourists, seen from behind, stop on the quay; one lifts a phone to the tower and the other shades her eyes with her hand.
Stage 3, 10-15 s. A gust lifts the hem and one sleeve of the hoodie, and the cloth settles again. A small helicopter crosses the sky far behind the tower. The phone tilts up a little to keep the hanger's hook in the picture.

LIFE: Everyone in this take breathes and blinks at a natural, uneven rate, and each person has one thing to do. All eyes stay inside the scene. One light, steady wind moves loose cloth and hair, all the same way.

Lock: there is one hoodie on one hanger, and its colour and lettering stay as in the reference image. The sky stays clear and blue to the last frame.

Audio: no dialogue. Only wind, heavy cloth moving, water against the quay, the boat's engine, a far helicopter and quiet voices without words, at a low, constant level. No music, background music, BGM, score, soundtrack, instrumental, melody, synth, ambient pad, drone or swelling tone. No narration. No subtitles.
~~~

<https://claude.ai/new?q=Sound%3A%20action%20sounds%20and%20natural%20ambience%20only%3B%20no%20dialogue%2C%20no%20music%20of%20any%20kind.%0A%0AThe%20reference%20image%20shows%20THE%20HOODIE%2C%20seen%20from%20the%20front%20and%20from%20the%20back%3A%20a%20washed%20pale-blue%20hooded%20sweatshirt%20with%20the%20navy%20word%20HIGZ%20across%20the%20chest%2C%20a%20kangaroo%20pocket%20and%20a%20plain%20back%20on%20a%20white%20studio%20backdrop.%20It%20gives%20only%20the%20product%27s%20look%3B%20the%20backdrop%20is%20not%20part%20of%20the%20film%2C%20and%20the%20place%20comes%20from%20this%20text.%0A%0ACAMERA%3A%20one%20continuous%20take%20with%20no%20cut%2C%20filmed%20by%20a%20passer-by%20on%20an%20iPhone%20held%20upright%2C%20with%20natural%20hand%20sway%20and%20small%20bumps%20for%20the%20whole%20take.%20The%20phone%20keeps%20one%20fixed%20wide%20lens%20from%20the%20first%20frame%20to%20the%20last%2C%20with%20no%20zoom%3B%20the%20picture%20changes%20only%20because%20the%20person%20filming%20walks%20or%20turns%20the%20phone.%20Natural%20phone%20colour%2C%20bright%20midday%20sun%2C%20a%20clear%20deep-blue%20sky%20with%20no%20clouds.%0A%0APLACE%3A%20Paris%2C%20the%20Seine%20and%20the%20Eiffel%20Tower.%0A%0AFIRST%20FRAME%3A%20vertical%20shot%20from%20the%20stone%20quay%20across%20the%20river%2C%20at%20a%20three-quarter%20angle%20to%20the%20tower%2C%20so%20that%20two%20of%20its%20sides%20show.%20The%20Eiffel%20Tower%20rises%20on%20the%20right%20third.%20A%20giant%20wooden%20clothes%20hanger%20with%20a%20steel%20hook%20is%20hooked%20over%20the%20edge%20of%20the%20tower%27s%20second%20platform%2C%20and%20on%20it%20hangs%20THE%20HOODIE%2C%20enormous%2C%20its%20shoulders%20as%20wide%20as%20the%20tower%20at%20that%20level%20and%20its%20hem%20reaching%20down%20to%20the%20first%20platform%2C%20the%20chest%20word%20toward%20us.%20The%20river%2C%20a%20row%20of%20green%20trees%20and%20the%20blue%20sky%20fill%20the%20left%20two%20thirds.%0A%0AACTION%3A%0AStage%201%2C%200-5%20s.%20The%20person%20filming%20walks%20a%20few%20steps%20along%20the%20quay.%20The%20hoodie%20sways%20slowly%20on%20the%20hanger%3B%20its%20sleeves%2C%20hood%20and%20drawstrings%20move%20in%20the%20wind.%0AStage%202%2C%205-10%20s.%20A%20white%20river%20boat%20passes%20from%20left%20to%20right.%20In%20the%20lower%20left%20corner%20two%20tourists%2C%20seen%20from%20behind%2C%20stop%20on%20the%20quay%3B%20one%20lifts%20a%20phone%20to%20the%20tower%20and%20the%20other%20shades%20her%20eyes%20with%20her%20hand.%0AStage%203%2C%2010-15%20s.%20A%20gust%20lifts%20the%20hem%20and%20one%20sleeve%20of%20the%20hoodie%2C%20and%20the%20cloth%20settles%20again.%20A%20small%20helicopter%20crosses%20the%20sky%20far%20behind%20the%20tower.%20The%20phone%20tilts%20up%20a%20little%20to%20keep%20the%20hanger%27s%20hook%20in%20the%20picture.%0A%0ALIFE%3A%20Everyone%20in%20this%20take%20breathes%20and%20blinks%20at%20a%20natural%2C%20uneven%20rate%2C%20and%20each%20person%20has%20one%20thing%20to%20do.%20All%20eyes%20stay%20inside%20the%20scene.%20One%20light%2C%20steady%20wind%20moves%20loose%20cloth%20and%20hair%2C%20all%20the%20same%20way.%0A%0ALock%3A%20there%20is%20one%20hoodie%20on%20one%20hanger%2C%20and%20its%20colour%20and%20lettering%20stay%20as%20in%20the%20reference%20image.%20The%20sky%20stays%20clear%20and%20blue%20to%20the%20last%20frame.%0A%0AAudio%3A%20no%20dialogue.%20Only%20wind%2C%20heavy%20cloth%20moving%2C%20water%20against%20the%20quay%2C%20the%20boat%27s%20engine%2C%20a%20far%20helicopter%20and%20quiet%20voices%20without%20words%2C%20at%20a%20low%2C%20constant%20level.%20No%20music%2C%20background%20music%2C%20BGM%2C%20score%2C%20soundtrack%2C%20instrumental%2C%20melody%2C%20synth%2C%20ambient%20pad%2C%20drone%20or%20swelling%20tone.%20No%20narration.%20No%20subtitles.%0A%0AReference%20media%3A%0A-%20Image%201%3A%20https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2Fe47a6cad-a0dc-4130-b901-823dd239160f.jpg&model=claude-fable-5-2>

## Step 7: Website

Now we have the products and the content. Let’s put them on a website. Attach the HF Website Skill, brandbook and product images, then ask Claude to build the store.

hf-website-skill.skill
SKIL

Here is my first request:

~~~text
Build an online store for HIGZ. It’s our first drop. Use the brand book and the product photos we already made in this chat. Make the catalogue yourself: a name, type, colour, price and sizes for every piece.

The main thing I want is that people can spin the clothes in 360, for real. So pick seven pieces, make a turning video of each one in Higgsfield with Happywan, and cut it into frames, so the piece turns when I drag it.

I don’t want a static page with pictures. I want a first screen with one spinning piece, a wall of all the items, a catalogue with filters and search, a page for every product, and a bag with a checkout. It’s a demo store, so nothing is charged and nothing ships, and say that on the site.

Make it optimised for phones as well.
~~~

<https://claude.ai/new?q=Build%20an%20online%20store%20for%20HIGZ.%20It%E2%80%99s%20our%20first%20drop.%20Use%20the%20brand%20book%20and%20the%20product%20photos%20we%20already%20made%20in%20this%20chat.%20Make%20the%20catalogue%20yourself%3A%20a%20name%2C%20type%2C%20colour%2C%20price%20and%20sizes%20for%20every%20piece.%0A%0AThe%20main%20thing%20I%20want%20is%20that%20people%20can%20spin%20the%20clothes%20in%20360%2C%20for%20real.%20So%20pick%20seven%20pieces%2C%20make%20a%20turning%20video%20of%20each%20one%20in%20Higgsfield%20with%20Happywan%2C%20and%20cut%20it%20into%20frames%2C%20so%20the%20piece%20turns%20when%20I%20drag%20it.%0A%0AI%20don%E2%80%99t%20want%20a%20static%20page%20with%20pictures.%20I%20want%20a%20first%20screen%20with%20one%20spinning%20piece%2C%20a%20wall%20of%20all%20the%20items%2C%20a%20catalogue%20with%20filters%20and%20search%2C%20a%20page%20for%20every%20product%2C%20and%20a%20bag%20with%20a%20checkout.%20It%E2%80%99s%20a%20demo%20store%2C%20so%20nothing%20is%20charged%20and%20nothing%20ships%2C%20and%20say%20that%20on%20the%20site.%0A%0AMake%20it%20optimised%20for%20phones%20as%20well.&model=claude-fable-5-2>




For the 360° view, a video of the product turning becomes a sequence of frames. The visitor drags through them to see it from different angles.

The first version works, but it has no people in it and it only exists as a file on my laptop. So I send a second request:

~~~text
I want people on the first screen. Grab 4 people in our clothes from the previous steps or create new ones. Stand them in a row and make each one turn all the way around when I move the mouse over them. You can use Happywan for this too. Next to the person I pick, list what they’re wearing with prices, and add a "wear this fit" button.

Then add a wardrobe with five shelves: head, top, bottom, feet and bags. I click a piece and it goes into my outfit, and the total changes as I swap pieces.

Move the 360 product view lower on the page.

At the very bottom, put a jacket with a zipper that opens as I scroll, with the footer inside.

Add a welcome popup: leave your email, get ten percent off. Make the checkout a popup too.

And host the website using Higgsfield. Still a demo, so no payments.
~~~

<https://claude.ai/new?q=I%20want%20people%20on%20the%20first%20screen.%20Grab%204%20people%20in%20our%20clothes%20from%20the%20previous%20steps%20or%20create%20new%20ones.%20Stand%20them%20in%20a%20row%20and%20make%20each%20one%20turn%20all%20the%20way%20around%20when%20I%20move%20the%20mouse%20over%20them.%20You%20can%20use%20Happywan%20for%20this%20too.%20Next%20to%20the%20person%20I%20pick%2C%20list%20what%20they%E2%80%99re%20wearing%20with%20prices%2C%20and%20add%20a%20%22wear%20this%20fit%22%20button.%0A%0AThen%20add%20a%20wardrobe%20with%20five%20shelves%3A%20head%2C%20top%2C%20bottom%2C%20feet%20and%20bags.%20I%20click%20a%20piece%20and%20it%20goes%20into%20my%20outfit%2C%20and%20the%20total%20changes%20as%20I%20swap%20pieces.%0A%0AMove%20the%20360%20product%20view%20lower%20on%20the%20page.%0A%0AAt%20the%20very%20bottom%2C%20put%20a%20jacket%20with%20a%20zipper%20that%20opens%20as%20I%20scroll%2C%20with%20the%20footer%20inside.%0A%0AAdd%20a%20welcome%20popup%3A%20leave%20your%20email%2C%20get%20ten%20percent%20off.%20Make%20the%20checkout%20a%20popup%20too.%0A%0AAnd%20host%20the%20website%20using%20Higgsfield.%20Still%20a%20demo%2C%20so%20no%20payments.&model=claude-fable-5-2>

The finished store brings everything together: people wearing the collection, an outfit builder and a jacket that unzips on scroll.






[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3DiY2MbHSIvzM3FG2DOgC6Cf2MM%2F3b5baf4e-961b-4334-86a1-e369c11c196e.jpg&w=1280&q=85>)




Explore the HIGZ demo store

<https://higz.store/>

Try the site on your phone too. This is a demo store: no payment is taken and nothing ships.

## Try it with your brand

You can use the whole workflow for your brand or offer part of it to a client: product images, a try-on video or a launch ad. Start with the content they need and agree on the files and revisions before making it.

READY TO CREATE YOUR NEXT CAMPAIGN?
Start creating

<https://higgsfield.ai/mcp>
# SUDO aus Cyberlane – vom Entwurf zum Rig

https://higgsfield.ai/@themorpheus/blogs/sudo-aus-cyberlane-vom-entwurf-zum-rig

Seht ihr den Ladekreis an SUDOs Schwanz? Damit haut euch die Helpdesk-Admin in meinem 3D-MOBA Cyberlane im Nahkampf eine rein. Ich geh hier einmal mit euch durch, wie aus dem ersten Entwurf das fertige Rig geworden ist – bis zu dem Punkt, an dem ich genau nachmesse, in welchem Bild der Schlag eigentlich trifft.

## Erstmal der Look

Aus der Spielkamera von oben erkennt man SUDO direkt an den Ohren auf dem Headset und dem Bogen vom Schwanz. Dafür hab ich GPT Image eine Stilreferenz mit harten Schatten und kräftigen Konturen mitgegeben. Die Grundfarben sind Anthrazit, Weiß und Apricot, und Magenta leuchtet nur an den Ohren und am Schwanz.

SUDOs Charakterblatt: von vorn, von hinten, von oben und als Porträt

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IOwLNBSSQskJrLLHxuZP4JI0cZ%2Fff21f57b-e846-4962-a085-aefb637404f1.png&w=1280&q=85>)

### Aus dem Stil-Prompt

flat colour fills, hard-edged two-tone shadows, one small crisp highlight shape, clean confident ink contours with a thicker outer silhouette line.

## Sieben Vorlagen für ein 3D-Modell

Für das 3D-Modell hab ich mir mit GPT Image sieben Einzelansichten generieren lassen und jede einzeln über Higgsfield an Meshy 7 Ultra geschickt. Merkt euch mal das kurze Stück unten in der Mitte.

Die sieben Bildvorlagen: Körper, Kopf mit Haaren, Headset, Ausweise, Tablet, Schwanzstück und Spitze

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IOwLNBSSQskJrLLHxuZP4JI0cZ%2F6d3e477e-03bd-4894-b5fd-6884bc5b176f.jpg&w=1280&q=85>)

Guckt mal, was ich ganz ans Ende vom Prompt geschrieben hab. „No tip, no spinner, no cable.“ Den Ladekreis brauch ich ja genau einmal. Sonst hab ich nachher an jedem Stück so ein Ding.

Für die Screenshots hab ich mir die Schritte in Codex noch mal an den Originaldateien angeschaut. Meine Python-Skripte sprechen Higgsfield über MCP an. Für die beiden Bilder vom Schwanz hab ich GPT Image 2.5 jeweils dasselbe Bild von SUDO mitgegeben. Beim ersten wollte ich einfach vier gerade Glieder von der Seite.

So hab ich mir in Codex den Prompt für das kurze Stück aus dem Projektprotokoll geholt.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IOwLNBSSQskJrLLHxuZP4JI0cZ%2F9d240e6c-89da-404f-ab8d-f0b084e7afb4.png&w=1280&q=85>)

Hier habt ihr ihn zum Kopieren. Wenn ihr das mit eurer eigenen Figur ausprobieren wollt, nehmt einfach ein Bild von ihr als Referenz.

Product model sheet for 3D reconstruction of one single object, one view, flat even studio lighting, no cast shadow, no glow, no bloom, plain pure white background, the whole object inside the frame with a margin, clean anime cel style with crisp line work matching the reference illustration. A short straight section of the cybernetic cat tail from the reference: a slender rigid cylinder lying horizontally, seen exactly from the side, made of four cylindrical segments of equal length and equal diameter in the order glossy white, glossy black, glossy white, glossy black; between neighbouring segments a thin recessed joint ring in magenta; each segment has slightly rounded bevelled ends. Both ends of the section are cut flat. No tip, no spinner, no cable.

Und jetzt darf der Ladekreis mit aufs Bild. Für die Spitze hab ich nur den Prompt ausgetauscht.

Product model sheet for 3D reconstruction of one single object, one view, flat even studio lighting, no cast shadow, no glow, no bloom, plain pure white background, the whole object inside the frame with a margin, clean anime cel style with crisp line work matching the reference illustration. The tip emitter of the cybernetic cat tail from the reference, seen in a three-quarter view: a short black cylindrical neck that widens into a round flower-like disc of exactly eight separate rounded petal segments arranged like a loading spinner around a dark round centre lens; the petals are white with magenta edges.

Das Bild mit den vier Gliedern kam mit transparentem Hintergrund zurück. Für Meshy hab ich da Weiß druntergelegt. Daher das „_white“ im Dateinamen. Mit „submit“ schick ich jedes Bild einzeln los. Wenn Meshy fertig ist, hol ich mir mit „fetch“ die beiden 3D-Modelle als GLB-Dateien ab.

Oben die Aufrufe meiner Projektskripte mit gekürzten Pfaden. $VORLAGEN ist der Ordner mit den PNGs. Unten seht ihr, aus welchem Bild welche GLB geworden ist.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IOwLNBSSQskJrLLHxuZP4JI0cZ%2F0e174ede-6757-4c43-a016-07ccd461d39f.png&w=1280&q=85>)

Die GLBs könnt ihr in Blender über Datei → Importieren → glTF 2.0 reinholen. Ich war bei sieben Teilen zu faul, mich da jedes Mal durchzuklicken. Die Zeile mit bpy.ops.import_scene.gltf macht das für mich.

Oben der Import aus meinem Blender-Skript. Unten hab ich zum Vergleich die fertige sudo.glb noch mal geladen. Da sind schon alle 134 Gelenke drin.

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IOwLNBSSQskJrLLHxuZP4JI0cZ%2F5edb34b5-f6fd-4068-9732-8a94b63a8f56.png&w=1280&q=85>)

In Blender hab ich danach den Kopf vom Körpermodell gegen den extra generierten Kopf mit Haaren getauscht und den Bügel vom Headset an die Frisur angepasst.

Dieselben sieben Bauteile aus dem fertigen 3D-Modell in gleicher Anordnung

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IOwLNBSSQskJrLLHxuZP4JI0cZ%2F473bb6ec-45ee-4975-b4b1-8de2d973bb2e.jpg&w=1280&q=85>)

Und jetzt kommt das kurze 3D-Stück von eben ins Spiel: Ein Blender-Skript schneidet daraus ein weißes und ein schwarzes Segment aus und hängt das Paar 16-mal hintereinander. So krieg ich 32 gleichmäßige Glieder, und die Ladekreis-Spitze kommt am Ende noch extra dran.

## Wie aus der Statue ein Rig wird

Aus dem 3D-Generator fällt erstmal nur eine starre Statue raus. Fürs Spiel hat SUDO deshalb ein Rig mit 134 Gelenken bis in jeden Finger bekommen, plus eigene Ketten für Haare, Ohren, Rock, Schlüsselband und Schwanz. Die rosa Kette hier sind die 16 Schwanzknochen, und jeder davon trägt zwei sichtbare Segmente.

Das Skelett im Modell und freigestellt, mit Ketten für Haare, Ohren, Rock, Schlüsselband und Schwanz

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IOwLNBSSQskJrLLHxuZP4JI0cZ%2Fc0db8ed9-767b-4f33-b085-8dc5602e2db5.jpg&w=1280&q=85>)

Bleibt die Frage: Wie krieg ich es hin, dass beim Biegen außen keine Lücke aufreißt?

Knochen neun im Schwanz und sein Einfluss auf die Punkte im 3D-Netz

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IOwLNBSSQskJrLLHxuZP4JI0cZ%2F491fe0c0-e9e6-49c1-8ff3-0ce1b0fea462.jpg&w=1280&q=85>)

Rechts seht ihr die Gewichtung für Knochen neun (spring_tail_9). In der roten Mitte folgt ihm das Mesh komplett, und an den türkisen Übergängen teilen sich der Knochen und sein Nachbar die Bewegung jeweils zu 50 Prozent. Dadurch bleibt der Schwanz auch in engen Bögen geschlossen.

## In welchem Bild trifft SUDO?

Damit die Animation im Spiel sauber auf den Trefferzeitpunkt passt, muss die Treffermarke im Clip genau sitzen. Weil Zwischenbilder den weitesten Punkt leicht verschieben können, lass ich ein Skript den fertigen Clip attack_melee Bild für Bild durchgehen und die Position vom letzten Gelenk spring_tail_end messen.

Ausholen, weitester Punkt und Treffermarke im Nahkampfclip bei 60 Bildern pro Sekunde

[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3IOwLNBSSQskJrLLHxuZP4JI0cZ%2F6fe0da8b-c2ce-4ed5-944c-ad6e32ba5726.jpg&w=1280&q=85>)

Im fertigen Clip ist die Spitze bei 183,3 ms am weitesten vorn. Die gesetzte Treffermarke liegt bei 200 ms – bei 60 Bildern pro Sekunde also genau ein Bild später.

Den Schlag mit eingeblendetem Rig in Zeitlupe ansehen

[VIDEO](<https://d2ol7oe51mr4n9.cloudfront.net/user_3IOwLNBSSQskJrLLHxuZP4JI0cZ/cabe0ec9-2bae-4d98-8946-2492e851964e.mp4>)

Achtet beim zweiten Stopp mal auf den Ladekreis: Bei der gesetzten Treffermarke nach 200 ms bewegt sich die Spitze schon wieder ein kleines Stück zurück. Das ist tatsächlich Absicht: Im Spiel blendet der Nahkampfclip noch aus der vorherigen Pose ein, wodurch die Schwanzspitze gegenüber dem einzelnen Clip etwas hinterherhängt. Der Vorlauf im Clip gleicht genau diese Verzögerung aus, damit die Spitze nach dem Überblenden zur Treffermarke vorn ist.

## Unterm Strich

Bei SUDO lief das am Ende also in zwei Schritten: Erst hab ich über Higgsfield mit GPT Image das Charakterblatt und die sieben Bildvorlagen generiert und mit Meshy 7 Ultra die einzelnen 3D-Teile daraus gemacht. Danach ging es in Blender und eigenen Skripten weiter – mit dem Zusammenbau, dem Rig aus 134 Gelenken, der Gewichtung und am Ende der Messung bis aufs einzelne Bild. Die Generatoren sparen beim Rohmaterial jede Menge Zeit, und der Rest macht aus der starren Statue dann eben eine Figur fürs Spiel.
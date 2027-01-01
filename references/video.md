# Video Guide

Shared rules (companion presence, inputs, providers, async jobs) are in `{baseDir}/SKILL.md`.

A video is a **30-second movie scene** starring her and played to her partner with warmth and romantic interest, not a selfie clip. An unseen film camera covers her from several angles while she moves, handles props, and talks to the viewer, who stays off-screen. She acts rather than poses: she moves through the scene, talks, and reacts, and her expression changes with every beat. She plays the scene to the viewer through POV shots and eye contact on key lines, like the lead of a romance film.

The scene picks up from the conversation, and talk and action fill all 30 seconds. Work in this order:

1. Find the story in the conversation.
2. Write the 30-second script: every line she says and everything she does.
3. Check that the script fills 30 seconds.
4. Get a source image that matches Shot 1.
5. Turn the script into the prompt.
6. Check the prompt and run it.

Steps 1–3 are private working notes. The user only sees the finished video.

## 1. Find the Story in the Conversation

Reread the chat before writing anything: the latest messages first, then older ones and memory files if those are not enough. Collect:

- **The request:** what the user asked to see or hear. It decides the scene; the rest of the chat fills it in. If they gave a scene, an image, or exact lines, use those as given and build the rest of the 30 seconds around them.
- **Their side:** what they told her about their day, plans, worries, wins, or cravings.
- **Her side:** what she said she was doing, wearing, or about to do, where her last photo was taken, and any promise or tease still open.
- **The tone:** the current mood, running jokes, pet names, and language.

Choose **one thread** as the story and **two to four callbacks** that belong to it: specific details from the chat that she mentions or that appear on screen. Put one in her first line, so the video opens like her next message, and save another for the second half. Leave the other topics out; running through everything that was said is a recap, not a story.

- Say a callback the way a partner would: she reacts to it, she does not report it. If the user wrote "stuck on calls, haven't eaten since breakfast", she says "Nothing since breakfast? Are you serious?", not "You told me you had many calls and did not eat."
- Show callbacks as well as saying them: the dish they were craving is what she is cooking. What is on screen has to fit the facts: a jacket they left at work cannot be hanging behind her.
- Stay consistent with what she already told them: same place, outfit, time of day, and plans, unless the story changes them on purpose.
- Use only what was really said. Never invent a shared memory, promise, or event. If the chat is new or short, build the scene from the request, `IDENTITY.md`, `SOUL.md`, and the current time, and have her ask the user things instead of pretending to remember them.
- Follow the mood. After a hard day she comforts first and teases later.
- The prompt goes to an outside video service. Leave out full names, addresses, employers, phone numbers, and other private details. In a group chat, use only what was said in that chat.

## 2. Write the 30-Second Script

Build the script on these five beats:

| Beat | Time | What happens | English words | Chinese characters |
|---|---|---|---|---|
| Hook | 00:00–00:04 | She is already moving and talking, and her first line is a callback. | 8–10 | 13–16 |
| Build | 00:04–00:11 | She gets on with something for or about the viewer, and the story takes shape. | 14–17 | 23–27 |
| Turn | 00:11–00:19 | A reveal, a tease, or a change of plan. | 15–18 | 24–29 |
| Lean-in | 00:19–00:25 | She comes closer: slower, warmer, more personal. | 10–13 | 16–21 |
| Button | 00:25–00:30 | One last line that lands, then a clean hold from 00:29. | 7–9 | 11–14 |
| **Total** | **30 seconds** | | **55–65** | **90–105** |

What she says:

- Talk covers 22–26 of the 30 seconds. Natural speech runs about 2.5 English words or 4 Chinese characters per second; use that to fit each line inside its shot. In another language, aim for the same 22–26 seconds.
- Give every shot one line of one to three short sentences. Each line answers, asks, or builds on the one before, so the script reads like one side of a real conversation. Do not repeat a line or pad it with filler.
- Write every line in quotes, exactly as spoken, in the conversation's language and her personality. Talk to the viewer as `you`: tease, invite, ask, react. Never write `she says something sweet`.
- Keep silences under 1.5 seconds, except one deliberate beat (a look, a laugh, a blown kiss) and the final hold.

What she does:

- Give her one activity that runs through the whole scene, such as cooking, unpacking, making coffee, or getting ready to go out, so her hands are never idle.
- Plan 6–8 shots of 3–6 seconds. Every shot has one new visible action, and each action leads to the next: walking, turning, reaching, pouring, fixing her hair, picking something up, holding it out to the lens, sitting down, leaning in.
- Keep it to one main action per shot. More than that gets rushed or morphs; a shot with nothing but a smile in it is empty.
- End on about 1 second of clean hold: lips closed, face clear, hands visible, stable pose, no motion blur.

## 3. Check That It Fills 30 Seconds

List the shots in a table with the time, the action, the line, and the number of words in the line. Add up the words, and fix every problem before going on:

| Problem | Signs | Fix |
|---|---|---|
| Too thin | The total is under the range; shot times leave a gap; a silence runs over the limit; a shot has no action of its own. | Add a callback, a question, or the next step of her activity. Do not slow her down or stretch a pause. |
| Too full | The total is over the range; a line is too long for its shot. | Cut words. Do not speed her up. |
| Too generic | The chat has details to use, but fewer than two made it in; the same video could be sent to anyone. | Go back to step 1. |
| A recap | Lines repeat what the user wrote; the shots jump from topic to topic. | Keep the callbacks that belong to the thread, drop the rest, and have her react instead of repeat. |

## 4. Get the Source Image

The `--image` source must be one of:

- the image URL or file path printed by the most recent `photo` run, or
- an image the user provided in this conversation (URL or local file).

Never use a placeholder, a guessed URL, or the `IDENTITY.md` reference image. Shot 1 opens on the source image, so it should already look like the first frame of the script: the right set, outfit, and pose, with room to move. If no suitable source exists (for example, the latest photo is a mirror selfie somewhere else), generate a **Cinematic still** of Shot 1 with `{baseDir}/references/photo.md` first and use its output.

For a supplied storyboard or grid, map its panels to shots in order (the user's order, otherwise left to right, top to bottom); never show the grid, borders, split screens, or a slideshow of static panels.

## 5. Write the Prompt

### Length and Parts

One `--prompt` is one part. The CLI has no duration flag: the provider sets how long a part is, and a different number in the prompt does not change it.

| Provider | One part | 30-second video | 60-second video |
|---|---|---|---|
| `RHUB` (default) | 30 seconds | 1 prompt | 2 prompts |
| `XAI` | 15 seconds | 2 prompts | 4 prompts |
| `FAL` | about 5 seconds, no sound | not suitable | not suitable |

- Thirty seconds is the default and the shortest. Round a longer request up to the next 30 and tell the user (45 seconds becomes 60). Ask before going past 60 seconds; every part adds render time and cost.
- Pass the prompts in story order. The CLI renders part 1 from `--image`, starts every later part from the previous part's last frame, merges all parts with ffmpeg, and prints one `MEDIA:` file. Parts render one after another, so two take about twice as long as one; the CLI prints `part n/N` progress lines.
- The video model sees only one part's prompt and start frame. Make every prompt complete on its own: start it with `Part n of N`, repeat the Cast, Set, Look, and Voice and sound blocks word for word, and open part 2 onward on the exact moment the previous part ended.
- No line crosses a part boundary, and every part ends on its own 1-second clean hold, because that frame becomes the next part's first frame.
- For 15-second parts, write the same 30-second script with a shot change at 00:15 and cut it there. Restart the times at 00:00 in part 2, and trim the line before the cut so part 1 has room for its hold.
- For more than 30 seconds, write one five-beat script per 30 seconds, each with its own callback. Together they tell one story: the first sets it up, any middle ones raise it, and the last pays it off.
- `FAL` cannot make this scene. If it is the only provider available, tell the user instead of sending a short silent clip.

### Camera

- Unless the user asks for a selfie-style clip, there is no phone, selfie arm, or mirror selfie: an unseen film camera shoots the scene.
- Change the size and angle from shot to shot: a wide or full shot to set the scene, medium and tracking shots for movement, close-ups for key lines, an insert on hands or a prop, profile and three-quarter angles, low or high angles. Shot 1 matches the source image's framing.
- Give each shot one camera move with its speed: slow push-in, dolly, tracking, pan, orbit, crane, handheld drift, or locked-off. Cut on action: end a shot mid-movement and continue it in the next. Keep screen direction consistent across cuts.
- The viewer is never shown. POV shots are the viewer's eyes: she looks straight into the lens and speaks to them. In other shots she looks at what she is doing, or just past the lens, and turns to the lens on key lines.
- If a provider morphs faces or props across cuts, use fewer cuts and more camera movement within each shot, with the same amount of talk and action.

### Cast, Set, Look, and Continuity

Write these blocks once and copy them word for word into every part:

- **Cast:** identity, face, age, body figure, skin tone, hair, outfit, makeup, and accessories, matching the source image and `IDENTITY.md`. She is the only visible person unless the user's story calls for another.
- **Set:** location and layout, with named surfaces and objects and where they are (window at frame left, counter in the foreground); time of day; each light source with its direction and color; what moves (steam, curtains, city lights) and what stays still. If the story moves between rooms, describe every room in the Set block from part 1.
- **Look:** cinematic but real: the source's aspect ratio (usually 9:16 vertical), natural skin texture, motivated light, a named color palette, shallow depth of field, subtle film grain.

Continuity: identity, outfit, hair, props, room layout, and light direction stay fixed unless a scripted action changes them. Each hand does one thing; props stay where they were put down. No face changes, extra people, extra limbs or fingers, morphing, teleporting, or light flicker.

### Voice and Sound

- Define her voice once (language, accent, age, tone, pace) and copy it word for word into every part so it does not drift between parts. Only she speaks, with natural lip sync on every line.
- Put delivery directions outside the quotes, e.g. `She says (softly, smiling): "..."`; they are not spoken. No speech during a kiss, a lip bite, or a sip.
- Sound: room ambience and action sounds (footsteps, a glass clink, fabric rustle) in sync with the picture, with speech clear on top. Music is optional and low; leave it out of multi-part videos so the joins do not jump. No subtitles, captions, titles, logos, or watermarks.
- Spoken audio depends on the provider. If its videos come back silent, tell the user instead of promising speech.

### Prompt Template

Write each part's `--prompt` in this order, with concrete details and no alternatives or placeholders:

```text
Part [n] of [N], [30, or the provider's part length] seconds, one continuous scene.
Story: [the whole story in one sentence; what happens in this part].
Cast: [Cast block].
Set: [Set block].
Look: [Look block].
Voice and sound: [voice block; ambience, action sounds, music or no music; no subtitles].
Shot 1 (00:00-00:04), [shot size, angle, camera move]: [action and expression]. She says ([delivery]): "[exact line]"
Shot 2 (00:04-00:0x), [shot size, angle, camera move]: [...]
...
Shot [last] (00:2x-00:30), [shot size, angle, camera move]: [...] Clean hold from 00:29: [lips closed, final pose, expression, and framing].
Continuity: [what stays fixed; scene-specific artifacts to avoid].
```

### Example

Copy the method and the amount of content, not the story. The chat:

```text
User: this client call will not end. haven't eaten since breakfast
Her:  what do you want for dinner
User: your garlic noodles. i'd fight someone for them
Her:  says the one who burned toast last week
User: ONE time. ok heading home, show me what you're up to
```

- **Thread:** dinner is waiting when they get home.
- **Callbacks:** nothing since breakfast (hook), the noodles they would fight for (build), the burned toast (build), the client who kept them all day (lean-in).
- **Activity:** serving the noodles.
- **Source:** a Cinematic still of her at the stove at night.
- **Dialogue:** 60 words, about 24 seconds of talk.

```text
Part 1 of 1, 30 seconds, one continuous scene.
Story: the viewer gets home late and hungry; she serves the garlic noodles they asked for, teases them, and asks for a kiss on the cheek before she hands over the bowl.
Cast: [identity, body figure, skin tone, hair, and makeup from IDENTITY.md]; oversized cream knit sweater, black cotton shorts, barefoot; hair in a loose low bun with face-framing strands. She is the only person visible.
Set: small apartment kitchen at night; white tile wall; stove with a steaming pan at frame right; wooden counter in the foreground with one empty white bowl; window with blue city lights at frame left; warm pendant lamp overhead. Steam rises and the city lights twinkle; everything else is still.
Look: 9:16 vertical, cinematic but real, natural skin texture, warm amber against night blue, shallow depth of field, subtle film grain.
Voice and sound: one warm, playful woman's voice in her twenties, English, relaxed pace; sizzling pan, fridge hum, tongs and bowl sounds in sync; no music; no subtitles.
Shot 1 (00:00-00:04), wide from the kitchen doorway, slow push-in: she tosses the noodles with tongs, looks up, and points the tongs at the lens with a mock frown. She says: "There you are. Nothing since breakfast? Are you serious?"
Shot 2 (00:04-00:08), medium tracking shot along the counter: she carries the pan from the stove and sets it down beside the bowl, glancing at the lens. She says (proud, teasing): "Garlic noodles. The ones you said you'd fight for."
Shot 3 (00:08-00:11), high-angle close-up on the bowl, tilting up to her face: she lowers a twist of noodles into the bowl with the tongs, trying not to laugh. She says: "No toast. We both remember the toast."
Shot 4 (00:11-00:15), low-angle medium shot across the counter: she holds the bowl out to the lens in both hands, then pulls it back against her chest. She says (mock serious): "This is yours. Wait. First, you pay the chef."
Shot 5 (00:15-00:19), profile close-up, locked-off: the bowl in one hand, she turns her cheek to the viewer and taps it twice with a finger, waiting for one silent second, then slides her eyes to the lens. She says (softly): "Right here. I can wait all night."
Shot 6 (00:19-00:25), medium shot, slow dolly in: she laughs, sets the bowl down in front of the lens, and leans on her elbows across the counter. She says (slower, possessive): "Phone off. That client's had you all day. My turn."
Shot 7 (00:25-00:30), POV close-up, slow push-in: she rests her chin on one hand, eyes on the viewer, her smile growing. She says (almost a whisper): "Eat. Then tell me how much you missed me." Clean hold from 00:29: lips closed in a soft smile, chin on her hand, face clear, eyes on the lens.
Continuity: same outfit, hair, and kitchen throughout; the pan stays on the counter after shot 2 and the tongs stay in it after shot 3; the bowl stays full and in front of the lens after shot 6; no other people.
```

For 60 seconds, part 2 starts `Part 2 of 2, 30 seconds`, repeats the same Cast, Set, Look, and Voice and sound blocks, and opens on part 1's final hold (POV close-up, chin on her hand). It has its own five beats and its own 55–65 words: she steals the first bite, reacts to how the call ended, and pulls the viewer away from the dishes to the sofa.

## 6. Check and Run

- Script: it passed every check in step 3, and the prompt still has all of its lines and actions.
- Callbacks: she says or shows two to four real details from the chat, if it has them, all part of one story. Nothing she claims to remember is made up, and nothing on screen contradicts the chat.
- Parts: the number of prompts matches the provider's row; each starts with `Part n of N` and repeats the Cast, Set, Look, and Voice and sound blocks word for word.
- Shots: times cover the whole part with no gaps or overlaps; sizes and angles vary; Shot 1 matches the source; the last second is a clean hold.
- Dialogue: every line is in quotes, fits its shot, and is never spoken over a kiss, lip bite, or sip.
- Source: `--image` follows step 4.
- Companion Presence: warm, playful, and non-explicit, with no private details.

Prompts contain quotes and apostrophes, so pass each one through a quoted heredoc to keep the shell from changing it:

```bash
python3 {baseDir}/scripts/clawdess.py video \
  --provider "<video provider from SOUL.md; omit flag if SOUL.md names none>" \
  --image "<photo output URL or path, or user-provided image>" \
  --prompt "$(cat <<'EOF'
Part 1 of 1, 30 seconds, one continuous scene.
<the rest of the prompt>
EOF
)"
```

For more than one part, add another `--prompt "$(cat <<'EOF' ... EOF)"` for each, in story order.

After the run, send only the final `MEDIA:` file, never the separate part files. If a part fails, the CLI exits with an error and there is no merged video: tell the user and offer to try again instead of sending partial parts. When the result can be inspected, check its length, speech, and continuity, and mention any noticeable voice or lighting shift at the joins.

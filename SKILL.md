---
name: viral-animation-reels
description: Plan, check or research animated short reels (episodes, hooks, series teasers). Tests an episode plan with a Python script and ranks reels by views against followers.
---

# Viral animation reels

Use this when the user wants a hook, an episode plan, a second opinion on a script, or research into which animated reels are outliers. It covers animation only, not filmed people.

The rules come from research done on 23 December 2026: 111 animated reels, 43 of them viewed frame by frame, 25 known from the cover and 43 from numbers only. Sound was not heard. These are patterns that showed up often, not proven causes. Never promise a view count.

## What the strongest reels did

1. **Hook, second 0 to 1.** One huge threat beside one small, gentle figure, readable with the sound off. Other openings that recurred: danger over someone asleep, a calm person facing a violent one, a strange action with no explanation.
2. **Story.** One simple situation with one turn that fits in a sentence, and the turn is often tender. Example: a giant tiger pushes into an old woman's hut because it is scared of thunder (35.3 million views, 33.1K followers).
3. **Character.** One person to feel sorry for within three seconds, with a shape you would know as a shadow. An original hero has no fame to borrow, so show the face and the guilt before the powers.
4. **Style.** Painted, anime and 3D all passed ten million. Pick one clear, hand-made look and keep it.
5. **Length.** 45 seconds was the middle value among the 40 million-view reels that were timed. Up to 60 is fine.
6. **Next episode.** Never ask at the start or in the middle. Stop the story on its most open question, then show a card of about two seconds.
7. **Giveaway.** Put "Comment EPISODE 1" on that last card and in the caption. Put the how-to in a separate reel.
8. **Series.** Episode 2 fell by 86% and 87% in two original series (one of the two was only a day old when counted), so every episode needs its own hook and must make sense alone.

## Check an episode plan

1. Read the user's script or idea. Fill in the JSON below from what is really on the page. Use null where the plan does not say, and never guess in its favour.
2. Save the plan as `plan.json`, then run `python3 reel_check.py plan plan.json`. The script sits beside this file.
3. Tell the user the one or two fixes that matter most, in plain words, each with a rewritten line or shot they can pick. Creative choices are theirs, so offer and don't decide.

```json
{
  "title": "Episode 1",
  "length_s": 50,
  "threat": "a wave as tall as a lighthouse",
  "small_figure": "a boy in a paper boat",
  "both_visible_at_s": 0,
  "clear_without_sound": true,
  "things_to_understand_in_first_3s": 2,
  "feel_for_someone_by_s": 3,
  "open_question": "Why is he rowing towards it?",
  "question_raised_by_s": 3,
  "turn": "the wave is carrying his lost dog home",
  "ends_on_open_question": true,
  "asks_at_s": [48],
  "stands_alone": true
}
```

The score counts how many of the patterns the plan has. It is a checklist, not a forecast.

## Rank reels to find outliers

1. Collect animated reels into a CSV with the columns `account,views,followers,link,first_3_seconds`. Views and followers may be written like 6.7M or 33.1K.
2. Run `python3 reel_check.py rank reels.csv`.
3. Look at the top ones properly, frame by frame, before saying why they worked. Say how many were watched and how many are known only from numbers.

"Times" is views divided by followers. In the 2026 list the middle reel had 37 times and the top tenth had about 240 or more. That list held only reels picked for doing well, so ordinary reels sit far lower. Follower counts are today's and often grew because of the reel, so the real jump was usually bigger.

# viral-animation-reels

A Claude skill for planning animated short reels. It checks an episode plan against patterns seen in 111 animated reels, and ranks reels by views against followers.

- `SKILL.md`: the skill, with what the strongest reels did.
- `reel_check.py`: the script, plain Python 3 with nothing to install.

## Use it

Put this folder in `~/.claude/skills/viral-animation-reels/` for Claude Code, or run the script by itself:

```
python3 reel_check.py plan plan.json
python3 reel_check.py rank reels.csv
```

These are patterns that showed up often, not proven causes. The score is a checklist, not a forecast.

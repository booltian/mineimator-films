# Story

A film of 15 to 30 s carries **one question and one joke that grows**. It has to work without words: only a title on a board and short words on a grade card.

## The shape that works: rule, tries, twist
1. **0 to 3 s, the rule.** A high shot swoops into the place, the teacher points at the board: TODAY: KNOCKING. The viewer knows what "right" looks like.
2. **Three or four tries, 3 to 5 s each.** Each mob does it in the way only that mob can. Weakest joke first.
3. **The last one breaks the rule** and by accident does it best, or takes the whole set with it.
4. **Aftermath, 2 to 3 s.** One quiet picture: a door in a frame without a house.
5. **The verdict, 2 to 3 s.** Grades. The unfair one is the final joke.

## Where jokes come from
Start with what a mob **is** and let the task run into it:

| Mob | Runs into trouble because |
|---|---|
| Creeper | has no arms, and explodes when excited |
| Skeleton | comes apart |
| Enderman | is three blocks high, hates being looked at, teleports, carries blocks |
| Zombie | is too strong and too slow, falls to pieces in daylight |
| Slime | can only bounce, splits in two |
| Spider | takes the wall, never the door |
| Villager | is polite, has his arms folded, and trades for everything |
| Witch | solves it with a potion, always the wrong one |
| Iron golem | is gentle and breaks everything |

A good subject is an everyday action with **one clear right way** that the body gets wrong: waving, whispering, wrapping a present, queueing for lunch.
Bad subjects need talking to understand, or have no visible success.

More formats, 16 subjects and endings: `ideas.md`. What big films do with them: `research.md`.

## Rules of the game are jokes for free
Players know them, so nobody has to explain: undead burn in daylight, a pumpkin on the head lets you look at an enderman, beds explode in the Nether, creepers fear cats,
villagers link up with the nearest bed, water turns lava to stone. `mob_photo.py` is built on the first two.
Check one that you are not sure about on [minecraft.wiki](https://minecraft.wiki); a wrong one is all the comments will talk about.

## Three pitches
Give each in one line with the ending in it: "**Lesson: whispering.** Everyone must cross the library quietly; the ghast sneezes; the only A goes to the sleeping spider."

## The beat list
Write it at the top of the scene as its docstring, and keep it true:
```
0-66    down into the village; Steve points at the board: TODAY: KNOCKING
66-170  the zombie knocks gently and the door falls in
```
For each beat know three things: what the viewer looks at, what changes, and how long it stays still afterwards so the joke can land (10 to 20 frames).

**Join the beginning to the end.** The best last second is one the viewer could have seen coming: in the class photo the enderman runs from the photo camera at the start, and from *you* at the end.

## Test before building
- Tell it in three sentences with "so", "but" and "then". If that needs "and then, and then", there is no story yet.
- Cover the title: is it still clear what they are trying to do?
- Is each try funny for a **different** reason? Cut the one that repeats.
- Fights: every hit must change who is winning. Three exchanges and a finish are enough for 10 s.

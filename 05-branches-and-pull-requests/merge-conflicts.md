# Merge Conflicts

[Module 05](README.md)

A conflict happens when Git cannot combine changes by itself, for example when two branches edit **the same line** differently. It is normal and nothing is broken.

## Safe demonstration

This uses a new throwaway folder.

```bash
mkdir conflict-demo
cd conflict-demo
git init
echo "Event date: to be announced" > README.md
git add README.md
git commit -m "Add event date placeholder"

git switch -c feature/date-a
echo "Event date: 10 March" > README.md
git commit -am "Set date to 10 March"

git switch main
git switch -c feature/date-b
echo "Event date: 12 March" > README.md
git commit -am "Set date to 12 March"

git switch main
git merge feature/date-a
git merge feature/date-b
```

The first merge succeeds. The second reports:

```text
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

`README.md` now contains:

```text
<<<<<<< HEAD
Event date: 10 March
=======
Event date: 12 March
>>>>>>> feature/date-b
```

| Marker | Meaning |
|---|---|
| `<<<<<<< HEAD` to `=======` | The version on your current branch |
| `=======` to `>>>>>>>` | The version being merged in |

## Resolve it

1. **Talk to the other author.** Agree which content is correct.
2. Edit the file to the final text and delete all three markers.
3. Finish:

```bash
git add README.md
git commit -m "Resolve event date conflict"
git status
```

To give up and return to the state before the merge: `git merge --abort`.

Never resolve a conflict by blindly keeping only your version. That silently removes a teammate's work.

# Speaker Notes

[Instructor guide](README.md) · [Agenda](workshop-agenda.md) · [Demo script](live-demo-script.md)

Speak plainly. Lines in quotes can be said as written.

## 1. Opening (0–10)

"Who has a file called final_v2? Who has final_REALLY_final?" Let people laugh. "Today you replace that with something professionals use every day."

"By the end you will have sent a change to a project you do not own, and had it reviewed."

"Errors are normal. Read the message, run `git status`, ask your neighbour, then ask me."

**Ask:** "Have you ever lost work, or overwritten a teammate's?"

**Transition:** "So how do we remember every version without copying folders?"

## 2. Version control, Git and GitHub (10–30)

**Introduce:** "Version control is a time machine with labels."

**Analogy:** video game save points. You choose when to save and what to call it.

**Three areas:** desk (working directory), packing box (staging), sealed and labelled box (commit). "Why have a box? Because not everything on your desk belongs in the same parcel."

**Git vs GitHub:** "Git is the camera. GitHub is the shared album."

Show the diagram in [Module 01](../01-git-fundamentals/README.md).

**Ask:**

- "Can I use Git with no internet?" (Yes, for local work.)
- "If I commit, can my friend see it?" (Not until I push and they have access.)

**Misconceptions:** Git equals GitHub; commit uploads; saving a file is committing.

**Transition:** "The camera is installed. Now we need an album."

## 3. Profile and repository (30–50)

**Introduce:** "A repository is a project folder that remembers."

Show a profile and point at bio, pins and README. "Nobody is impressed by forty empty repositories. One project you can explain is better."

Demonstrate privacy settings and the noreply address. "Commit emails in public repositories can be seen by anyone."

Run [demos 1 and 2](live-demo-script.md#demo-1-check-and-configure-git).

**Ask:** "What would you want a stranger to read first?"

**Misconceptions:** `git config` logs you in; a public repository is free for anyone to reuse (not without a license).

**Transition:** "Let's bring that repository to your laptop."

## 4. First push (50–85)

**Introduce:** "One loop: edit, status, add, commit, push."

Run [demo 3](live-demo-script.md#demo-3-clone-commit-and-push) slowly. Pause after each command and ask, "What do you think `status` will say now?"

**Analogy:** commit messages are labels on moving boxes. "Stuff" helps nobody.

**Misconceptions:** `git add` is permanent; you only need to `add` a file once; `pull` and `clone` are the same.

Walk the room at the first push. Sign-in is the most common blocker.

**Transition:** "That works alone. What happens with three people? Break first."

## 5. Branches and pull requests (95–120)

**Introduce:** "A branch is a safe place to try something."

**Scenario:** college event website: homepage, registration, contact. "Should half-built registration break the homepage?"

"A pull request is not a Git command. It is a conversation: here is my change, please check it."

Run [demos 4 and 5](live-demo-script.md#demo-4-branch-and-pull-request).

**Ask:** "Git sees two different dates on the same line. Which should it pick?" (It cannot know. People decide.)

**Misconceptions:** branches are full folder copies you manage yourself; conflicts mean you broke Git; the reviewer's job is only to click Approve.

**Transition:** "You did this in your own repository. Now do it in mine, where you cannot write."

## 6. Collaboration challenge (120–145)

**Introduce:** "Fork means: my own copy, which I can change. Then I offer the change back."

**Analogy:** you cannot write in the library's book, so you photocopy the page, mark it and hand your suggestion to the librarian.

Run [demo 6](live-demo-script.md#demo-6-fork-and-contribute). Say the two rules aloud: "Clone **your** fork. Add **one** file."

Project the pull request list and review a few, kindly and specifically.

**Misconceptions:** fork equals clone; closing and reopening a PR is needed after every fix.

**Transition:** "You just did the core open-source workflow. Here is what surrounds it."

## 7. Ecosystem (145–165)

"Issues say what needs doing. Projects show who is doing it. Actions check it. Pages publishes it. Releases package it. Discussions is where you ask."

Show this repository's workflow run. Keep it light; no CI/CD deep dive.

**Ask:** "Which tool do you use that you could improve?"

**Misconception:** only expert programmers can contribute. Documentation and bug reports count.

**Transition:** "What does this mean for your career?"

## 8. Close (165–180)

"Recruiters cannot read your mind, but they can read your README."

Be honest: a GitHub profile helps you show work; it does not guarantee a job.

**Recap questions:** "What does `add` do? How is fork different from clone? Where do conflicts get decided?"

"Write down one project you will put on GitHub this month."

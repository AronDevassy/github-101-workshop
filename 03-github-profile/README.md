# 03 — Build a Professional GitHub Profile

[Home](../README.md) · Previous: [Commands](../02-git-commands/README.md) · Next: [First repository](../04-first-repository/README.md)

## Learning objectives

- Set up a clear, honest profile.
- Create a profile README.
- Choose and pin good projects.

## Concept

Your profile is a portfolio. Reviewers look for work they can understand: a clear purpose, setup steps and your own contribution. Quality and authentic activity matter more than a green contribution graph. Do not make empty repositories or meaningless commits.

Guides: [profile setup](profile-setup.md) and [README template](profile-readme-template.md).

## Practical demonstration

1. Create a **public** repository whose name exactly matches your username.
2. Select **Add a README file**.
3. Paste the [template](profile-readme-template.md), edit it and commit.

## Commands (optional CLI route)

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-USERNAME.git
cd YOUR-USERNAME
# edit README.md, then:
git add README.md
git commit -m "Update profile introduction"
git push
```

## Expected result

Your README appears at `https://github.com/YOUR-USERNAME`.

## Common mistakes

- Publishing a phone number, home address or roll number.
- Listing skills you cannot discuss.
- Leaving template placeholders in place.

## Troubleshooting

| Problem | Fix |
|---|---|
| README not showing | Check the repository name matches your username, it is public, and `README.md` is in the root and not empty |
| Commits missing from graph | Check the commit email is on your account; commits must be on the default branch or `gh-pages`, and not in a fork |

## Activity

Write a bio of one or two sentences and have a partner give one suggestion.

## Completion checklist

- [ ] Bio added
- [ ] Profile README published
- [ ] No private information
- [ ] Best repositories pinned (when you have them)

## Further learning

- [Personalize your profile](https://docs.github.com/en/account-and-profile/tutorials/personalize-your-profile)
- [Managing your profile README](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)

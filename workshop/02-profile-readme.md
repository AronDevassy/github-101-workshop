# Step 3 — Create Your Special Repository (Profile README)

[Home](../README.md) · Previous: [Git Basics & Commands](01-git-basics.md) · Next: [Collaboration Challenge](03-collaboration-challenge.md)

**Time:** 0:45 – 1:15 (30 minutes)

GitHub has a cool secret: if you create a **public repository with the exact same name as your GitHub username**, its `README.md` appears right on your GitHub profile page!

---

## 1. Create the Special Repository

1. Click **+ → New repository** on GitHub.
2. For **Repository name**, type your **exact GitHub username** (for example, if your username is `rahul-dev`, name the repo `rahul-dev`).
   - You will see a green message: *"You found a secret! `YOUR-USERNAME/YOUR-USERNAME` is a special repository..."*
3. Set visibility to **Public**.
4. Check **Add a README file**.
5. Click **Create repository**.

## 2. Clone It to Your Laptop

Click the green **Code** button, copy the **HTTPS** URL, and run:

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-USERNAME.git
cd YOUR-USERNAME
code .
```

*(Replace `YOUR-USERNAME` with your real GitHub username.)*

## 3. Basic Markdown Syntax

`README.md` is written in **Markdown** (`.md`). Here is the basic syntax you need:

```markdown
# Main Heading
## Smaller Heading
### Even Smaller Heading

Normal text, **bold text**, and *italic text*.

- Bullet point one
- Bullet point two

1. Numbered item one
2. Numbered item two

[Link text](https://github.com)

`inline code`
```

## 4. Starter Template for Your Profile `README.md`

Paste this into your `README.md` in VS Code, customize it with your details, and **save the file**:

```markdown
# Hi there, I'm YOUR-NAME 👋

I'm an engineering student passionate about learning and building projects.

## About Me

- 🎓 Currently studying: **B.Tech / B.E. in YOUR-BRANCH**
- 🌱 Currently learning: **Git, GitHub, and YOUR-TOPIC**
- 💡 Interests: **Web Development, AI/ML, Open Source** *(edit as you like)*
- 🎯 Goal: **Build real projects and make my first open-source contribution**

## Skills & Tools

- **Languages:** C, Python, Java *(edit as you like)*
- **Tools:** Git, GitHub, VS Code

## Connect With Me

- 💼 LinkedIn: [YOUR-NAME](https://linkedin.com/in/YOUR-LINKEDIN)
- 📧 Email: your-email@example.com *(optional — leave out if you prefer privacy)*
```

## 5. Stage, Commit, and Push

Back in your terminal inside the `YOUR-USERNAME` folder:

```bash
git status
git add README.md
git commit -m "Add profile README"
git push
```

Refresh your GitHub profile page (`https://github.com/YOUR-USERNAME`) — your new profile README is live!

---

## Quick Check

- [ ] Your special repo (`YOUR-USERNAME/YOUR-USERNAME`) is **Public**.
- [ ] Your customized `README.md` is visible right on your GitHub profile page.

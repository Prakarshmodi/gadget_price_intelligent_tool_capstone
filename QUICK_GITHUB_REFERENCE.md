# GitHub Upload - Quick Reference Card

## Commands to Run (Copy & Paste)

### 1️⃣ Initialize Local Repository
```cmd
cd d:\capstone
git init
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 2️⃣ Stage and Commit
```cmd
git add .
git status
git commit -m "Initial commit: Laptop Price Prediction System"
```

### 3️⃣ Connect to GitHub
```cmd
git remote add origin https://github.com/YOUR_USERNAME/capstone-laptop-price-predictor.git
git branch -M main
```

### 4️⃣ Push to GitHub
```cmd
git push -u origin main
```

---

## Created Files for You ✅

| File | Purpose |
|------|---------|
| `.gitignore` | Excludes sensitive files from Git |
| `.env.example` | Template for environment variables |
| `LICENSE` | MIT License for the project |
| `CONTRIBUTING.md` | Guidelines for contributors |
| `GITHUB_SETUP.md` | Detailed GitHub setup instructions |
| `GITHUB_UPLOAD_GUIDE.md` | Complete upload guide |

---

## Important Notes

⚠️ **BEFORE PUSHING:**
- Verify `.env` is NOT in staged files
- Confirm `.gitignore` is present
- Check `.env.example` has no real credentials

✅ **AFTER PUSHING:**
- Visit your GitHub repo URL
- Verify all files are there
- Share link with portfolio

---

## Your Repository URL

Once created, your repository will be at:

```
https://github.com/YOUR_USERNAME/capstone-laptop-price-predictor
```

---

## Quick Git Commands for Later

```cmd
# Check status
git status

# View history
git log --oneline

# Pull latest (if working with others)
git pull origin main

# Make future commits
git add .
git commit -m "Your message"
git push origin main
```

---

**Need Help?**
- Read: `GITHUB_UPLOAD_GUIDE.md`
- Follow: Step-by-step instructions above
- Reference: `GITHUB_SETUP.md` for detailed git help

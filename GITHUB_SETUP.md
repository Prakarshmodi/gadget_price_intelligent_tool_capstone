# GitHub Upload Instructions

## Prerequisites
- Git installed on your system ([Download Git](https://git-scm.com/))
- GitHub account ([Create GitHub Account](https://github.com/signup))

## Step 1: Initialize Local Git Repository

Open Command Prompt/PowerShell in your project directory and run:

```cmd
git init
```

This creates a `.git` folder to track your project history.

## Step 2: Configure Git User (First Time Only)

Set your name and email for commits:

```cmd
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## Step 3: Add Files to Staging Area

```cmd
git add .
```

This stages all files for commit (respecting .gitignore rules).

## Step 4: Create Your First Commit

```cmd
git commit -m "Initial commit: Laptop Price Prediction System"
```

## Step 5: Create Repository on GitHub

1. Visit [GitHub.com](https://github.com)
2. Log in to your account
3. Click the **+** icon in top-right corner
4. Select **New repository**
5. Fill in details:
   - **Repository name**: `capstone-laptop-price-predictor` (or your preferred name)
   - **Description**: "ML-powered laptop price prediction system with Streamlit and MySQL"
   - **Visibility**: Choose Public (for portfolio) or Private
   - **Initialize with**: Leave unchecked (you already have files)
6. Click **Create repository**

## Step 6: Connect Local Repository to GitHub

After creating the repo, GitHub shows you the commands. Run these (replace YOUR_USERNAME and REPO_NAME):

```cmd
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git push -u origin main
```

**Example:**
```cmd
git branch -M main
git remote add origin https://github.com/john-doe/capstone-laptop-price-predictor.git
git push -u origin main
```

## Step 7: Verify Upload

1. Go to your GitHub repository URL
2. Verify all files are visible
3. Check that `.env` file is NOT uploaded (only `.env.example` should be there)

## Future Commits (After Initial Upload)

For subsequent updates:

```cmd
git add .
git commit -m "Your meaningful commit message"
git push origin main
```

## Useful Git Commands

```cmd
# Check status
git status

# View commit history
git log --oneline

# Check remote URL
git remote -v

# Pull latest changes (if working with others)
git pull origin main

# Create a new branch
git checkout -b feature-name

# Switch branches
git checkout branch-name

# Delete a branch
git branch -d branch-name
```

## Important Notes

⚠️ **Security:**
- Never commit `.env` file with sensitive credentials
- Use `.env.example` to show required variables
- Always check `.gitignore` before pushing

📝 **Commit Messages:**
- Use clear, descriptive messages
- Start with action verb (Add, Fix, Update, etc.)
- Keep messages concise but informative

🔗 **Repository URL:**
- HTTPS: `https://github.com/USERNAME/REPO_NAME.git` (recommended for beginners)
- SSH: `git@github.com:USERNAME/REPO_NAME.git` (requires SSH setup)

## Troubleshooting

**Problem: "fatal: remote origin already exists"**
```cmd
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
```

**Problem: "Permission denied (publickey)"**
- You're using SSH but haven't configured SSH keys
- Switch to HTTPS or set up SSH keys

**Problem: "Updates were rejected because the tip of your current branch is behind"**
```cmd
git pull origin main
git push origin main
```

## Additional Resources

- [GitHub Hello World Guide](https://guides.github.com/activities/hello-world/)
- [Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)
- [Commit Message Best Practices](https://chris.beams.io/posts/git-commit/)

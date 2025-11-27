# How to Upload Your Project to GitHub 🚀

Follow these steps to upload your "Fake News Detection System" to GitHub.

## Prerequisites
- **Git** installed on your computer. (Check by running `git --version` in terminal)
- A **GitHub Account**.

## Step 1: Initialize Git
Open your terminal in the project folder (`c:\Users\Wasee\OneDrive\Desktop\fake news detection by using ML`) and run:

```bash
git init
```

## Step 2: Add Files
We have already created a `.gitignore` file to exclude unnecessary files (like virtual environments and temporary data). Now, add your project files:

```bash
git add .
```

## Step 3: Commit Changes
Save your changes with a message:

```bash
git commit -m "Initial commit - Fake News Detection System"
```

## Step 4: Create a Repository on GitHub
1. Go to [GitHub.com](https://github.com/) and log in.
2. Click the **+** icon in the top-right corner and select **New repository**.
3. Name your repository (e.g., `fake-news-detection`).
4. Keep it **Public** (or Private if you prefer).
5. **Do not** check "Initialize with README" (we already have one).
6. Click **Create repository**.

## Step 5: Connect and Push
Copy the commands shown on the GitHub page under "…or push an existing repository from the command line". They will look like this:

```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/fake-news-detection.git
git push -u origin main
```
*(Replace `YOUR_USERNAME` with your actual GitHub username)*

## Done! 🎉
Refresh your GitHub repository page, and you should see your project files uploaded!

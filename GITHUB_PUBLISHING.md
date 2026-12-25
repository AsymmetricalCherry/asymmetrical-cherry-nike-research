# Publishing this repository to GitHub

The research package is complete locally. To publish it under the authenticated Asymmetrical Cherry account, create an **empty public repository** named `asymmetrical-cherry-nike-research` (do not initialise it with a README, licence or `.gitignore`), then push this folder.

From the extracted repository root:

```bash
git init
git branch -M main
git add .
git commit -m "Publish Nike research investigation and datasets"
git remote add origin https://github.com/AsymmetricalCherry/asymmetrical-cherry-nike-research.git
git push -u origin main
```

After pushing, confirm that the GitHub Actions workflow named **Repository integrity** completes successfully. The repository URL is not live until the empty repository is created and this push succeeds.

# Continue on another Windows computer
[ConnectHub on GitHub](https://github.com/patelnital25/API-Integration-Documentation) is public. GitHub shares the lab and CHECKPOINT.md. It does not transfer chat history, apps, tokens or the ignored PROGRESS.md file.

## First visit
1. Install [Git for Windows](https://git-scm.com/download/win) and Python 3.10 or newer. Open a local parent folder in Codex and ask it to clone the repository linked above. GitHub Desktop is optional. Use a separate clone per PC outside synced folders.
2. Open the cloned folder in Codex. Follow [README.md](README.md) to start the API. Import the demo files into Postman when needed and obtain a new token.
3. Ask Codex to read AGENTS.md and CHECKPOINT.md, check local PROGRESS.md if present and resume one exercise at a time.

## Each time you switch
- Before training, ask Codex to check local changes and pull main safely. If bringing a newer private PROGRESS.md, back up existing notes before copying it into the project. Without it, resume from the public checkpoint.
- Before leaving, ask Codex to save detailed feedback locally and update the public checkpoint with course position only. Review the changes, commit and push the checkpoint and verify it on GitHub. Sign in through GitHub when prompted.
- For full history, transfer PROGRESS.md separately through private storage you control. Git ignores that file. Use one laptop at a time and reconcile conflicting records before continuing.
- Keep the tracked Postman token empty. Never replace the demo template with an export containing real credentials.

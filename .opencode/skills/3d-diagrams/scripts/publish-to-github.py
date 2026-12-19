#!/usr/bin/env python3
"""
publish-to-github.py
Part of the "3D Diagrams" skill — works on any AI agent / any OS with Python.

Creates a GitHub repository, pushes the listed diagram file(s), enables
GitHub Pages, and prints the public URL(s).

Usage:
    python scripts/publish-to-github.py <repo-name> [diagram-file...]

Prerequisites:
    - git
    - gh (GitHub CLI), authenticated:  gh auth login
"""

import subprocess
import sys
import shutil


def run(cmd, check=True):
    return subprocess.run(cmd, check=check, capture_output=True, text=True)


def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/publish-to-github.py <repo-name> [diagram-file...]")
        sys.exit(1)

    repo_name = sys.argv[1]
    diagram_files = sys.argv[2:] or ["."]

    for tool in ("git", "gh"):
        if not shutil.which(tool):
            print(f"error: '{tool}' is required", file=sys.stderr)
            sys.exit(1)

    auth = subprocess.run(["gh", "auth", "status"], capture_output=True, text=True)
    if auth.returncode != 0:
        print("error: not authenticated with gh. Run: gh auth login", file=sys.stderr)
        sys.exit(1)

    print(f"Creating GitHub repository: {repo_name}")
    run(["gh", "repo", "create", repo_name, "--public", "--source=.", "--remote=origin", "--confirm"])

    print("Committing diagram files...")
    run(["git", "add"] + diagram_files)
    status = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
    if status.stdout.strip():
        run(["git", "commit", "-m", "Add 3D diagram files"])

    print("Pushing to GitHub...")
    run(["git", "branch", "-M", "main"])
    run(["git", "push", "-u", "origin", "main"])

    print("Enabling GitHub Pages...")
    pages = subprocess.run(["gh", "pages", "enable"], capture_output=True, text=True)
    if pages.returncode != 0:
        print("warning: could not auto-enable Pages; enable it manually in repo Settings > Pages")

    user = subprocess.run(["gh", "api", "user", "--jq", ".login"], capture_output=True, text=True)
    user = user.stdout.strip() or "<your-username>"

    repo_url = f"https://github.com/{user}/{repo_name}"
    pages_url = f"https://{user}.github.io/{repo_name}/"

    print()
    print("=== Published ===")
    print(f"Repository: {repo_url}")
    print(f"Pages URL:  {pages_url}")


if __name__ == "__main__":
    main()

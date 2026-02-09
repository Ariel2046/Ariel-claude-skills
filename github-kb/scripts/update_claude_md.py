#!/usr/bin/env python3
import os
import subprocess

github_dir = "/Users/zuwei/github"
claude_md = os.path.join(github_dir, "CLAUDE.md")

def update_index():
    if not os.path.exists(github_dir):
        os.makedirs(github_dir)
    
    repos = []
    for item in os.listdir(github_dir):
        if os.path.isdir(os.path.join(github_dir, item)) and item.startswith('.'):
            continue
    
    with open(claude_md, 'w') as f:
        f.write("# 本地 GitHub 仓库索引\n\n")
        for repo in repos:
            f.write(f"- {repo}: \n")
    
    print(f"Updated {claude_md} with {len(repos)} repositories")

if __name__ == "__main__":
    update_index()

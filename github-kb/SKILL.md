---
name: github-kb
description: 本地 GitHub 仓库知识库管理工具。当用户提到 github、repo、仓库、issue、PR 等关键词时触发。优先在本地目录 /Users/zuwei/github 查找仓库，支持克隆新仓库、搜索 GitHub、分析本地仓库等功能。如果用户没有 gh 命令，使用 curl + GitHub API 作为备选。
---

# GitHub 知识库 (GitHub KB)

## 本地仓库根目录
/Users/zuwei/github

## 工作流程

### 1. 检查本地目录
首先确认本地仓库目录是否存在：
\`\`\`bash
ls -la /Users/zuwei/github
\`\`\`

### 2. 管理 CLAUDE.md 索引
- 在 /Users/zuwei/github/CLAUDE.md 中维护所有本地仓库的列表和摘要
- 每个 repo 一行：\`- repo名: 一句话描述\`
- 下载新仓库后自动更新此文件

### 3. 响应用户查询
- 如果用户询问某个仓库，先检查本地是否存在
- 本地存在：进入目录分析代码回答
- 本地不存在：询问是否克隆，或使用 curl 搜索 GitHub

### 4. GitHub 搜索（无 gh 命令时）
使用 curl 替代：
\`\`\`bash
curl -s "https://api.github.com/search/issues?q=关键词+repo:用户名/仓库名" | jq '.items[] | {title, url}'
\`\`\`

## 触发条件
- 关键词：github, repo, repository, 仓库, issue, pr, clone, 下载

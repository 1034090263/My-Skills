# Codex Skills

个人 Codex Skill 备份仓库。每个 Skill 都位于 `skills/<skill-name>/`，入口文件为 `SKILL.md`。

## Included skills

| Skill | 用途 |
|---|---|
| `academic-humanize-writing` | 润色中英文科研论文，降低长句、名词堆叠和模板化表达，同时保留公式、引用、数值与技术含义。 |
| `automotive-narration-video` | 为汽车历史、文化和工程主题制作中文解说视频包、4K 2×2 分镜板及 MiniMax H3 提示词。 |
| `h3-prompt-writing` | 编写 MiniMax H3 的 T2VA、I2VA、FL2VA、L2VA 和 Ref2VA 视频生成提示词。 |
| `patent-skill` | 创建和修订中文专利权利要求、说明书、公式及原生 PowerPoint 专利附图。 |

## Install

克隆仓库：

```powershell
git clone https://github.com/1034090263/My-Skills.git
```

安装某个 Skill：

```powershell
Copy-Item -Recurse -LiteralPath '.\My-Skills\skills\academic-humanize-writing' -Destination "$env:USERPROFILE\.codex\skills\academic-humanize-writing"
```

也可以把 `skills/` 下需要的目录复制到：

```text
~/.codex/skills/
```

若 Codex 没有立即发现新 Skill，请重新启动 Codex。

## Repository scope

- 仅包含个人安装或创建的 Skill。
- 不包含 Codex 的 `.system` Skill。
- 不包含插件缓存、账号凭据、访问令牌或本机用户路径。

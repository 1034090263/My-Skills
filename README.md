# Codex Skills

个人 Codex Skill 备份仓库。每个 Skill 都位于 `skills/<skill-name>/`，入口文件为 `SKILL.md`。

## Included skills

| Skill | 用途 |
|---|---|
| `academic-humanize-writing` | 去除科研论文的 AI 味：先列出 AI 写作的典型问题（复杂定语、生造词组、抽象和装高级的表达、过度精炼与逻辑跳跃、术语未定义、非常见符号、证明写成大段、主谓不搭配、能用简短名称却写成长描述、过度保守或过度声称、自我否定），再给出对应改法、证明与记号规范和自检清单，同时保留公式、引用、数值与技术含义。 |
| `automotive-narration-video` | 为汽车历史、文化和工程主题制作中文解说视频包、4K 2×2 分镜板及 MiniMax H3 提示词。 |
| `h3-prompt-writing` | 编写 MiniMax H3 的 T2VA、I2VA、FL2VA、L2VA 和 Ref2VA 视频生成提示词。 |
| `patent-skill` | 创建和修订中文专利权利要求、说明书、公式及原生 PowerPoint 专利附图。 |
| `ieee-paper-figures` | 按 IEEE 期刊风格绘制论文结果图（matplotlib）和方法框架图（TikZ），附参考论文图例、样式模块、框架图模板及图文一致性检查清单。 |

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

## Sync to GitHub

仓库根目录提供 `sync-skills.ps1`。它会：

1. 扫描 `~/.codex/skills/` 下所有包含 `SKILL.md` 的个人 Skill；
2. 排除 `.system` 和插件缓存；
3. 将新增和修改镜像到本仓库，检查常见密钥格式；
4. 自动提交并推送到 `origin/main`；
5. Windows 系统代理可用时自动让 Git 通过该代理连接 GitHub。

日常同步只需在仓库目录运行：

```powershell
.\sync-skills.ps1
```

指定提交说明：

```powershell
.\sync-skills.ps1 -Message "Update academic writing skill"
```

只同步和提交、不推送：

```powershell
.\sync-skills.ps1 -NoPush
```

如果 PowerShell 阻止脚本运行，可使用：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\sync-skills.ps1
```

## Repository scope

- 仅包含个人安装或创建的 Skill。
- 不包含 Codex 的 `.system` Skill。
- 不包含插件缓存、账号凭据、访问令牌或本机用户路径。

<div align="center">
  <h1>codebase-onboarding-skill</h1>
  <p><a href="README_EN.md">English</a></p>
  <p><em>给一个陌生项目 10 分钟，还你一份新人上手手册 + 架构全景图。</em></p>
  <p>
    <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-yellow.svg"></a>
    <img alt="Type: Agent Skill" src="https://img.shields.io/badge/Type-Agent%20Skill-7c3aed">
    <img alt="Cursor Compatible" src="https://img.shields.io/badge/Cursor-Compatible-00B8D9">
    <img alt="VS Code Compatible" src="https://img.shields.io/badge/VS%20Code-Compatible-007ACC?logo=visual-studio-code&logoColor=white">
    <img alt="Copilot Compatible" src="https://img.shields.io/badge/Copilot-Compatible-222222?logo=githubcopilot&logoColor=white">
    <img alt="Codex Compatible" src="https://img.shields.io/badge/Codex-Compatible-0A66C2">
    <img alt="Claude Code Compatible" src="https://img.shields.io/badge/Claude%20Code-Compatible-D97706">
  </p>
</div>

扫描当前代码库，自动生成两份新人上手文档（输出到项目根目录）：

- `快速上手-{项目名}.md`：10 分钟跑起来、目录结构、核心模块、开发流程速查、常见坑点
- `架构详解-{项目名}.md`：Mermaid 架构全景图、模块深度分析、代码阅读路径、设计决策

## 为什么需要这个？

每个开发者都经历过这些痛苦：

- **新人入职**：clone 下来一个项目，不知道从哪里开始看
- **接手项目**：上一个人走了，留下的文档要么没有，要么过时
- **面试准备**：被问"说说你项目的架构"，脑子一片空白
- **技术评审**：需要快速理解一个陌生项目的设计

这个 skill 让 AI 帮你做这件事——打开项目，触发一次，两份文档就生成好了。

## 效果演示

在任意 AI 编码工具中打开你的项目，输入：

```
/codebase-onboarding-skill
```

AI 会自动扫描代码库，在项目根目录生成：

```
your-project/
├── 快速上手-your-project.md    # 10 分钟快速上手
├── 架构详解-your-project.md    # 深度架构分析
└── ...
```

## 输出文件

| 文件 | 用途 | 适合谁 |
|------|------|--------|
| `快速上手-{项目名}.md` | 跑起来、看结构、查命令、避坑 | 刚 clone 的新人、面试前临时抱佛脚 |
| `架构详解-{项目名}.md` | 全景图、模块分析、阅读路径、设计决策 | 接手开发的新成员、做技术评审的人 |

### 快速上手包含

- 项目一句话介绍（简历可用）
- 技术栈速览表格（自动检测，含版本）
- 5 分钟跑起来（从 clone 到看到效果的完整步骤）
- 目录结构总览（树形图 + 职责注释）
- 核心模块一句话表（模块 / 职责 / 入口文件 / 关键依赖）
- 开发流程速查表（跑测试、lint、构建、部署）
- 常见坑点与 FAQ（现象 → 原因 → 解决方案）

### 架构详解包含

- Mermaid 架构全景图（前端 / 后端 / 数据层 / 外部依赖）
- 分层架构说明（每层引用具体文件路径）
- 核心模块深度分析（≥3 个模块，含入口/出口/关键流程图）
- 数据流与状态管理
- 关键设计决策表（≥3 个，含取舍分析）
- 代码阅读路径（3 条：30 分钟 / 2 小时 / 半天）
- 外部依赖清单（含可替换性评估）
- 测试架构分析
- 部署与运维说明
- 已知技术债务（从 TODO/FIXME 提取）

## 快速开始

### 安装前要分清的两件事

1. **Skill 装在哪**：`install.sh` 会把本仓库**整份拷贝**到编辑器约定的目录。只有这样，Agent 才能在对话里**加载这份规则**。
2. **上手文档写在哪**：取决于你**在 IDE 里打开的是哪个文件夹**。在**目标项目**根目录打开工作区并触发 skill 后，`快速上手-*.md` 与 `架构详解-*.md` 会出现在**该项目的根目录**。

### 1）克隆仓库

```bash
git clone https://github.com/gky051224/codebase-onboarding-skill.git
cd codebase-onboarding-skill
chmod +x install.sh
```

### 2）安装 skill

**推荐：自动探测（无参数）**

```bash
./install.sh
```

执行后大致会发生什么：

1. **校验** `SKILL.md` 是否可用。
2. **自动探测平台**：按固定顺序检查常见路径（`~/.claude` → Claude Code；`~/.cursor` → Cursor；以此类推）。
3. **拷贝** skill 内容到该平台的默认用户级目录。
4. 目标为 Cursor 时，额外生成 `.mdc` 文件。
5. 输出成功提示。

**显式平台 / 只给某一个项目安装**

| 你的情况 | 在**哪个目录**执行 | 命令 | 装完后 skill 在哪 |
|----------|-------------------|------|-------------------|
| Claude Code | **skill 仓库根** | `./install.sh --platform claude-code` | `~/.claude/skills/codebase-onboarding-skill/` |
| Cursor，所有项目 | **skill 仓库根** | `./install.sh --platform cursor` | `~/.cursor/rules/codebase-onboarding-skill/` |
| Cursor，单个项目 | **目标项目根** | `/path/to/install.sh --platform cursor --project` | `项目/.cursor/rules/codebase-onboarding-skill/` |
| VS Code + Copilot | **目标项目根** | `/path/to/install.sh --platform copilot --project` | `项目/.github/skills/codebase-onboarding-skill/` |
| Codex / 其他 | **目标项目根** | `/path/to/install.sh --platform codex --project` | `项目/.agents/skills/codebase-onboarding-skill/` |

更多参数：

```bash
./install.sh --help
```

支持的 `--platform` 值：`claude-code`、`copilot`、`cursor`、`windsurf`、`cline`、`codex`、`gemini`、`kiro`、`trae`、`goose`、`opencode`、`roo-code`、`antigravity`、`universal`

### 3）确认安装成功

- 打开对应目录，应能看到 `SKILL.md`（Cursor 还有 `.mdc` 文件）。
- **效果验证**：在任意已配置的工具中**打开一个项目**，输入 `/codebase-onboarding-skill`。

### 4）在目标项目里触发

在**被分析项目**的工作区开启新对话：

```text
/codebase-onboarding-skill
```

可选参数：

```text
/codebase-onboarding-skill 项目背景：电商中台，团队 8 人，处于快速迭代期
/codebase-onboarding-skill 关注方向：后端
/codebase-onboarding-skill 排除目录：vendor, node_modules, dist
```

## 可选：安装前预览

```bash
cd /path/to/your-project
/path/to/codebase-onboarding-skill/install.sh --platform cursor --project --dry-run
```

## 仓库结构

```text
codebase-onboarding-skill/
├── SKILL.md                              # 核心指令（frontmatter + 触发规则 + 输出契约）
├── install.sh                            # 跨平台安装脚本（支持 14+ 个 AI 编码工具）
├── README.md                             # 中文说明
├── README_EN.md                          # English README
├── LICENSE                               # MIT License
├── .gitignore
├── references/                           # 参考文档
│   ├── architecture-patterns.md          # 架构分析模式与常见陷阱
│   ├── output-templates.md               # 输出骨架与文件名约定
│   ├── reading-path-strategies.md        # 代码阅读路径策略
│   └── tech-stack-detection.md           # 技术栈检测与描述规范
└── scripts/                              # 辅助脚本
    ├── check_inputs.py                   # 输入校验（扫描项目目录）
    └── build_prompt.py                   # Prompt 构建器
```

## 技术栈自动检测

skill 会自动从以下文件检测技术栈：

| 文件 | 提取信息 |
|------|----------|
| `package.json` | 项目名、依赖列表、脚本命令 |
| `tsconfig.json` | TypeScript 配置 |
| `pom.xml` / `build.gradle` | Java 项目信息 |
| `Cargo.toml` | Rust 项目信息 |
| `go.mod` | Go module 信息 |
| `pyproject.toml` / `requirements.txt` | Python 项目信息 |
| `docker-compose.yml` | 服务编排 |
| `.env.example` | 环境变量模板 |
| `Makefile` | 常用命令 |
| `.github/workflows/` | CI/CD 流程 |

## 与 interview-analyzer-skill 的关系

[interview-analyzer-skill](https://github.com/Jaxon1216/interview-analyzer-skill) 是姊妹项目：

| | codebase-onboarding-skill | interview-analyzer-skill |
|---|---|---|
| **场景** | 新人入职、项目上手 | 面试准备、简历优化 |
| **产出** | 上手文档 + 架构全景图 | 导学文档 + 面经口播 |
| **触发** | `/codebase-onboarding-skill` | `/interview-analyzer-skill` |
| **配合使用** | 先用 onboarding 理解项目 | 再用 interview 准备面试 |

建议两个都装，先理解项目，再准备面试，一条龙。

## 升级说明

已安装目录是"拷贝产物"，不会随 GitHub 自动更新。

```bash
cd codebase-onboarding-skill
git pull
./install.sh --platform <你的平台> [--project]
```

## 常见问题

### 扫描会不会很慢？

不会。skill 只读关键文件（配置、入口、路由、模型、测试抽样），不逐行扫描全部代码。中型项目（1000 文件以内）通常 1 分钟内完成分析。

### 生成的文档准确吗？

skill 基于代码实际内容生成，所有文件路径都是仓库中真实存在的。但 AI 可能在设计意图推断上有偏差——文档中标注了"推测"的部分需要人工确认。

### 支持哪些语言/框架？

理论上支持所有主流语言和框架。已针对以下做了优化：

- **前端**：React、Vue、Next.js、Nuxt、Svelte
- **后端**：Express、Fastify、NestJS、Spring Boot、Django、FastAPI、Gin
- **语言**：TypeScript、JavaScript、Python、Java、Go、Rust

### 生成后我该先看哪份文档？

先看 `快速上手`（跑起来、了解结构），再看 `架构详解`（深入理解设计）。

### 排除目录怎么用？

如果项目有大量不需要分析的目录（如 `vendor`、`test-fixtures`、`docs/examples`），可以在触发时指定：

```
/codebase-onboarding-skill 排除目录：vendor, test-fixtures, docs/examples
```

### 更新后会自动生效吗？

不会。需要拉取最新代码并重新执行 `install.sh`。

## 贡献指南

欢迎 Issue、PR、讨论！

1. Fork 本仓库
2. 创建特性分支：`git checkout -b feature/amazing-feature`
3. 提交更改：`git commit -m 'Add amazing feature'`
4. 推送分支：`git push origin feature/amazing-feature`
5. 提交 Pull Request

## 反馈与支持

- 需求 / 建议 / 商用 / 二开：提 Issue 或联系维护者
- 欢迎 **Star**、**Fork** 按场景定制

## License

本项目采用 **MIT License**，完整条款见 **[LICENSE](LICENSE)**。

使用或再分发本软件时：**请保留**版权与许可声明；**商用 / 二开** 请**标注来源**（例如本仓库链接），便于他人找到原版。

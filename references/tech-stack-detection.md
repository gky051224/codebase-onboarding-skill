# 技术栈检测与描述规范

用于从代码库自动检测技术栈，并以规范格式输出到「快速上手」文档。

---

## 检测源优先级

| 优先级 | 文件 | 提取信息 |
|--------|------|----------|
| 1 | `package.json` | 项目名、版本、依赖列表、脚本命令 |
| 2 | `tsconfig.json` / `jsconfig.json` | TypeScript/JavaScript 配置、路径别名 |
| 3 | `pom.xml` / `build.gradle` | Java 项目名、依赖、构建工具 |
| 4 | `Cargo.toml` | Rust 项目名、依赖、版本 |
| 5 | `go.mod` / `go.sum` | Go module 名、依赖 |
| 6 | `pyproject.toml` / `setup.py` / `requirements.txt` | Python 项目名、依赖 |
| 7 | `docker-compose.yml` / `Dockerfile` | 服务编排、运行环境 |
| 8 | `.env.example` / `.env.sample` | 环境变量列表 |
| 9 | `Makefile` / `Taskfile.yml` | 常用命令 |
| 10 | `.github/workflows/*.yml` | CI/CD 流程 |

---

## 依赖分类规则

从 `package.json` 的 `dependencies` 和 `devDependencies`（或等效文件）分类：

### 核心框架（运行时）
| 包名关键词 | 分类 |
|-----------|------|
| `react`, `vue`, `angular`, `svelte`, `solid` | 前端框架 |
| `next`, `nuxt`, `gatsby`, `remix`, `astro` | 全栈框架 |
| `express`, `koa`, `fastify`, `hono`, `nest` | 后端框架 |
| `spring-boot`, `django`, `flask`, `fastapi`, `gin`, `fiber` | 后端框架 |

### 数据层（运行时）
| 包名关键词 | 分类 |
|-----------|------|
| `prisma`, `typeorm`, `sequelize`, `drizzle`, `mongoose` | ORM / 数据访问 |
| `pg`, `mysql2`, `sqlite3`, `mongodb`, `redis` | 数据库驱动 |
| `knex`, ` objection` | 查询构建器 |

### 状态管理（运行时）
| 包名关键词 | 分类 |
|-----------|------|
| `redux`, `zustand`, `jotai`, `recoil`, `mobx` | 前端状态管理 |
| `pinia`, `vuex` | Vue 状态管理 |
| `xstate` | 状态机 |

### 工具链（devDependencies）
| 包名关键词 | 分类 |
|-----------|------|
| `eslint`, `prettier`, `biome`, `oxlint` | 代码质量 |
| `vitest`, `jest`, `mocha`, `pytest`, `junit` | 测试框架 |
| `webpack`, `vite`, `esbuild`, `rollup`, `turbopack` | 构建工具 |
| `typescript`, `@types/*` | 类型系统 |
| `husky`, `lint-staged`, `commitlint` | Git hooks |

---

## 版本检测策略

1. **优先从 lock 文件读精确版本**：`package-lock.json`、`yarn.lock`、`pnpm-lock.yaml`
2. **其次从依赖声明读范围版本**：`package.json` 中的 `"react": "^18.2.0"`
3. **检测不到的写 `-`**：不要猜测

---

## "一句话说明" 规范

对每个技术选型，用一句话说清**它在这个项目中做什么**，不要写通用介绍。

- **错误**：`React —— 用于构建用户界面的 JavaScript 库`
- **正确**：`React 18 —— 前端 UI 渲染，使用 hooks 管理组件状态`

- **错误**：`PostgreSQL —— 强大的开源关系型数据库`
- **正确**：`PostgreSQL 15 —— 主数据库，存储用户、订单、商品数据`

---

## 启动命令检测

从以下来源提取启动命令：

| 来源 | 提取方式 |
|------|----------|
| `package.json` → `scripts` | `npm run dev`、`npm start`、`npm run serve` |
| `Makefile` | `make dev`、`make run`、`make start` |
| `docker-compose.yml` | `docker-compose up` |
| `Dockerfile` → `CMD` | `docker build && docker run` |
| `README.md` | 从「Getting Started」或「Quick Start」章节提取 |

启动命令的**默认端口**：从配置文件、环境变量模板、或框架默认值推断。

---

## 环境要求检测

| 检测项 | 检测方式 |
|--------|----------|
| Node.js 版本 | `package.json` → `engines.node`、`.nvmrc`、`.node-version` |
| Python 版本 | `pyproject.toml` → `python_requires`、`.python-version`、`runtime.txt` |
| Go 版本 | `go.mod` → `go 1.xx` |
| Java 版本 | `pom.xml` → `<java.version>`、`build.gradle` → `sourceCompatibility` |
| 包管理器 | `pnpm-lock.yaml` → pnpm、`yarn.lock` → yarn、`package-lock.json` → npm |

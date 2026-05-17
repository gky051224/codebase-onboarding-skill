# 输出骨架与文件名约定

约定：**项目根目录**（用户当前打开的工作区根）生成：

- `快速上手-{项目名}.md`
- `架构详解-{项目名}.md`

`{项目名}` 从 `package.json` 的 `name` 字段、`pom.xml` 的 `artifactId`、`Cargo.toml` 的 `name`、`go.mod` 的 module 路径最后一段、或目录名自动提取。建议 2～8 个字符，不含 `/\\:*?"<>|` 等路径非法字符。

---

## 项目一句话介绍模板

用 **1～2 句** 说清：这个项目是什么、解决什么问题、核心价值。

**抽象公式**：

> {项目名} 是一个 {技术形态}，用于 {核心功能}。它帮助 {目标用户} {解决的问题}，支持 {关键能力 A、B、C}。

**示例**：

> ShopAdmin 是一个电商中台管理系统，用于管理商品、订单和用户。它帮助运营团队高效处理日常业务，支持多租户、权限控制和实时数据看板。

---

## 技术栈速览表格模板

| 层次 | 技术选型 | 版本 | 一句话说明 |
|------|----------|------|-----------|
| 前端框架 | React / Vue / Next.js | 18.x / 3.x / 14.x | UI 渲染与路由 |
| 状态管理 | Zustand / Pinia / Redux | - | 客户端状态 |
| 后端框架 | Express / Spring Boot / Gin | 4.x / 3.x / 1.x | HTTP 服务 |
| 数据库 | PostgreSQL / MySQL / MongoDB | 15 / 8 / 7 | 持久化存储 |
| 缓存 | Redis | 7.x | 热数据缓存 |
| 消息队列 | Kafka / RabbitMQ | - | 异步处理 |
| 容器化 | Docker / K8s | - | 部署与编排 |
| 工具链 | ESLint / Prettier / Vitest | - | 代码质量 |

版本栏：能从 `package.json`、`pom.xml` 等检测到的写具体版本，检测不到的写 `-`。

---

## 目录结构树形图模板

```
project-root/
├── src/                    # 核心源码
│   ├── api/                # API 路由与控制器
│   ├── services/           # 业务逻辑层
│   ├── models/             # 数据模型与类型定义
│   ├── middleware/          # 中间件（鉴权、日志、错误处理）
│   ├── utils/              # 工具函数
│   └── config/             # 配置管理
├── tests/                  # 测试文件
│   ├── unit/               # 单元测试
│   └── integration/        # 集成测试
├── scripts/                # 构建与部署脚本
├── docs/                   # 文档
├── docker/                 # Docker 相关配置
├── .github/                # GitHub Actions CI/CD
├── package.json            # 依赖与脚本
├── tsconfig.json           # TypeScript 配置
├── .env.example            # 环境变量模板
└── README.md               # 项目说明
```

**规则**：
- 只展示有意义的目录，跳过 `node_modules`、`.git`、`dist`、`build`、`__pycache__` 等
- 每个目录后用 `# 注释` 标注职责
- 展示 1～2 层，不超过 3 层深度

---

## 核心模块表格模板

| 模块 | 一句话职责 | 入口文件 | 关键依赖 |
|------|-----------|----------|----------|
| 用户认证 | 登录、注册、JWT 签发与校验 | `src/api/auth.ts` | `jsonwebtoken`, `bcrypt` |
| 订单服务 | 订单创建、状态流转、支付回调 | `src/services/order.ts` | `payment-sdk`, `redis` |
| 权限中间件 | RBAC 权限校验、资源访问控制 | `src/middleware/auth.ts` | `casbin` |

---

## 开发流程速查表格模板

| 操作 | 命令 | 说明 |
|------|------|------|
| 安装依赖 | `npm install` | 首次 clone 后执行 |
| 启动开发 | `npm run dev` | 热重载，默认端口 3000 |
| 跑测试 | `npm test` | Vitest 单测 + 集成 |
| 跑单个测试 | `npm test -- auth.test.ts` | 只跑指定文件 |
| Lint | `npm run lint` | ESLint 检查 |
| Format | `npm run format` | Prettier 格式化 |
| 构建 | `npm run build` | 产物在 `dist/` |
| 类型检查 | `npm run typecheck` | `tsc --noEmit` |

---

## 常见坑点模板

### 坑点 1：{现象标题}
- **现象**：{新人会看到什么报错/异常}
- **原因**：{为什么会发生}
- **解决**：{具体操作步骤}

### 坑点 2：{现象标题}
- **现象**：{……}
- **原因**：{……}
- **解决**：{……}

---

## 架构全景图 Mermaid 模板

```mermaid
graph TD
    subgraph 前端
        A[Next.js App] --> B[API Client]
    end

    subgraph 后端
        B -->|HTTP| C[Express API Gateway]
        C --> D[Auth Middleware]
        D --> E[User Service]
        D --> F[Order Service]
        E --> G[(PostgreSQL)]
        F --> G
        F --> H[Redis Cache]
        F -->|async| I[Kafka]
        I --> J[Notification Worker]
    end

    subgraph 外部
        J --> K[Email Service]
        F --> L[Payment Gateway]
    end
```

**规则**：
- 节点使用实际模块名或目录名，不用抽象概念
- 箭头标注协议或数据流向（HTTP/gRPC/async/SQL）
- 用 `subgraph` 分组前端/后端/外部/数据层
- 如果系统较简单，用 `graph TD`；如果调用链较长，用 `graph LR`

---

## 代码阅读路径表格模板

| 路径 | 目标 | 阅读顺序 | 预计时间 |
|------|------|----------|----------|
| 快速通道 | 理解项目做什么 | `src/index.ts` → `src/routes/` → `src/services/` → `src/models/` | 30 分钟 |
| 全栈通道 | 理解完整技术栈 | `package.json` → `src/index.ts` → `src/api/` → `src/services/` → `src/db/` → `docker-compose.yml` | 2 小时 |
| 深度通道 | 理解架构决策 | 上述全部 → `src/middleware/` → `src/utils/` → `tests/` → `.github/workflows/` | 半天 |

每个文件后附一句话说明"读这个是为了理解什么"。

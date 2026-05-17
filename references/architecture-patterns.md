# 架构分析模式与常见陷阱

用于指导生成「架构详解」文档时的分析深度与视角。不是模板，是**思维框架**。

---

## 一、常见架构模式识别

扫描代码时，优先识别以下模式（命中即标注，未命中不强套）：

### 分层架构（Layered）
- **特征**：`controller/` → `service/` → `repository/` → `model/`，或 `routes/` → `handlers/` → `db/`
- **关注点**：层间依赖是否单向、是否有跨层调用（如 Controller 直接操作数据库）
- **典型文件**：Express/Koa 的 `routes/*.ts`、Spring 的 `*Controller.java`

### 事件驱动架构（Event-Driven）
- **特征**：`events/`、`emitters/`、`handlers/`、消息队列（Kafka/RabbitMQ/NATS）消费者
- **关注点**：事件是否幂等、是否有死信队列、事件版本兼容性
- **典型文件**：`event-bus.ts`、`consumer.go`、`@EventListener` 注解

### 微服务 / 模块化单体
- **特征**：多个 `package.json`（monorepo）、`services/` 目录、Docker Compose 多服务编排
- **关注点**：服务间通信方式（REST/gRPC/消息）、数据是否共享、部署是否独立
- **典型文件**：`docker-compose.yml` 中多个 service、`pnpm-workspace.yaml`

### Serverless / FaaS
- **特征**：`functions/`、`handlers/`、`serverless.yml`、Vercel/Netlify/Lambda 配置
- **关注点**：冷启动、函数粒度、共享状态存储
- **典型文件**：`serverless.yml`、`api/*.ts`（Next.js API routes）

### 前端架构（SPA/SSR/SSG）
- **特征**：`pages/` 或 `app/` 目录、路由配置、状态管理文件
- **关注点**：路由策略、状态管理方案、数据获取模式（CSR/SSR/SSG/ISR）
- **典型文件**：`next.config.js`、`nuxt.config.ts`、`router.ts`

---

## 二、分析维度清单

对每个识别出的模块/层，从以下维度分析（能从代码推断的写，推断不了的标注"代码未体现"）：

| 维度 | 问题 | 证据来源 |
|------|------|----------|
| 职责边界 | 做什么？不做什么？ | 导出的函数/类、注释、文件名 |
| 依赖方向 | 被谁依赖？依赖谁？ | import/from 语句 |
| 数据契约 | 输入输出的类型/格式 | TypeScript interface、Proto、JSON Schema |
| 错误处理 | 异常如何传播？有无兜底？ | try-catch、error middleware、onError |
| 可测试性 | 是否容易写单元测试？ | 依赖注入、纯函数比例、mock 难度 |
| 配置方式 | 硬编码 vs 环境变量 vs 配置文件 | `.env`、`config/`、常量文件 |

---

## 三、常见陷阱（生成文档时务必避免）

### 陷阱 1：只看目录名猜架构
- **错误**：看到 `controllers/` 就写"采用 MVC 架构"
- **正确**：读 1～2 个 controller 文件，确认实际的调用链和数据流

### 陷阱 2：忽略"胶水代码"
- **现象**：大量逻辑散落在路由文件、中间件、配置文件中
- **正确**：这些往往是理解系统行为的关键，必须覆盖

### 陷阱 3：过度推断设计意图
- **错误**：从代码结构推断"团队选择了 XX 模式是因为 YY"
- **正确**：只描述"代码呈现了什么结构"，推断时用"可能"或"推测"限定

### 陷阱 4：忽略非功能性约束
- **遗漏**：并发处理、超时配置、重试策略、限流、缓存
- **正确**：扫描中间件、配置文件、环境变量，提取这些关注点

### 陷阱 5：把 devDependencies 当核心依赖
- **错误**：把 ESLint、Prettier、Jest 列为核心技术栈
- **正确**：核心依赖 = 运行时直接 import 的包；devDependencies 单独归类为"工具链"

### 陷阱 6：Mermaid 图过于抽象
- **错误**：节点写"业务层"、"数据层"这种抽象词
- **正确**：节点写实际模块名（如 `UserService`、`OrderRepository`），箭头标注调用关系

---

## 四、新人视角检查

生成文档后，用以下问题自检（新人会问的）：

1. "我 clone 下来之后第一步干什么？" → 快速上手的「5 分钟跑起来」能回答
2. "这个项目整体长什么样？" → 架构全景图能回答
3. "我要改一个功能，应该改哪个文件？" → 核心模块分析 + 阅读路径能回答
4. "为什么这样设计而不是那样？" → 设计决策表能回答
5. "有哪些坑我可能会踩？" → 常见坑点 FAQ 能回答
6. "测试怎么跑？怎么确认我没改坏？" → 开发流程速查 + 测试架构能回答

如果上述任何一个问题的答案是"文档里没提到"，则文档需要补充。

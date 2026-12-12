# Railway 基础设施配置

[English](railway-iac.md) · [服务架构](memory-architecture.zh-CN.md)

`.railway/railway.ts` 中的命名配置负责 H-1B 服务及现有 `/app/data_cache` 缓存卷。它声明单副本、Dockerfile、健康检查、失败后的重启次数和休眠设置。环境变量继续在 Railway 管理。简历应用使用自己的配置。

准备 Node 22 或更新版本，并使用 Railway CLI 连接目标项目、环境与服务。修改配置进入部署分支后，先查看计划，再应用审核通过的配置。

```sh
npm ci --prefix .railway
railway link
railway config plan
railway config apply
```

提交代码不会自动应用 IaC。迁移时请核对计划中的卷变更，保持现有挂载。若使用其他 Railway 项目，请先调整文件里的项目、源仓库、服务、卷和区域。Windows 如果找不到 CLI 本机程序，可按[英文指南](railway-iac.md)配置 `_`。

部署后检查 `/health`，然后运行一次代表性的 MCP 查询。缓存预热期间健康端点可能显示 `degraded`。

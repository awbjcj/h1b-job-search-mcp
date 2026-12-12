# H-1B 服务运行架构

[English](memory-architecture.md) · [中文使用指南](../USAGE_GUIDE.zh-CN.md)

![H-1B 服务的工具请求、磁盘查询和后台索引路径](diagrams/service-architecture.zh-CN.svg)

[打开架构大图](diagrams/service-architecture.zh-CN.html)。

## 查询与导入

`src/server.py` 接收工具调用、选择披露期、从美国劳工部下载文件并管理最近六个财季的滚动缓存。每个索引对应一份财年累计快照。查询通过 `src/disclosure_store.py` 在 SQLite 中执行筛选、雇主分组和工资统计。服务保留数据库路径与元数据，每次查询后关闭连接。

可用的 `.sqlite` 索引会直接打开。索引不存在时，服务可以迁移已有的受信任 `.pkl`，或下载并流式读入新的 `.xlsx`。子进程每批写入 1,000 行，验证后将临时数据库原子替换为正式文件。迁移失败时保留旧缓存，加载失败时保留先前可用的查询索引。

SQLite 连接目标页缓存为 8 MiB，禁用内存映射，临时排序文件存到缓存卷。Linux 上，文件连续 30 分钟无查询后，服务会尝试释放该文件的干净操作系统缓存页。后台每 30 秒检查一次，有查询仍在读文件时会跳过。数据库文件仍保留在卷上。进程内存、SQLite 临时分配和内核缓存仍随工作负载变化。

## Railway 部署

部署配置来自 `.railway/railway.ts`。它管理单副本服务与 `/app/data_cache` 缓存卷，使用 `Dockerfile` 构建。环境变量仍在 Railway 中管理。`/health` 在数据尚未加载时返回 HTTP 200 与 `degraded`，可以再调用 MCP 工具检查数据是否就绪。

修改基础设施配置后，应在目标环境中先查看 `railway config plan`，再应用审核通过的配置。运行时可以用 `H1B_DATA_CACHE_DIR` 指定缓存路径。迁移旧数据时，需要为旧 pickle、新索引和正在构建的临时索引预留磁盘空间。[Railway 操作细节](railway-iac.zh-CN.md)

历史测量的样本大小、冷暖缓存条件和前后对比见[英文验证记录](memory-architecture.md#production-evidence-and-verification)。

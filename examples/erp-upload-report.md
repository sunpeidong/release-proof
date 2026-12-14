# 采购入库附件验收（虚构示例）

| 检查项 | 状态 | 目标范围 | 证据 |
| --- | --- | --- | --- |
| 正式环境运行候选版本 | 通过 | environment=production, revision=demo-17 | 2026-12-14T09:04:00+08:00 — 部署记录 demo-deploy-17 与运行版本标识一致。 |
| 采购角色可打开附件区 | 通过 | environment=production, revision=demo-17, surface=web, role=purchasing | 2026-12-14T09:06:00+08:00 — 浏览器记录 demo-ui-01 显示采购角色打开入库详情并看到附件区。 |
| 上传、保存并重新打开附件 | 待验证 | environment=production, revision=demo-17, surface=web, role=purchasing | 要求的范围和时间窗口内缺少对应证据。 |
| 移动端主管收到审批 | 受阻 | environment=production, revision=demo-17, surface=physical-device, role=supervisor | 2026-12-14T09:18:00+08:00 — 验收时无法使用主管的移动设备，需要用授权测试记录验证收件。 |

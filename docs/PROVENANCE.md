# 来源说明

这个仓库是一个整理后的技能合集，不再保留“本地备份仓库”的叙事，但当前内容依然分为几个明确来源桶。

## 来源桶

### `skills/custom`

整理前位于仓库根目录的自有技能，现已统一迁移到 `skills/custom/`：

- `agent-evaluation`
- `api-documenter`
- `create-pr`
- `docs-architect`
- `frontend-developer`
- `json-to-llm-context`
- `requesting-code-review`
- `safe-command-guard`
- `skill-seekers`

### `skills/agents`

整理前来自本地 `~/.agents/skills` 导出的技能集合。

### `skills/claude`

整理前来自本地 `~/.claude/skills` 导出的技能集合。

### `extras/mcp-configs`

来自本地插件缓存导出的 MCP 配置样例，保留为附加资源，不参与默认安装。

## 当前整理原则

- 保留来源分层，避免把不同来源的同名技能直接混成一个目录。
- 删除仅对本机有效的绝对路径软链接。
- 通过 `scripts/build_catalog.py` 统一生成目录和清单。

## 对外发布前仍需人工确认

以下事项我没有替你做法律或平台层面的最终确认，公开仓库前应补齐：

1. 每个来源桶的原始仓库或作者信息。
2. 每个技能是否允许再分发、修改和二次发布。
3. 仓库根 `LICENSE` 是否覆盖全部内容，还是仅覆盖你新增的整理脚本和文档。
4. `extras/mcp-configs` 是否适合公开附带。

如果准备正式对外发布，建议额外补一个 `THIRD_PARTY_NOTICES.md`，逐项记录来源、许可证、是否修改过。

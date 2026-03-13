# 安装说明

`imeanai-skills` 现在按来源分层管理，默认安装路径如下：

- `skills/claude` -> `~/.claude/skills`
- `skills/agents` -> `~/.agents/skills`
- `skills/custom` -> `~/.agents/skills`

如果你的本地目录不同，可以通过环境变量覆盖：

```bash
CLAUDE_DIR=/custom/claude/skills \
AGENTS_DIR=/custom/agents/skills \
CUSTOM_DIR=/custom/custom/skills \
./scripts/install.sh --all
```

## 常用命令

安装全部技能：

```bash
./scripts/install.sh --all
```

仅安装 `claude` 桶：

```bash
./scripts/install.sh --claude
```

仅安装 `agents` 和 `custom`：

```bash
./scripts/install.sh --agents --custom
```

只查看将要执行的复制动作：

```bash
./scripts/install.sh --all --dry-run
```

## 安装前建议

1. 先运行 `python3 scripts/build_catalog.py`，确保 `docs/CATALOG.md` 和 `manifests/skills.json` 最新。
2. 运行 `python3 scripts/validate_skills.py`，先修结构问题再安装。
3. 对第三方来源技能，先阅读 [PROVENANCE.md](PROVENANCE.md)。

## 安装行为

- 安装脚本只复制包含 `SKILL.md` 的目录。
- `extras/` 下的内容不会被安装。
- 默认不会删除目标目录里现有的其他技能。
- 同名目标目录会被覆盖更新。

## 手动安装

如果你不想使用脚本，也可以手动复制：

```bash
cp -R skills/claude/<skill-name> ~/.claude/skills/
cp -R skills/agents/<skill-name> ~/.agents/skills/
cp -R skills/custom/<skill-name> ~/.agents/skills/
```

## 重新生成目录

每次新增、移动或修改技能后，运行：

```bash
python3 scripts/build_catalog.py
python3 scripts/validate_skills.py
```

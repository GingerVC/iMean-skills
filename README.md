# imeanai-skills

面向技能型开发助手工作流的整理仓库，按来源分层保存技能，并提供统一的安装、校验和目录生成脚本。

## 当前快照

- 唯一技能目录名: `158`
- 打包技能条目: `161`
- 来源分层:
  - `skills/custom`: 自有和整理后的定制技能
  - `skills/agents`: 来自 `~/.agents/skills` 的技能集
  - `skills/claude`: 来自 `~/.claude/skills` 的技能集
- 附加资源:
  - `extras/mcp-configs`: 单独保留的 MCP 配置样例，不参与默认安装

## 仓库结构

```text
imeanai-skills/
├── docs/
│   ├── CATALOG.md
│   ├── CONTRIBUTING.md
│   ├── INSTALL.md
│   ├── PROVENANCE.md
│   └── plans/
├── extras/
│   └── mcp-configs/
├── manifests/
│   └── skills.json
├── scripts/
│   ├── build_catalog.py
│   ├── install.sh
│   └── validate_skills.py
├── skills/
│   ├── agents/
│   ├── claude/
│   └── custom/
├── LICENSE
└── README.md
```

## 快速开始

```bash
git clone https://github.com/imeanai/imeanai-skills.git
cd imeanai-skills

python3 scripts/build_catalog.py
python3 scripts/validate_skills.py
./scripts/install.sh --all --dry-run
```

安装说明见 [docs/INSTALL.md](docs/INSTALL.md)，技能目录见 [docs/CATALOG.md](docs/CATALOG.md)，来源说明见 [docs/PROVENANCE.md](docs/PROVENANCE.md)。

## 发布建议

- 先运行 `python3 scripts/build_catalog.py` 重新生成清单。
- 再运行 `python3 scripts/validate_skills.py --strict` 做发布前校验。
- 对外发布前，按 [docs/PROVENANCE.md](docs/PROVENANCE.md) 补全来源、许可证和再分发确认。

## 维护原则

- 保留原始来源分层，不混放不同来源的同名技能。
- 用脚本生成 catalog 和 manifest，不手写总数。
- 不把本地绝对路径软链接和临时备份说明带进公开仓库。
- 非技能资源单独放在 `extras/`，避免污染安装路径。

# 贡献指南

这个仓库重点是“整理、归档、可安装、可追溯”，不是把所有技能正文混成一套。

## 提交前要求

1. 新技能必须放在正确来源桶下：
   - `skills/custom`
   - `skills/agents`
   - `skills/claude`
2. 每个技能目录必须包含 `SKILL.md`。
3. 技能需要有可解析的 frontmatter，至少包含：
   - `name`
   - `description`
4. 如果技能包含脚本、参考文档或资源文件，和 `SKILL.md` 放在同目录层级内。
5. 不要提交本机绝对路径软链接。

## 推荐流程

```bash
python3 scripts/build_catalog.py
python3 scripts/validate_skills.py --strict
```

## 目录规范

- 同名技能允许存在于不同来源桶中，但不要跨桶混合内容。
- 非技能资源放到 `extras/`。
- 仓库说明放到 `docs/`。
- 生成产物统一放到 `manifests/` 和 `docs/CATALOG.md`。

## 发布前检查

- 核对 [PROVENANCE.md](PROVENANCE.md) 中的来源和许可证信息。
- 确认没有把临时备份文件、本地缓存和私有配置一起发布。
- 用 `git diff --stat` 检查这次变更是否只包含预期内容。

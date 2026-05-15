# Finance Skills Marketplace

金融交易类 AI 编程技能合集，兼容 **Claude Code**、**OpenClaw**、**Hermes** 等主流 AI Agent。

## 一键安装

### Claude Code

```bash
git clone https://github.com/LisonEvf/finance-skills.git
cd finance-skills
python scripts/install.py claude-code
```

安装脚本会自动将 marketplace 和插件写入 `~/.claude/settings.json`。

也可以手动配置 `~/.claude/settings.json`：

```json
{
  "extraKnownMarketplaces": {
    "finance-skills": {
      "source": { "source": "github", "repo": "LisonEvf/finance-skills" }
    }
  },
  "enabledPlugins": {
    "finance-trading@finance-skills": true
  }
}
```

配置完成后重启 Claude Code 或执行 `/doctor` 重载。

### Hermes

```bash
git clone https://github.com/LisonEvf/finance-skills.git
cd finance-skills
python scripts/install.py hermes
```

安装脚本会自动将 skills 路径写入 `~/.hermes/config.yaml`。

也可以手动配置 `~/.hermes/config.yaml`：

```yaml
skills:
  external_dirs:
    - /path/to/finance-skills/skills
```

配置完成后所有 13 个技能自动注册为 Hermes 的 `/skill-name` 斜杠命令。

### OpenClaw

```bash
git clone https://github.com/LisonEvf/finance-skills.git
cd finance-skills
python scripts/install.py openclaw
```

安装脚本会自动将 skills 路径写入 `~/.openclaw/config.yaml`。

也可以手动配置 `~/.openclaw/config.yaml`：

```yaml
skills:
  entries:
    - path: /path/to/finance-skills/skills/trading
    - path: /path/to/finance-skills/skills/data
    - path: /path/to/finance-skills/skills/analysis
    - path: /path/to/finance-skills/skills/development
```

### 其他 Agent

本项目的 skill 文件遵循 `SKILL.md` 标准格式（YAML frontmatter + Markdown），任何支持该格式的 Agent 均可直接使用。将 `skills/` 目录下的对应子目录复制到 Agent 的 skills 目录即可。

平台适配文档见：[Claude Code](platform/claude-code/)、[OpenClaw](platform/openclaw/)、[Hermes](platform/hermes/)。

## 已有技能（13 个）

| 领域 | 技能 | 说明 |
|------|------|------|
| 系统 | query-skills | 按关键词或领域搜索可用技能 |
| 交易 | market-data | 从 TDX 获取实时和历史 K 线数据 |
| 交易 | backtest-strategy | 策略回测：夏普比率、最大回撤、胜率 |
| 交易 | technical-analysis | 计算 MACD、RSI、布林带、均线等技术指标 |
| 交易 | strategy-development | 设计并实现新的交易策略 |
| 交易 | portfolio-risk | 风险评估：VaR、持仓管理、相关性分析 |
| 交易 | gelan-trinity-trading | 格兰书院三位一体交易系统（均线+结构+级别） |
| 交易 | yeren-trading-system | 野人交易系统（情绪周期+龙头+波段） |
| 数据 | data-cleaning | 金融数据清洗、缺失值处理、复权调整 |
| 分析 | report-generation | 生成结构化交易绩效报告 |
| 分析 | visualization | 绘制 K 线图、权益曲线、热力图 |
| 开发 | code-review-finance | 审查金融代码中的前视偏差、过拟合等问题 |
| 开发 | doc-generation | 为交易策略生成文档、API 参考、README |

## LLM 如何发现技能

1. LLM 读取 `skills/_index/skills.json`（机器可读索引）
2. 每个技能条目包含 `name`、`description`、`trigger_phrases`、`domain`
3. LLM 将用户请求与描述和触发词进行匹配
4. 匹配到的技能 `SKILL.md` 提供详细执行指令

### 命令行查询

```bash
# 按关键词搜索
python skills/_query/scripts/query_skills.py --keyword "回测"

# 列出所有技能（JSON 格式）
python skills/_query/scripts/query_skills.py --list-all --json

# 按领域过滤
python skills/_query/scripts/query_skills.py --domain trading
```

## 仓库结构

```
.claude-plugin/marketplace.json   # Claude Code marketplace 清单
skills/
  _index/skills.json              # 机器可读技能索引
  _query/query-skills/            # 技能发现元技能
  _templates/new-skill/           # 新技能模板
  trading/                        # 交易策略和市场数据
  data/                           # 数据管理
  analysis/                       # 报告和可视化
  development/                    # 代码审查和文档
scripts/
  generate-index.py               # 从 SKILL.md 重新生成 skills.json
  validate-skills.py              # 校验所有技能的格式正确性
  install.py                      # 多平台自动安装脚本
platform/                         # 各平台集成文档
```

## 添加新技能

1. 创建 `skills/<领域>/<技能名>/SKILL.md`，包含 YAML frontmatter
2. 将技能路径添加到 `.claude-plugin/marketplace.json`
3. 运行 `python scripts/generate-index.py` 更新索引
4. 运行 `python scripts/validate-skills.py` 校验

## License

MIT — 详见 [LICENSE](LICENSE)。

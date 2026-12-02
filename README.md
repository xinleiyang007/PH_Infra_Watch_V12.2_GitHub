# PH Infra Watch V12.2 — deployable beta

## GitHub 上架（全新仓库）
1. 解压 ZIP，在 GitHub 创建 Public 仓库 `ph-infra-watch-v12-2`，分支 main。
2. 上传解压后的全部文件及目录（包括隐藏目录 `.github/workflows/publish.yml`）。不要上传 ZIP 本身。推荐 Git CLI：
   ```sh
   git init -b main
   git add .
   git commit -m "PH Infra Watch V12.2"
   git remote add origin https://github.com/YOUR_USERNAME/ph-infra-watch-v12-2.git
   git push -u origin main
   ```
3. Settings > Pages > Build and deployment > Source 选择 GitHub Actions。Settings > Actions > General 确保允许 Actions 运行，仓库策略允许工作流写入 contents。
4. Actions > Collect and publish > Run workflow。检查采集、提交与 Pages 部署步骤。访问 Pages 提供的实际 URL。
5. UTC 00:17 / 08:17 / 16:17，对应菲律宾 08:17 / 16:17 / 次日00:17；GitHub 调度可能延迟，公共仓库长期无活动可能暂停定时运行。

## 本地预览
在根目录运行 `python -m http.server 8000`，浏览器打开 http://localhost:8000。直接双击 HTML 可能因为浏览器限制无法读取 JSON。Python 3.10+，无需额外依赖或 API key。

## 数据与边界
- 原样保留找回的 `data/projects.json`（266 项历史项目；历史来源及地理说明保留，前端无地图）。未经本轮独立核验，不代表当前招标。
- `data/companies.json` 是由原始项目明确的 owner/investors/contractors/subcontractors 字段生成的历史主体名称索引。不是原有237家企业数据库，不是独立核验的企业名录，不合并未经确认的别名。DOE 持约方不自动认定为投资方或EPC。原有企业库与新闻历史未找回。
- 26 个 Google News RSS 查询为本轮新配置，并非恢复的26组直连源。无 DOE/PhilGEPS/PCAB 等专用接口、无正文提取、无AI自动翻译或证据交叉核验；查询可能漏采，RSS摘要和阶段均未经核实。中英文切换仅界面与固定标签，原始新闻保留原语言。
- 角色推荐基于行业和阶段词规则，不是已验证商机。角色选择仅浏览偏好，无登录。企业索引优先展示潜在合作对象；制造商、材料供应商、顾问、运维等角色缺少独立名录数据。不能称为全部角色数据已配置。
- 每次采集回看30天（覆盖72小时窗口，但RSS返回数量有限，不能保证补齐）。增量保留历史RSS条目，按标题及发布者去重；同一项目多篇报道仍可能重复。RSS采集不改写历史项目。伙伴索引每次运行重新生成增量关系（暂未实现每周外网企业更新）。失败状态写入JSON；全部失败时工作流发布状态后标记失败。无实际网络运行验收。
- CSV 可用 Excel 打开；无 XLSX 导出。静态网站不包含 CRM、地图或独立项目页。

## 检查
`python -m unittest discover -s tests -v`；`python scripts/collect.py --days 30`（联网）；`python scripts/partners.py`。配置位于 config/sources.json。首次运行前新闻为空，不使用假新闻填充。数据导出包含筛选结果。

## 后续生产验收
逐源测试 RSS覆盖、直连官方准证与招标数据库、正文提取合规性、原文有效率、跨源项目去重、企业多角色证据核验、历史新闻与原237家企业恢复、新闻双语翻译、实际采购窗口识别、每周企业库外网刷新、GitHub Actions和移动端真实验收。

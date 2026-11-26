# 计划 KW48–49（2026-11-24 整理，尚未开始执行；Yu 的额度周四 26.11. 恢复）

依据：24.11. 会议录音（34:15 Yannick：“ERP 那套无所谓，我只需要 JSON……下周五把 JSON 做完，示例数据要够，并按你们的数据块组织”）以及 Yu 在 24.11. 晚上的说明。

> **26.11. 更新**：交付包 v1 已做好（`uebergabe/Datenerhebung_Uebergabe_v1/`）。核心块：公司、变体、客户、成本；其余为可选块。交付提前到今天。周五教授 Zoom 汇报的准备见 `FREITAG_2026-11-27_CN.md`，今天要发的消息也在那里（第 7 节，替换本文件第 7、8 节）。

## 0. 一页总览（24.11. 晚补充）

### Yannick 的理解偏差
- Yannick 会上说“只要 JSON，把战略那两样去掉就行”。他心里想的多半是**原型演示里那个小 JSON**，也就是 14 个测试变体的平表。
- 实际上我们给他们介绍的 ERP 数据块是**完整数据包**，有 10 块。那张平表只是其中的 `varianten` 一块。
- 所以周五交付时要讲清楚：**交的是完整数据包，平表只是其中一块；哪些块用、哪些不用，由他们告诉我们。**
- 会上可以说（德语）：*„Die kleine JSON aus der Prototyp-Demo ist nur der Block ‚Varianten‘. Das komplette Datenpaket hat alle ERP-Blöcke. Sagt uns einfach, welche Blöcke ihr braucht.“*

### 测试值怎么来
- 不手填。用脚本（`testdaten.py` 扩展）从 14 个测试变体**自动生成**各块的示例行，固定随机种子，标记 `SYNTHETIC`。
- 每块几行，但互相对得上（例如物料清单里的变体编号都能在变体表里找到）。

### 检查程序
- 我们只写一份 Python 检查程序 `pruefe_json.py`。它能在终端用，也能被别的 Python 代码调用。
- 会上说的“用 Python 调我们的 Python 文件”，**前提是网站有 Python 后台**。如果网站只有前端，就要用第 5 节的三种办法之一，倾向于做小服务器（API）。
- 先等 Lukas 的代码，看清楚再定。周五先交 Python 版。

### 周五交付清单（Drive 文件夹 `Datenerhebung_Uebergabe_v1`）
- [ ] `datenpaket_beispiel.json`：10 块全有，测试值
- [ ] `datenpaket_v1.schema.json`：数据约定
- [ ] `pruefe_json.py`：检查程序，`datenpaket_beispiel.json` 检查必须通过
- [ ] `LIESMICH.pdf`：一页德语说明
- [ ] 群消息（第 8 节）
- [ ] 会上讲清 Yannick 的误会（上面那句），再问第 6 节的问题

### 文档地图（都在仓库 `docs/` 里）
| 文件 | 干什么用 |
| --- | --- |
| `PLAN_KW48-49_CN.md`（本文件） | 这两周做什么、交什么、怎么说、时间表、论文提纲 |
| `PROTOKOLL_2026-11-24_CN.md` | 24.11. 会议记录和要点 |
| `PROTOKOLL_2026-11-13_CN.md` | 13.11. 会议记录 |
| `PROJEKTSTAND.md` | 德语总进度：已定 / 建议 / 待定（同步到 claude.ai 项目） |
| `AUSFUEHREN_CN.md` | 怎么跑生成器和测试（PowerShell 命令） |
| `NAECHSTE_SCHRITTE_CN.md` | 早期的下一步清单（以本文件为准） |

### 进度
- 已完成：字段表、Schema v0.2、Excel 模板、转换器、检查规则、14 个测试变体、70 个测试、20.11. 演讲。
- 进行中：无（等 26.11. 额度）。
- 下一步：26.11. 开始做 v1 和交付包。

## 1. 已经定下的

- 实现组按我们的 ERP 数据块方案来做，实现时发现不需要的再来找我们商量。
- 交付物是 JSON，CSV 只作附带输出。
- 网页上让用户选的东西不放进 JSON。因此**战略画像（Strategieprofile）从数据里去掉**，公司画像里的 `Strategie`、`Fertigungsart` 也去掉。
- 一致性检查：用户上传 JSON 后点按钮，调用**我们写的 Python 检查程序**。
- 去掉 Must_Have 和 Bemerkung（13.11. 已定，v0.2 已改）。

## 2. 整体流程

```
Jonas 填 Excel（变体 + 业务数字 + 假设）
      │
      ▼
① 流水线（我们本地，一条命令）
   Excel → 检查 → 生成 ERP 数据块 → datenpaket.json + 检查报告
      │
      ▼
② 交付到 Drive：datenpaket.json + Schema + 检查程序 + 说明
      │
      ▼
③ 实现组的网站：用户上传 datenpaket.json
      │  点“一致性检查”按钮
      ▼
④ 网站后台调用我们的检查程序 → 返回“通过/不通过 + 错误清单”
      │  通过
      ▼
⑤ 网站把数据 + 用户在界面上的选择拼成 Prompt → KI → 结果
```

我们负责 ①②④，实现组负责 ③⑤。

## 3. 现在的程序能不能直接用

- **检查规则本身能用**（`generator/pruefen.py`：类型、必填、取值范围、编号重复、营收是否对得上等）。
- **还缺一个入口**：现在的程序只能读 Excel，或者在代码里传进一个列表。还不能“给它一个 JSON 文件，它告诉你行不行”。
- 要补一个小文件 `pruefe_json.py`，两种用法：
  - 终端：`python pruefe_json.py datenpaket.json`，输出通过或者错误清单，退出码 0/1（和平时跑测试一样，一行命令）。
  - 代码里：`from pruefe_json import pruefe; ergebnis = pruefe("datenpaket.json")`，返回 `{"ok": ..., "fehler": [...], "hinweise": [...]}`。

## 4. 网页按钮怎么调用我们的 Python（取决于网站用什么做的）

| 网站的做法 | 怎么接 | 我们要做的 |
| --- | --- | --- |
| 后台是 Python（Flask、FastAPI 等） | 后台直接 `import` 我们的函数 | 只交 `pruefe_json.py` |
| 只有网页、没有后台（纯 HTML/JavaScript） | 浏览器不能直接运行 Python，需要一个小服务器：网页把 JSON 发到 `/pruefen`，服务器用我们的程序检查后把结果发回网页 | 做一个小的网络服务（这就是会上说的 API） |

先问清楚 Lukas 的网站是哪一种，再决定做不做 API。

## 5. 两次交付的区别（更正）

之前说“这周交现有的测试 JSON”不对。现有的 `varianten.json` 只是一张变体平表，是早期原型时代的东西，只相当于完整数据包里的一小块。实现组如果按它写代码，下周就要重写。

所以**这周交的也必须是完整的 ERP 数据包结构**，和 12 月 4 日的正式版结构完全一样：

```
datenpaket.json
├── meta                 版本、SYNTHETIC 标记、生成日期
├── unternehmen          公司画像（去掉 Strategie、Fertigungsart）
├── varianten            变体表（就是以前那张平表）
├── stueckliste          物料清单
├── arbeitsplan          工艺路线
├── auftraege            订单
├── kosten               成本
├── kunden               客户
├── kundenanforderungen  客户需求
└── wettbewerb           竞品
（strategieprofil 去掉，改在网页上选）
```

| | 这周五（27.11.） | 12 月 4 日 |
| --- | --- | --- |
| 文件 | `datenpaket.json` | `datenpaket.json` |
| 结构 | 上面这 10 块，全部都有 | 完全一样 |
| 每块里的数据 | 测试值：14 个测试变体，每块填几行能对上的示例（比如每个变体 3–4 行物料清单） | 正式值：Jonas 的 15 个 Rajapack 变体、补全的业务数字、脚本按假设生成的各块数据，行数更多 |
| 能不能用来写代码 | 能，字段、类型、嵌套和正式版一样 | 直接替换文件即可 |

唯一的区别是**里面的数值**，就像同一张表格先填示例、后填真实数据。
如果实现组周五后提出某块不要或要加字段，我们把版本号升一级（v1 → v1.1）并通知他们，不偷偷改。

### 这周交付的内容（Drive 里新建文件夹 `Datenerhebung_Uebergabe_v1`）

| 文件 | 作用 |
| --- | --- |
| `datenpaket_beispiel.json` | 完整结构、测试值的数据包 |
| `datenpaket_v1.schema.json` | 数据约定：字段、类型、允许值 |
| `pruefe_json.py` | 网页“一致性检查”按钮用的检查程序 |
| `LIESMICH.pdf` | 一页德语说明：每块是什么、怎么检查、4 号会换成正式数据 |

### 如果网站是纯前端（没有 Python 后台）

不至于完蛋，有三个办法，等看了 Lukas 的代码再选：
1. **前端直接用 Schema 检查**：Schema 是通用格式，JavaScript 有现成的库（如 Ajv）能直接读我们的 `datenpaket_v1.schema.json` 做检查，不需要 Python。缺点是营收对不对得上这类额外规则不会检查。
2. **浏览器里跑 Python**（Pyodide）：不用服务器，但加载慢，不推荐。
3. **小服务器（API）**：网页把 JSON 发给服务器，服务器用我们的 Python 检查后返回结果。

另外，网站要调用 KI，一般也需要一个后台来保存 API 密钥（密钥不能放在纯前端里）。所以他们大概率总要有个后台，到时检查程序可以挂在同一个后台上。这件事等正式版做完再说。

## 6. 交付时顺便问实现组的问题

| # | 中文 | 德语（可直接问） |
| --- | --- | --- |
| 1 | 一个大 JSON 文件可以吗，还是每块一个文件？ | Passt euch eine große JSON-Datei, oder lieber eine Datei pro Datenblock? |
| 2 | 这 10 块里，你们真正要用哪几块？ | Welche der Datenblöcke braucht ihr wirklich? |
| 3 | 网站有没有后台？是不是 Python？ | Hat die Website ein Backend? Ist das Python? |
| 4 | 检查程序直接调用函数，还是要我们做接口（API）？ | Ruft ihr unsere Prüfung direkt als Funktion auf, oder braucht ihr eine API? |
| 5 | Lukas 的网站代码什么时候放到 Drive 或 Git？ | Wann kommt der Website-Code in den Drive oder ins Git? |
| 6 | David 的纸箱专属页面需不需要额外字段？ | Braucht Davids Kartonagen-Seite zusätzliche Felder in den Daten? |

## 7. 给 Jonas 的任务和消息

任务：
- 给 15 个 Rajapack 变体补：年销量、价格、利润率、换型成本指数、状态、客户数、最大客户占比。
- 每个数字写一句假设和理由（论文要用）。
- 目录价是经销商零售价，换算成出厂价，写明方法（比如出厂价 = 目录价的 x %）。
- 加 2–3 个特殊情况：一个退市、一个未来产品、一个只卖给单一大客户的特殊尺寸。
- 截止：12 月 1 日（周二）。

消息（周四发）：

> Hi Jonas, kurzes Update vom Meeting am Dienstag: Die Umsetzung nimmt unsere Datenblöcke als Grundlage. Bis Freitag 04.12. sollen wir die fertige JSON mit den Kartonagen-Daten liefern.
> Dafür bräuchte ich von dir bis Dienstag 01.12. deine Excel-Tabelle mit den 15 RAJA-Varianten, ergänzt um: Absatz pro Jahr, Preis, Marge, Rüstkosten-Index, Status, Anzahl Kunden und Anteil des größten Kunden.
> Wichtig: Schreib bitte zu jeder Zahl kurz auf, wie du darauf kommst. Die Katalogpreise sind Händlerpreise, für unseren Hersteller brauchen wir einen Herstellerpreis, z. B. x % vom Katalogpreis.
> Und bitte 2–3 Sonderfälle einbauen: eine Variante im Auslauf, eine Zukunftsvariante und eine Sondergröße nur für einen Großkunden.
> Ich schicke dir am Donnerstag die neue Vorlage (v1). Den Rest (Stückliste, Kosten usw.) erzeugt mein Skript aus deinen Angaben.

中文意思：实现组用我们的数据块；4 号要交纸箱正式数据；请他 12 月 1 日前补全 15 个变体的销量、价格、利润、换型指数、状态、客户数、最大客户占比；每个数字写理由；目录价要换算成出厂价；加 2–3 个特殊情况；周四发新模板 v1；物料清单、成本等由脚本生成。

## 8. 群消息（周五 27.11. 上午，传完 Drive 后发）

> Hi zusammen, für den Start der Umsetzung liegt im Drive der Ordner „Datenerhebung_Uebergabe_v1“:
> – datenpaket_beispiel.json: ein komplettes Beispiel mit allen Datenblöcken (Unternehmen, Varianten, Stückliste, Arbeitsplan, Aufträge, Kosten, Kunden, Kundenanforderungen, Wettbewerb). Die Werte sind noch Testwerte, die Struktur ist die endgültige.
> – datenpaket_v1.schema.json: welche Felder es gibt und welche Werte erlaubt sind.
> – pruefe_json.py: unsere Prüfung für den Button „Konsistenz prüfen“.
> – LIESMICH.pdf: kurze Erklärung.
> Die Strategieprofile sind nicht mehr in den Daten, weil man sie in der Oberfläche auswählt.
> Am 04.12. kommt dieselbe Datei mit den echten Kartonagen-Daten. An der Struktur ändert sich nichts, außer ihr sagt uns, dass etwas fehlt oder überflüssig ist. Ein paar Fragen dazu würde ich gern am Freitag kurz besprechen.

中文意思：Drive 里放了交付文件夹：完整示例数据包（所有数据块，数值是测试值，结构是最终的）、Schema、给“一致性检查”按钮用的检查程序、一页说明；战略画像不在数据里了，改在界面上选；4 号同一个文件换成纸箱正式数据，结构不变，除非他们提出要改；周五会上再问几个问题。

## 8a. 时间安排（额度周四恢复，按此调整）

| 时间 | 做什么 | 谁 |
| --- | --- | --- |
| 24.–25.11. | 不开发。读计划；有空看看 Lukas 的网站 | Yu |
| **26.11.（周四）** | 数据包结构改成 v1（去掉战略画像等）；用测试数据生成完整的 `datenpaket_beispiel.json`；写 `pruefe_json.py`、LIESMICH、新模板 v1；给 Jonas 发消息 | Yu（Claude 做，Yu 检查） |
| **27.11.（周五）上午** | 传到 Drive，群里发消息 | Yu |
| 27.11.（周五）会上 | 问第 6 节的问题 | Yu |
| 28.–30.11. | 流水线：Excel → 检查 → 生成各数据块 → `datenpaket.json` + 报告；按周五的回答调整 | Yu |
| 01.12.（周二） | Jonas 交补全的 Excel | Jonas |
| 02.–03.12. | 生成正式数据包，跑全部测试，修问题 | Yu |
| **04.12.（周五）** | 正式数据包交到 Drive，群里通知 | Yu、Jonas |
| 之后 | 视网站情况决定检查怎么接（Schema 检查 / API） | Yu |
| 从 12 月起 | 写论文（见第 9 节） | Yu、Jonas |

## 9. 论文（占 75%）

### 要求（任务书第 5 页）

- 报告要有：管理摘要、做法、各子项目的结果、经验教训。
- 每人约 8 页，要标明谁写了哪部分。
- 写的是整个过程，不只是最终结果（24.11. 会上说的）。

### 数据采集一章的提纲（建议，约 16 页）

| 节 | 内容 | 谁 | 页数 |
| --- | --- | --- | --- |
| 1 | 子项目的任务和目标 | Yu | 0.5 |
| 2 | 基础：ERP 里的数据（主数据、业务数据、物料清单、工艺路线）、变体形成点、复杂度成本 | Jonas | 2 |
| 3 | 产品案例纸箱：行业、瓦楞纸板、FEFCO 箱型、变体特征、四种战略 | Jonas | 2 |
| 4 | 参考数据和假设：Rajapack 目录、价格换算、销量和成本假设、合理性检查 | Jonas | 2.5 |
| 5 | 做法：和概念组、实现组对齐字段，v0.1 → v0.2 → v1 的演变和原因 | Yu | 1.5 |
| 6 | 数据模型和 JSON Schema：数据块、关系图、为什么用 JSON | Yu | 2 |
| 7 | 数据流水线：Excel 模板、转换、生成器、可复现 | Yu | 2 |
| 8 | 检查和测试：三层测试、测试用例目录、发现的问题、网页里的一致性检查 | Yu | 2 |
| 9 | 结果：最终数据包、演示例子 | Jonas | 1 |
| 10 | 经验教训 | 各写一半 | 0.5 + 0.5 |
| | **合计** | | **Yu 约 8，Jonas 约 8** |

分工原则和工作分工一致：Jonas 写业务（为什么这些数据合理），Yu 写技术（数据怎么组织、怎么生成、怎么保证正确）。

### 写作时可用的工具

- `research-writing-skill` 或 `office-academic-skill`：起草和润色学术德语、生成 DOCX。
- `academic-research-suite`：查文献、检查引用（基础一节要引用变体管理和 ERP 的文献）。
- 用 HSBI 模板还是上学期那组的文档当框架，等组里定。

## 10. 可以锦上添花的

- 检查结果用中德文写清楚，比如“第 3 个变体缺营收”，网页上直接显示。
- 流水线一条命令跑完，并自动生成报告，这本身就是论文第 7、8 节的素材。
- 论文的关系图、流程图可以从现有的架构图改。

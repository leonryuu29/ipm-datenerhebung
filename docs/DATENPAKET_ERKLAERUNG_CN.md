# 数据包中文说明（自己看，不交付）

> 2026-12-01 整理。字段说明取自 `generator/felder.py` 里的中文描述，行数取自 `data/kartonagen/datenpaket_kartonagen.json`。

## 1. 一句话

数据包 = **一个 JSON 文件**，里面装着一家（虚构）纸箱公司的全部数据，分成 9 个数据块，再加上 `meta`（版本、标记、日期）。网站在第 1 步“Daten”读这个文件、做检查，后面的分析和 KI 都用它。

## 2. 文件在哪

 | 文件 | 位置 | 是什么 |
 | --- | --- | --- |
 | 示例数据包 | `uebergabe\Datenerhebung_Uebergabe_v1\datenpaket_beispiel.json`（团队仓库 `05_Daten\` 里也有） | 14 个**测试变体**生成的，给实现组写代码用 |
 | 错误示例 | 同上，`datenpaket_fehlerbeispiel.json` | 故意放了 3 个错误，测试检查程序 |
 | **正式数据包** | `data\kartonagen\datenpaket_kartonagen.json` | 用 **Jonas 的 18 个纸箱**生成的，04.12. 交 |
 | 来源说明 | `data\kartonagen\QUELLEN_KARTONAGEN.md`（德语） | 每个数字从哪来，直接从 Jonas Excel 的“Annahmen”页生成 |
 | 检查报告 | `data\kartonagen\pruefbericht_kartonagen.txt` | 生成时的检查结果 |
 | 规则表（Schema） | `schema\datenpaket_v1.0.schema.json` | 规定有哪些块、哪些字段、允许什么值 |
 | Jonas 的原始 Excel | `data\eingang\VARIANTEN_VORLAGE_v0.3.xlsx` | 生成正式数据包的输入 |

## 3. 9 个数据块

 | 块 | 中文 | 核心/可选 | 正式包行数 | 数据从哪来 |
 | --- | --- | --- | --- | --- |
 | `unternehmen` | 虚构公司的基本数据。 | **核心** | 1 | 脚本按固定规则写（虚构公司，营收=各变体营收之和） |
 | `varianten` | 每个产品变体一行，只放客观的产品信息。前六个字段必填，其余字段可选。 | **核心** | 18 | **Jonas 的 Excel**（RAJA 目录 + 他的假设），脚本原样搬过来 |
 | `kunden` | 每个客户一行。 | **核心** | 75 | 脚本生成：客户池大小 = 最大客户数 × 1.25；谁是关键客户由各变体的大客户决定 |
 | `kosten` | 每个变体的成本构成；边际贡献率和换型成本指数由此算出。 | **核心** | 18 | 脚本按规则从价格和利润率推算（材料 65%、制造 35% 等） |
 | `stueckliste` | 变体的每个组件一行。 | 可选 | 37 | 脚本按规则：瓦楞纸板面积按尺寸算，加胶水，有印刷再加油墨 |
 | `arbeitsplan` | 变体的每道工序一行，可以看出变体在哪里形成。 | 可选 | 55 | 脚本按规则：瓦楞→裁切→（印刷）→（模切）→粘合；换型时间跟换型成本指数挂钩 |
 | `auftraege` | 每个订单行一行，是销量、营收和客户结构的基础。 | 可选 | 2600 | 脚本按 **Jonas 的假设**生成：客户数 × 每客户年订单数；每个变体订单总量 = 年销量，最大客户占比 = 他填的比例 |
 | `kundenanforderungen` | 客户想要的特征取值。 | 可选 | 5 | 脚本里固定的 5 条示例（SYNTHETIC） |
 | `wettbewerb` | 公开查到的目录数据。每一行都要有来源和获取日期。 | 可选 | 3 | 脚本里固定的 3 条示例，网址是 example.org（**假的，仅占位**） |

**重点**：真正来自 Jonas 的只有 `varianten`（变体）这一块，以及订单的数量和客户结构。成本、物料清单、工艺路线是脚本按规则推出来的，竞品和客户需求是占位示例。写论文和被问到时要这样说清楚。

## 4. 每个块有哪些字段

### `unternehmen`

| 字段 | 必填 | 单位 | 意思 |
| --- | --- | --- | --- |
| `Unternehmen_ID` | 是 |  | 公司编号。 |
| `Name` | 是 |  | 虚构公司的名称。 |
| `Branche` | 是 |  | 行业。 |
| `Umsatz_Mio_EUR` | 是 | Mio. EUR | 年营收。 |
| `Mitarbeitende` | 是 |  | 员工数。 |
| `Standorte` |  |  | 生产基地数量。 |
| `Kernmaerkte` |  |  | 最重要的市场或客户群，用 | 分隔。 |

### `varianten`

| 字段 | 必填 | 单位 | 意思 |
| --- | --- | --- | --- |
| `Variante` | 是 |  | 变体的唯一编号。只能用字母、数字、_ . -（不能有逗号、分号、空格）。 |
| `Umsatz_TEUR` | 是 | Tsd. EUR / Jahr | 该变体的年营收。 |
| `Marge_Pct` | 是 | % | 边际贡献占营收的百分比。 |
| `Absatz_Stk` | 是 | Stück / Jahr | 年销量。 |
| `Ruestkosten_Index` | 是 | 1-10 | 该变体的换型成本指数：1 = 很低，10 = 很高。 |
| `Status` | 是 |  | 生命周期状态。原型会单独处理 'Auslauf'（退市）和 'Zukunft'（未来产品）。 |
| `Bezeichnung` |  |  | 变体的可读名称。 |
| `FEFCO_Typ` |  |  | FEFCO 箱型代码（四位数字）。 |
| `Laenge_mm` |  | mm | 内尺寸：长。 |
| `Breite_mm` |  | mm | 内尺寸：宽。 |
| `Hoehe_mm` |  | mm | 内尺寸：高。 |
| `Wellenart` |  |  | 瓦楞类型。 |
| `Druck` |  |  | 印刷方式。 |
| `Preis_EUR` |  | EUR / Stück | 平均单价。用于合理性检查：Umsatz_TEUR ≈ Absatz_Stk × Preis_EUR / 1000。 |
| `Anzahl_Kunden` |  |  | 当年购买该变体的客户数。 |
| `Hauptkunde_Anteil_Pct` |  | % | 最大客户占该变体营收的比例。数值高 = 依赖单一客户。 |
| `Variantenbildung_Schritt` |  |  | 变体在哪道工序形成（变体形成点）。越靠后越好。 |
| `Referenz_Artikelnr` |  |  | 变体所参考的公开目录产品的货号（尺寸和规格以它为依据）。来源和获取日期记在 data/reference 里。 |

### `kunden`

| 字段 | 必填 | 单位 | 意思 |
| --- | --- | --- | --- |
| `Kunde_ID` | 是 |  | 客户编号。 |
| `Segment` | 是 |  | 客户类别。 |
| `Schluesselkunde` | 是 |  | 战略重要客户。 |
| `Kernmarkt` | 是 |  | 客户属于核心市场。 |

### `kosten`

| 字段 | 必填 | 单位 | 意思 |
| --- | --- | --- | --- |
| `Variante` | 是 |  | 对应的变体编号。 |
| `Materialkosten_EUR_je_Stk` | 是 | EUR | 单件材料成本。 |
| `Fertigungskosten_EUR_je_Stk` | 是 | EUR | 单件可变制造成本。 |
| `Ruestkosten_EUR_je_Auftrag` | 是 | EUR | 每个生产订单的换型成本。 |
| `Lagerkosten_EUR_je_Jahr` |  | EUR | 年库存成本。 |
| `Komplexitaetskosten_EUR_je_Jahr` |  | EUR | 随变体产生的间接成本（主数据、计划、模具）。 |

### `stueckliste`

| 字段 | 必填 | 单位 | 意思 |
| --- | --- | --- | --- |
| `Variante` | 是 |  | 对应的变体编号。 |
| `Position` | 是 |  | 行号。 |
| `Komponente_ID` | 是 |  | 组件编号。 |
| `Komponente` | 是 |  | 组件名称。 |
| `Menge` | 是 |  | 每件用量。 |
| `Einheit` | 是 |  | 计量单位。 |
| `Gleichteil` | 是 |  | 该组件在多个变体中通用。 |
| `Kosten_EUR_je_Einheit` |  | EUR | 每单位采购成本。 |

### `arbeitsplan`

| 字段 | 必填 | 单位 | 意思 |
| --- | --- | --- | --- |
| `Variante` | 是 |  | 对应的变体编号。 |
| `Schritt_Nr` | 是 |  | 工序顺序号。 |
| `Prozessschritt` | 是 |  | 工序类型。 |
| `Arbeitsplatz` |  |  | 机器或工位。 |
| `Ruestzeit_min` | 是 | min | 每单换型时间。 |
| `Stueckzeit_s` | 是 | s | 单件加工时间。 |
| `Variantenbildend` | 是 |  | 变体在这道工序形成（变体形成点）。 |

### `auftraege`

| 字段 | 必填 | 单位 | 意思 |
| --- | --- | --- | --- |
| `Auftrag_ID` | 是 |  | 订单编号。 |
| `Datum` | 是 |  | 订单日期。 |
| `Kunde_ID` | 是 |  | 对应的客户编号。 |
| `Variante` | 是 |  | 对应的变体编号。 |
| `Menge_Stk` | 是 | Stück | 订购数量。 |
| `Preis_EUR_je_Stk` | 是 | EUR | 单价。 |

### `kundenanforderungen`

| 字段 | 必填 | 单位 | 意思 |
| --- | --- | --- | --- |
| `Kunde_ID` | 是 |  | 对应的客户编号。 |
| `Merkmal` | 是 |  | 产品特征。 |
| `Auspraegung` | 是 |  | 想要的取值。 |
| `Prioritaet` | 是 |  | 需求的强制程度。 |
| `Haeufigkeit_pro_Jahr` |  |  | 该需求一年出现的次数。 |

### `wettbewerb`

| 字段 | 必填 | 单位 | 意思 |
| --- | --- | --- | --- |
| `Wettbewerber` | 是 |  | 供应商名称。 |
| `Produkt` | 是 |  | 目录里的产品名称。 |
| `FEFCO_Typ` |  |  | 箱型代码（如有）。 |
| `Laenge_mm` |  | mm | 内尺寸：长。 |
| `Breite_mm` |  | mm | 内尺寸：宽。 |
| `Hoehe_mm` |  | mm | 内尺寸：高。 |
| `Wellenart` |  |  | 瓦楞类型（如有）。 |
| `Quelle_URL` | 是 |  | 来源网址。 |
| `Abrufdatum` | 是 |  | 获取日期。 |

## 5. 正式数据包里的 18 个纸箱

| 编号 | 状态 | 年销量（件） | 单价（€） | 年营收（千€） | 利润率 | 客户数 | 最大客户占比 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| K01_0201_300x200x170_B | 标准 | 576,000 | 0.48 | 276.48 | 29 % | 60 | 8 % |
| K02_0201_300x200x170_BC | 标准 | 144,000 | 1.09 | 156.96 | 23 % | 18 | 16 % |
| K03_0201_300x200x200_BC | 标准 | 36,000 | 1.15 | 41.4 | 16 % | 6 | 38 % |
| K04_0201_300x250x200_B | 标准 | 360,000 | 1.09 | 392.4 | 28 % | 40 | 12 % |
| K05_0201_300x250x200_BC | 标准 | 240,000 | 1.24 | 297.6 | 25 % | 25 | 14 % |
| K06_0201_300x300x150_B | 标准 | 72,000 | 0.95 | 68.4 | 21 % | 12 | 22 % |
| K07_0201_300x300x150_BC | 标准 | 18,000 | 1.24 | 22.32 | 14 % | 5 | 55 % |
| K08_0201_300x300x200_B | 标准 | 40,000 | 0.98 | 39.2 | 22 % | 8 | 30 % |
| K09_0201_300x300x200_BC | 标准 | 12,000 | 1.32 | 15.84 | 18 % | 4 | 60 % |
| K10_0201_300x300x300_B | 标准 | 90,000 | 1.21 | 108.9 | 24 % | 15 | 18 % |
| K11_0201_300x300x300_BC | 标准 | 144,000 | 1.09 | 156.96 | 27 % | 20 | 16 % |
| K12_0201_310x220x150_B | 标准 | 192,000 | 0.76 | 145.92 | 26 % | 24 | 14 % |
| K13_0201_310x220x200_B | 标准 | 480,000 | 0.82 | 393.6 | 30 % | 48 | 10 % |
| K14_0201_310x220x200_BC | 标准 | 60,000 | 1.15 | 69 | 23 % | 10 | 25 % |
| K15_0201_310x220x250_B | 停产中 | 6,000 | 0.89 | 5.34 | 10 % | 3 | 65 % |
| K16_0201_295x210x55_E | 未来 | 500 | 0.87 | 0.435 | 8 % | 2 | 60 % |
| K17_0201_460x165x110_EB | 特殊 | 800 | 1.61 | 1.288 | 28 % | 4 | 40 % |
| K18_0201_345x265x185_BC | 特殊 | 280,000 | 1.52 | 425.6 | 12 % | 1 | 100 % |

特殊情况：K15 停产中、K16 未来变体（试销）、K17 小批量、K18 只有一个大客户（100 %）。

## 6. 数据怎么一步步变成数据包

```
Jonas 的 Excel（Varianten 页 + Annahmen 页）
        │  python generator\datenpaket_erzeugen.py --excel ...
        ▼
① 读 Varianten 页 → 字段、类型、允许值检查（有错就停，不写文件）
② 读 Annahmen 页 → 每客户订单数、来源 Q01–Q18
③ 按规则生成其余各块（客户、成本、物料清单、工艺路线、订单……）
④ 用 pruefe_json.py 检查整个数据包（有错就停）
        ▼
datenpaket_kartonagen.json + QUELLEN_KARTONAGEN.md + pruefbericht_kartonagen.txt
```

## 7. 两个检查程序

| | `pruefe_json.py` | `pruefe_datenpaket.js` |
| --- | --- | --- |
| 语言 | Python | JavaScript |
| 给谁用 | 我们自己、以后的后台 | **网站前端**（现在没有后台，只能用这个） |
| 依赖 | 要装 `jsonschema` 4 以上 | 什么都不用装 |
| 规则 | 完全一样（有 21 个测试专门比对两者结果） | 同左 |

两者都查：
- **错误**（文件不能用）：缺必填字段、类型不对、值不在允许范围、编号重复、某块引用了不存在的变体或客户。
- **提示**（能用，但值得看一眼）：营收 ≠ 销量 × 单价、订单总量 ≠ 年销量、客户数或最大客户占比对不上、有变体没有成本行、数据标记为 SYNTHETIC。

## 8. 常用命令（在仓库根目录的 PowerShell 里）

| 想做什么 | 命令 | 会生成 / 显示什么 |
| --- | --- | --- |
| **跑全部测试** | `.venv\Scripts\python -m pytest` | 只显示结果（多少通过/失败），**不改数据文件**；但会更新 `tests\ergebnisse\` 里的截图和记录 |
| 重新生成示例数据包 | `.venv\Scripts\python generator\datenpaket_erzeugen.py` | 更新 `data\synthetic\datenpaket_v1.0\` 和 `uebergabe\Datenerhebung_Uebergabe_v1\` |
| **生成正式数据包** | `.venv\Scripts\python generator\datenpaket_erzeugen.py --excel data\eingang\VARIANTEN_VORLAGE_v0.3.xlsx --datum 2026-11-30` | 更新 `data\kartonagen\` 里的三个文件，屏幕上打印检查报告 |
| 用 Python 检查某个文件 | `.venv\Scripts\python generator\pruefe_json.py <文件>` | `OK` 或错误清单 |
| 用 JS 检查某个文件 | `node generator\pruefe_datenpaket.js <文件>` | 同上 |

**要不要每次都跑测试？** Jonas 改了 Excel → 先跑“生成正式数据包”，看报告是 0 错误 → 再跑全部测试，全部通过才算可以交。测试里有一条专门检查 `data\kartonagen\` 里的文件是不是最新的：如果你改了 Excel 却没重新生成，这条会失败提醒你。

**`--datum 2026-11-30` 是什么？** 写进数据包 `meta` 里的生成日期。固定写一个日期，同样的 Excel 每次生成的文件就完全一样，测试才能比对。Jonas 交新版时把日期换成新日期，再重新生成。

## 9. 测试都测了什么（共 111 个）

| 测试文件 | 测什么 |
| --- | --- |
| `test_datenpaket.py` | 数据包：示例能通过、错误能被发现、Jonas 的 Excel 能读、订单总量 = 销量、来源说明和 Excel 一致、Excel 有错时不出文件、**JS 和 Python 结果一致** |
| `test_konverter.py` | Excel → JSON 的转换：各种填错的情况会不会被拦下 |
| `test_schema.py` | 规则表本身：每个字段的例子值都合法、错误的变体会被拒绝 |
| `test_prototyp_browser.py` | 旧原型网页（11 月那个）能不能读我们的文件。这部分是早期留下来的 |

## 10. 要注意的地方

- 正式数据包里的数值大部分是**模型假设**（Jonas 写明了理由），所以 `meta` 里标的是 `SYNTHETIC`。尺寸、瓦楞、货号、目录价是真实来源。
- `wettbewerb`（竞品）现在是占位数据（example.org），**不能当真**。要用的话得另外查真实竞品。
- 工位产能（实现组算“产能 vs 边际贡献”要用）现在没有，等 Yannick 确认要不要再加。

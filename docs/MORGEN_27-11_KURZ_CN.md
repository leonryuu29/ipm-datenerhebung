# 27.11. 汇报：一页总纲（只看这一个文件就够）

> 详细版在 `FREITAG_2026-11-27_CN.md`。这里只有明天要用的东西。

## 0. 核心一句话（开头说，结尾再说一遍）

> **Wir machen aus Unternehmensdaten eine JSON-Datei, die die Website direkt lesen und prüfen kann.**
> 我们把企业数据做成一个 JSON 文件，网站可以直接读取和检查。

## 1. 今晚

- [ ] 群里发这条（只通知，不提问，晚上发没问题）：

> Das Datenpaket liegt jetzt im Drive: „Datenerhebung_Uebergabe_v1“ (Beispieldaten, Schema, Prüfprogramm, LIESMICH.pdf). Die Werte sind noch Testdaten, die Struktur bleibt so – ihr könnt also schon damit starten. Die echten Daten versuchen wir bis 02.12., spätestens 04.12.
> @Lukas Website sieht super aus! Unser Prüfprogramm passt direkt in euer Feld „Konsistenzprüfung“. Zeige ich morgen nach der Runde gern kurz.

- [ ] 把工时发给 Mark（第 6 节）
- [ ] 查 ILIAS 上我们组的时间段
- [ ] 对着第 3 节讲一遍，计时，控制在 4 分钟以内

## 2. 会前 10 分钟

1. 打开 PowerShell，粘贴下面这行进入交付文件夹：
   `cd "T:\新学期\IPM\项目文件\Datenerhebung\ipm-datenerhebung\uebergabe\Datenerhebung_Uebergabe_v1"`
2. 两条命令各跑一次，演示时按 `↑` 就能调出来：
   - `..\..\.venv\Scripts\python pruefe_json.py datenpaket_beispiel.json` → 显示 OK
   - `..\..\.venv\Scripts\python pruefe_json.py datenpaket_fehlerbeispiel.json` → 显示 3 个错误
3. 打开 Lukas 的截图：`one-drive(共享接口）\原型1.0\bd670891-….png`（就是第 1 步 „Daten“ 那张）
4. 打开 PPT `praesentation\DATENERHEBUNG_KW48.pptx`，用窗口模式放映：
   „Bildschirmpräsentation einrichten“ → „Ansicht durch ein Individuum (Fenster)“ → 按 F5
5. 把第 3 节的关键词抄进手机备忘录或一张纸。手机翻译放在电脑喇叭旁边，电脑外放，不戴耳机。

## 3. 汇报流程（约 3–4 分钟）

| # | 共享什么 | 讲什么（德语关键词） | 中文 | 时间 |
| --- | --- | --- | --- | --- |
| 1 | PPT 第 1 页 | Teilprojekt Daten · mit Jonas · Jonas fachlich (RAJA-Kartons), ich technisch | 我在数据子项目，和 Jonas 一起。他负责业务部分，我负责技术部分 | 20 秒 |
| 2 | PPT 第 2 页 | Zuerst Feldliste + Excel-Vorlage entworfen → Felder je Variante festgelegt → erweitert zu ERP-Datenblöcken → automatische Prüfung + 84 Tests | 我先设计了字段表和 Excel 模板，确定了每个变体有哪些字段，然后扩展成 ERP 数据块，最后加上自动检查和 84 个测试 | 40 秒 |
| 3 | PPT 第 3 页 | Datenpaket an Umsetzung übergeben · 4 Kernblöcke: Unternehmen, Varianten, Kunden, Kosten · 5 optional · Struktur fertig, Testwerte · echte Daten bis 4.12. | 数据包已经交给实现组：4 个核心块，5 个可选块。结构已经定了，现在是测试数据，真实数据 12 月 4 日前交 | 40 秒 |
| 4 | **切到 PowerShell** | Richtige Datei: OK · Hier drei Fehler eingebaut – alle gefunden, mit Ort | 正确的文件显示 OK。这个文件里我故意放了 3 个错误，程序全部找到了，还指出了位置 | 45 秒 |
| 4b | Lukas 截图（可选） | Website hat schon das Feld „Konsistenzprüfung“ – noch simuliert · unsere Prüfung ersetzt das, angebunden ans Backend | 网站上已经有“一致性检查”这一栏，现在还是模拟的。我们的程序以后接到后台，替换掉这个模拟 | 20 秒 |
| 5 | 切回 PPT 第 5 页，然后点 „Freigabe beenden“ | 1.12. Jonas echte Daten · 4.12. fertiges Paket · KW 49 Prüfung ans Backend | Jonas 12 月 1 日交真实数据，12 月 4 日出正式数据包，KW 49 把检查接到后台 | 20 秒 |

不讲战略画像，也不切浏览器。教授如果问“文件长什么样”，再用 VS Code 打开给他看。

## 4. 被问到时要分清的几件事

| 问题 | 怎么说 |
| --- | --- |
| 两个 JSON 文件分别是什么？ | 都是**测试用的**。`beispiel` 是正常的示例，`fehlerbeispiel` 是故意改坏的。正式数据 12 月 4 日换成 Jonas 的真实数据 |
| 检查程序在哪运行？ | 在**后台**运行（Python，比如用 Flask 做一个小接口）。用户点按钮，前端把文件发给后台，后台跑我们的程序，再把结果显示在网页上 |
| 网站没有 Python 后台怎么办？ | 前端可以直接用**规则表（Schema）**在浏览器里检查，只是“各块之间对不对得上”这类规则查不到 |
| 85% 是什么意思？ | *Die Struktur ist fertig, die echten Werte kommen bis 4.12.*（结构已经完成，真实数据 12 月 4 日前到） |
| 这些是真实数据吗？ | *Noch nicht – Testdaten, als SYNTHETIC markiert. Echte Kartonagen-Daten am 4.12.*（还不是，是测试数据，标了 SYNTHETIC；真实的纸箱数据 12 月 4 日到） |
| 没听懂问题 | *Können Sie die Frage bitte kurz wiederholen?*（请您再说一遍问题好吗？） |

教授会随机点人，但技术这部分基本会点你，问的多半就是“你做了什么”。

## 5. 会后：和组员开 15 分钟（轻松）

1. 现场演示那两条命令，说明两个 JSON 都是测试用的。
2. 说明怎么接：有 Python 后台就直接调用 `pruefe()`；没有的话，前端用规则表检查。
3. 问三件事，一次问一件：
   - 后台用什么语言？
   - 数据是“按产品组”分开传（网站上这么写的），还是一个公司一个文件？
   - “自制 / 外购”和“可持续性”这两个滑块，需要我们补充数据吗？
4. 和 Jonas 约一下论文分工（各写约 8 页）。

## 6. 工时（估算，按实际改）

| 日期 | 做了什么 | 小时 |
| --- | --- | --- |
| 24.11. | 团队会议 | 1 |
| 24.11. | 整理会议内容、做计划 | 3 |
| 26.11. 凌晨 | 看教授邮件、规划周五 | 0.5 |
| 26.11. 早上 | 交付包 v1、准备汇报 | 1.5 |
| 26.11. 下午 | 分析 One-Pager 和群聊、写消息、和 Jonas 开会 40 分钟 | 2.5 |
| 26.11. 晚上 | 上传 Drive、看网站截图、改汇报 | 1.5 |
| 27.11. | 练习、汇报、会后会议 | 1.5 |
| **本周** | | **约 11.5 小时** |
| **累计** | 上周 23 小时 + 本周 | **约 34.5 小时** |

发给 Mark：

> Hi Mark, meine Zeiten KW 48: ca. 11,5 h (Meeting 24.11., Datenpaket v1 + Prüfprogramm, Übergabe, Abstimmung mit Jonas, Vorbereitung Statusrunde). Gesamt bisher ca. 34,5 h.

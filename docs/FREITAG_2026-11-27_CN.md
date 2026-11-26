# 周五 27.11. Zoom 状态汇报：准备文件（26.11. 早上整理，下午更新）

> **26.11. 15:30 再更新（见 `docs/LAGE_2026-11-26_CN.md`）**
> - **21:30**：Lukas 的网站截图（`one-drive(共享接口）/原型1.0/`）：第 1 步 „Daten“ 有 ERP / JSON 上传和 **模拟的** Konsistenzprüfung → 我们的检查程序正好替换它（讲稿第 13 句、PPT 第 4 页已改）。第 3 步战略改成 4 个滑块（Make/Buy、Portfoliobereinigung、Nachhaltigkeit、Losgrößenflexibilität）；Make/Buy 和 Nachhaltigkeit 我们还缺数据 → 会后问实现组。Yannick 希望 02.12. 就能拿到真实数据 → Jonas 截止改为 **30.11.（周一）**，对外说“争取 02.12.，最晚 04.12.”。
> - **16:27 Yannick 在群里确认：04.12. 为准。** 全文和 PPT 已改回 04.12.；Jonas 截止 01.12.（周二）。
> - PPT 第 3 页标题写“am 26.11. übergeben”：**今天必须把交付包传到 Drive 并发群消息 a**，否则把标题改成“Datenpaket v1 – fertig zur Übergabe”。

> **26.11. 下午更新**
> - 技术部分改用 PPT：`praesentation\DATENERHEBUNG_KW48.pptx`（5 页，每页备注里有德语讲稿）。顺序：第 1–3 页讲 → 第 4 页时切到 PowerShell 现场演示（第 4 页本身就是备用截图）→ 第 5 页讲下一步。
> - One-Pager KW48 写的 02.12. 是笔误（Yannick 确认）。Mark 指出按 Netzplan 数据包本周就该完成——讲法：结构和示例包本周已交，真实数据 04.12.。
> - One-Pager 说 KW49 由 Linus 和 Yannick 做 **Backend**，所以我们的 Python 检查程序可以直接接到后台。
> - 群聊（26.11.）：Yannick 发了 One-Pager，问周五要不要另外准备，认为“每人讲自己的部分”就行。**Mark 周五 11 点前有私事**，已经告诉 Fahrig。如果我们的时段在 11 点前，Controlling 要别人讲，你要能讲第 2 节的 Controlling 要点。Mark 还指出 One-Pager 的周数（按计划现在是 Projektwoche 5，不是 4）和日期可能要改。

## 1. 教授的要求

来源：Prof. Fahrig 25.11. 晚上的邮件。

| 项目 | 内容 |
| --- | --- |
| 形式 | Zoom 线上会。链接和各组时间在 ILIAS 课程页，**今天去查一下我们组几点** |
| 时长 | 每组**正好 20 分钟**，不能超时，要提前登录 |
| 谁讲 | **教授当场点人**。每个人都必须能讲项目状态 |

流程：

| # | 环节 | 时长（建议） | 可能谁讲 |
| --- | --- | --- | --- |
| 1 | 教授点评上周五 | 1 分钟 | 教授 |
| 2 | One-Pager：项目到哪了 | 3 分钟 | Yannick（项目负责人），也可能点任何人 |
| 3 | Controlling：进度和工时 | 3 分钟 | Mark |
| 4 | 技术汇报 | 3–4 分钟 | **Yu**（数据）+ 实现组一两句 |
| 5 | 下周计划 | 2 分钟 | 任何人 |
| | 提问和反馈 | 剩下的时间 | |

**教授想要的**：全员到场；谁被点到都能讲；讲得专业，只讲亮点。
**教授不想要的**：照着 One-Pager 念（“betreutes Lesen”）；超时；被点到的人答不上来。

## 2. 每个环节的要点（被点到时用，中德对照）

### 2. One-Pager（按 KW46 版本的结构）
- *Wir sind im Plan. Der Pitch ist abgegeben, die Anforderungsanalyse mit Herrn Feld ist gemacht.*
  我们在计划内。Pitch 已交，和 Feld 老师的需求分析已经做完。
- *Am Dienstag haben wir die Schnittstelle zwischen Daten und Umsetzung festgelegt: Die Umsetzung baut auf unseren ERP-Datenblöcken auf.*
  周二我们定下了数据和实现之间的接口：实现组以我们的 ERP 数据块为基础。
- *Die Strategie wählt der Nutzer in der Oberfläche, sie ist nicht mehr Teil der Daten.*
  战略由用户在界面上选，不再放在数据里。
- *Größtes Risiko: Die Website und die Daten müssen bis Anfang Dezember zusammenpassen. Deshalb gibt es heute schon eine feste Datenstruktur.*
  最大风险：网站和数据要在 12 月初对上。所以现在就先把数据结构定下来。

### 3. Controlling（如果点到你，不是 Mark）
- *Arbeitspakete Daten und Umsetzung laufen im Soll. Die Zeiten erfasst Mark wöchentlich.*
  数据和实现两个工作包都在计划内，工时由 Mark 每周记录。
- 你自己的工时：到 20.11. 共 23 小时，本周再加上今天的工作。

### 4. 技术：见第 3 节讲稿

### 5. 下周计划
- *Bis 01.12. ergänzt Jonas die echten Kartonagen-Daten. Am 04.12. liefern wir das fertige Datenpaket mit echten Daten.*
  12 月 1 日前 Jonas 补全纸箱的真实数据，12 月 2 日我们交正式数据包（里程碑 M4）。
- *Die Umsetzung baut die Website mit dem Beispielpaket weiter und bindet den Prüf-Button an.*
  实现组用示例数据包继续做网站，并接上“检查”按钮。
- *Parallel starten wir mit der Gliederung der Hausarbeit.*
  同时开始写论文提纲。

## 3. 技术部分讲稿（Yu，约 3 分钟，带演示）

★ = 核心句，时间紧时只讲带 ★ 的句子。

| # | 德语 | 中文 |
| --- | --- | --- |
| 1 | ★ Ich bin im Teilprojekt Daten, zusammen mit Jonas. | 我在数据子项目，和 Jonas 一起。 |
| 2 | Jonas macht den fachlichen Teil, also echte Kartonagen-Daten. Ich mache den technischen Teil. | Jonas 负责业务部分，也就是真实的纸箱数据。我负责技术部分。 |
| 3 | ★ Unsere Aufgabe: Die Daten so liefern, dass die Website sie direkt nutzen kann. | 我们的任务：把数据做成网站能直接用的样子。 |
| 4 | Dafür haben wir vier Dinge gebaut. | 为此我们做了四样东西。 |
| 5 | Erstens: eine feste Datenstruktur, ein JSON-Schema. Darin steht, welche Felder es gibt und welche Werte erlaubt sind. | 第一，固定的数据结构，也就是 JSON-Schema，写明有哪些字段、允许哪些值。 |
| 6 | Zweitens: eine Excel-Vorlage für Jonas. So kann er die Daten ohne Programmieren eintragen. | 第二，给 Jonas 的 Excel 模板，他不用编程就能填数据。 |
| 7 | Drittens: eine automatische Prüfung. | 第三，自动检查。 |
| 8 | Viertens: Testdaten und Tests. Aktuell laufen 84 Tests, alle grün. | 第四，测试数据和测试。目前 84 个测试，全部通过。 |
| 9 | ★ Seit Dienstag ist klar: Die Umsetzung baut auf unseren ERP-Datenblöcken auf. | ★ 从周二起确定了：实现组以我们的 ERP 数据块为基础。 |
| 10 | ★ Gestern haben wir das Datenpaket Version 1 übergeben. Struktur fertig, Werte noch Testwerte. | ★ 昨天我们交了数据包 v1。结构定了，数值还是测试值。 |
| 10a | Im One-Pager steht Arbeitspaket C bei 85 Prozent. Es fehlen nur noch die echten Kartonagen-Daten von Jonas. | One-Pager 里数据工作包是 85%。只差 Jonas 的真实纸箱数据。 |
| 10b | ★ Der One-Pager sagt: Schnittstellen früh festlegen. Genau das ist das Datenpaket – die Schnittstelle zwischen Daten und Backend. | ★ One-Pager 说接口要尽早定。数据包就是这个接口：数据和后台之间的接口。 |
| 11 | Es gibt vier Kernblöcke: Unternehmen, Varianten, Kunden, Kosten. Dazu optionale Blöcke wie Stückliste und Arbeitsplan. | 有四个核心块：公司、变体、客户、成本；另外有物料清单、工艺路线等可选块。 |
| 12 | Ich zeige kurz die Prüfung. | 我简单演示一下检查。 |
| — | **【演示，见第 4 节】** | |
| 13 | ★ Auf der Website gibt es schon das Feld „Konsistenzprüfung“ – im Moment noch simuliert. Unser Prüfprogramm liefert genau diese Ausgabe. | ★ 网站上已经有“一致性检查”栏，现在还是模拟的。我们的检查程序输出的正是这个结果。 |
| 14 | Zur Website selbst sagt die Umsetzung gleich etwas. *（交给实现组的人讲，或者你转述他们给你的两句话）* | 网站本身的情况，由实现组来讲。 |
| 15 | ★ Nächste Schritte: Jonas liefert bis 1.12. die echten Daten, am 4.12. kommt das fertige Datenpaket. | ★ 下一步：Jonas 12 月 1 日交真实数据，12 月 4 日交正式数据包。 |

## 3a. 提词卡（演讲时看这个，不看全文）

只看关键词，句子自己说。把这张卡放在**摄像头正下方**的小窗口里，眼睛往下看一点点就行，对方看不出来。

```
1  TP Daten · Jonas fachlich · ich technisch
2  ZIEL: Daten → Website direkt nutzbar
3  4 Dinge: Schema · Excel-Vorlage · Prüfung · Tests (84 grün)
4  Dienstag: Umsetzung nimmt unsere ERP-Blöcke
5  [BILD] Gestern v1 übergeben · Struktur fertig, Testwerte
   One-Pager: C = 85 % · fehlt: echte Daten · Datenpaket = Schnittstelle
   4 Kern: Unternehmen Varianten Kunden Kosten · Rest optional
   Strategie → Oberfläche
6  [DEMO] OK → 3 Fehler gefunden
7  Website: Feld „Konsistenzprüfung“ noch simuliert → unsere Prüfung ersetzt das
8  Website: Umsetzung
9  1.12. Jonas echte Daten · 4.12. fertiges Paket
```

## 4. 演示流程（Zoom 共享屏幕，约 45 秒）

**第 0 步（讲到提词卡第 5 行时）**：共享图片 `praesentation\DATENPAKET_V1_DE.png`（会前用“照片”程序打开）。一边指一边说：*„Links das Datenpaket: vier Kernblöcke, dunkel. Dazu optionale Blöcke. Rechts der Ablauf: Excel, Generator, Prüfung, Website.“*（左边是数据包：深色的是四个核心块，另外是可选块；右边是流程：Excel、生成器、检查、网站。）然后切到浏览器，从下面第 1 步继续。


### 会前准备（提前 10 分钟）
1. 打开 **PowerShell**，按 `Ctrl` + `+` 把字放大三四次（让对方看得清）。
2. 先进入交付文件夹：
   ```
   cd "T:\新学期\IPM\项目文件\Datenerhebung\ipm-datenerhebung\uebergabe\Datenerhebung_Uebergabe_v1"
   ```
3. 先清屏：`cls`
4. 把 `datenpaket_beispiel.json` **直接拖进 Edge 浏览器窗口**。浏览器会把 JSON 显示成可以折叠的树。点“全部折叠”，只露出各块的名字。
5. 关掉其他窗口和通知（微信、邮件）。

### 演示步骤

| 步 | 做什么 | 说什么（德语） | 中文 |
| --- | --- | --- | --- |
| 1 | Zoom 点“共享屏幕”，**只选浏览器窗口** | *Das ist das Datenpaket. Oben die Blöcke: Unternehmen, Varianten, Kunden, Kosten und die optionalen Blöcke.* | 这就是数据包，上面是各个块。 |
| 2 | 点开 `varianten`，再点开第一行 | *Eine Zeile ist eine Variante, zum Beispiel ein Faltkarton.* | 一行就是一个变体，比如一个折叠纸箱。 |
| 3 | 切换共享到 PowerShell（Zoom 上方“新的共享”） | *Jetzt die Prüfung.* | 现在演示检查。 |
| 4 | 输入：`..\..\.venv\Scripts\python pruefe_json.py datenpaket_beispiel.json` | *Die richtige Datei: OK.* | 正确的文件：通过。 |
| 5 | 输入：`..\..\.venv\Scripts\python pruefe_json.py datenpaket_fehlerbeispiel.json` | *Hier habe ich drei Fehler eingebaut. Die Prüfung findet alle drei und sagt genau, wo.* | 这里我故意放了三个错误。检查程序全部找到了，并且指出位置。 |
| 6 | 停止共享 | | |

小技巧：
- 命令提前存在记事本里，演示时直接复制粘贴，不现场打字。
- PowerShell 里按 `↑` 键可以调出上一条命令。会前把两条命令各跑一次，演示时按 `↑` 就行。
- **备用方案**：如果共享屏幕出问题，就说 *„Ich schicke den Screenshot gleich in den Chat.“*（截图我马上发到聊天里）。今天先截两张图：一张通过，一张报错。

## 5. 可能被问的问题

| 问题（德语） | 回答（德语） | 中文 |
| --- | --- | --- |
| Sind das echte Daten? | Noch nicht. Das sind Testdaten, klar als SYNTHETIC markiert. Die echten Kartonagen-Daten kommen am 4.12. | 还不是。这是测试数据，标了 SYNTHETIC。真实的纸箱数据 12 月 4 日到。 |
| Woher kommen die echten Daten? | Jonas nimmt Varianten aus einem öffentlichen Katalog von Rajapack und ergänzt Annahmen, z. B. Absatz und Marge. Jede Annahme wird begründet. | Jonas 从 Rajapack 的公开目录选变体，再补充销量、利润等假设，每个假设都写理由。 |
| Warum JSON? | Die Website und die KI können JSON direkt lesen. Excel ist nur für die Eingabe. | 网站和 KI 能直接读 JSON。Excel 只用来填数据。 |
| Was prüft die Prüfung genau? | Pflichtfelder, erlaubte Werte, doppelte Kennungen und ob die Blöcke zusammenpassen, zum Beispiel ob jede Variante im Kostenblock auch existiert. | 必填字段、允许的值、重复编号，还有各块是否对得上，比如成本块里的每个变体是不是真的存在。 |
| Warum keine Strategie in den Daten? | Der Nutzer wählt die Strategie auf der Website. Dieselben Daten können so mit jeder Strategie bewertet werden. | 用户在网站上选战略。这样同一份数据可以用任何战略来评估。 |
| Was ist das größte Risiko bei euch? | Dass die Website andere Felder braucht. Deshalb haben wir die Struktur früh übergeben und fragen nach. Änderungen bekommen eine neue Versionsnummer. | 网站可能需要别的字段。所以我们早早交了结构并去确认。改动会升版本号。 |
| Wie viel Zeit habt ihr investiert? | Bei mir bisher rund 23 Stunden bis letzte Woche, diese Woche kommen einige dazu. Mark hat die genauen Zahlen. | 我到上周大约 23 小时，这周还会再加一些。准确数字在 Mark 那里。 |

听不懂问题时：*„Können Sie die Frage bitte kurz wiederholen?“*（请您再说一遍问题好吗？）

## 6. 电脑怎么摆：Zoom、PPT、提词、翻译

只有一个屏幕时，按下面这样设置最稳。

| 东西 | 放在哪 | 别人看得到吗 |
| --- | --- | --- |
| Zoom | 电脑 | — |
| PPT | 电脑，**窗口模式放映**（见下） | 看得到（你共享的就是它） |
| PowerShell | 电脑，提前打开 | 演示时才共享 |
| 提词卡（第 3a 节） | **打印出来或手写在一张纸上**，贴在屏幕下边框 | 看不到 |
| 实时翻译 | **手机**，放在电脑喇叭旁边 | 看不到 |

**PPT 窗口模式放映**：PowerPoint → „Bildschirmpräsentation“ → „Bildschirmpräsentation einrichten“ → 选 „Ansicht durch ein Individuum (Fenster)“ → 确定，再按 F5。PPT 就在一个普通窗口里放映，Zoom 只共享这个窗口。

**为什么不用备注（演讲者视图）**：PPT 的“备注”只在演讲者视图里显示，但演讲者视图要两个屏幕才好用。只有一个屏幕时它会占满全屏，共享出去别人也能看见备注。所以备注只用来**会前练习**，正式讲时看纸上的提词卡。

**为什么不在 VS Code 里看稿**：多开一个窗口，切来切去容易共享错，还要转头看。纸放在屏幕下边，眼睛往下扫一下就行，摄像头几乎看不出来。

**共享切换顺序**：
1. Zoom → „Bildschirm freigeben“ → 选 PPT 窗口 → 讲第 1–3 页。
2. 讲到第 4 页时 → Zoom 上方 „Neue Freigabe“ → 选 PowerShell → 跑两条命令。
3. 再点 „Neue Freigabe“ → 选回 PPT 窗口 → 讲第 5 页 → „Freigabe beenden“。

**翻译**：用电脑外放，不戴耳机，这样手机能听到声音。会前 5 分钟用 Zoom 的“测试扬声器和麦克风”试一下。

## 7. 今天要发的消息

### a）群消息：交付包（传完 Drive 后发）

> Hi zusammen, im Drive liegt jetzt der Ordner „Datenerhebung_Uebergabe_v1“. Darin: ein komplettes Beispiel-Datenpaket (datenpaket_beispiel.json), das Schema, unser Prüfprogramm für den Button „Konsistenz prüfen“ und ein LIESMICH.pdf mit allen Erklärungen.
> Wichtig: Das ist nicht die kleine JSON aus der Prototyp-Demo. Die war nur der Block „Varianten“. Das Paket hat alle Blöcke. Kernblöcke sind Unternehmen, Varianten, Kunden, Kosten – damit könnt ihr starten. Die anderen Blöcke sind optional.
> Die Struktur ist die endgültige, die Werte sind noch Testwerte. Am 04.12. kommt dieselbe Datei mit den echten Kartonagen-Daten. Die Strategie ist nicht mehr in den Daten, die wählt man in der Oberfläche.
> Drei kurze Fragen: Hat die Website ein Backend, und wenn ja, Python? Welche Blöcke braucht ihr wirklich? Und wann kommt der Website-Code in den Drive oder ins Git?

中文意思：交付文件夹已放到 Drive；这不是原型 Demo 里的小 JSON，那个只是“变体”一块；核心块是公司、变体、客户、成本，可以先从这几块开始；结构是最终的，数值是测试值，12 月 2 日换成真实数据；战略在界面上选；最后问三个问题：网站有没有后台、是不是 Python；需要哪些块；网站代码什么时候放上来。

### b）群消息：回复 Yannick“周五要不要准备”（改过，26.11. 下午）

> Zu Freitag: Fahrig ruft spontan auf, also sollte jeder alle Teile kurz erklären können, nicht nur sein eigenes Thema. Für Technik/Daten mache ich ca. 3 Minuten mit 5 Folien und einer kurzen Live-Demo der Datenprüfung. Wer sagt 2–3 Sätze zum Stand der Website? Und welcher Slot sind wir genau? Falls wir vor 11 Uhr dran sind: Wer übernimmt Controlling für Mark?

中文意思：教授会临时点人，所以每个人都要能简单讲每一部分，不只是自己的。技术和数据部分我讲约 3 分钟，5 页 PPT 加一个数据检查的现场演示。网站进展谁来讲两三句？我们具体是哪个时段？如果在 11 点前，Mark 的 Controlling 谁来替？

### c）给 Jonas（替换计划文件第 7 节，新模板改成用现有模板）

> Hi Jonas, kurzes Update: Die Umsetzung arbeitet mit unseren Datenblöcken. Am 04.12. liefern wir die fertige JSON mit den Kartonagen-Daten.
> Dafür bräuchte ich bis Dienstag 01.12. deine 15 RAJA-Varianten in der Excel-Vorlage (Blatt „Varianten“, die bisherige Vorlage passt weiter), ergänzt um: Absatz pro Jahr, Preis, Marge, Rüstkosten-Index, Status, Anzahl Kunden, Anteil größter Kunde.
> Bitte zu jeder Zahl kurz aufschreiben, wie du darauf kommst. Die Katalogpreise sind Händlerpreise, wir brauchen einen Herstellerpreis, z. B. x % vom Katalogpreis.
> Und 2–3 Sonderfälle: eine Variante im Auslauf, eine Zukunftsvariante, eine Sondergröße nur für einen Großkunden.
> Stückliste, Kosten usw. erzeugt mein Skript daraus. Am Freitag ruft Fahrig spontan Leute auf, schau dir am besten kurz das LIESMICH im Drive an.

中文意思：实现组用我们的数据块，12 月 2 日交纸箱正式数据；请他 12 月 1 日前在现有 Excel 模板的“Varianten”页填好 15 个 RAJA 变体并补全各项数字，每个数字写理由，目录价换算成出厂价，加 2–3 个特殊情况；物料清单、成本等由脚本生成；周五教授会点人，请他看一下 Drive 里的 LIESMICH。

## 8. 今天和明天的检查清单

**今天（26.11.）**
- [ ] 把 `uebergabe\Datenerhebung_Uebergabe_v1\` 里的文件传到 Drive，建同名文件夹（`LIESMICH.md` 不用传）
- [ ] 发消息 a、b、c
- [ ] 在 ILIAS 查我们组的时间段
- [ ] 下课后自己跑一遍演示（第 4 节），截两张备用图
- [ ] 对着计时器念一遍讲稿：3 分钟以内
- [ ] `git push`

**周五（27.11.）**
- [ ] 提前 10 分钟：打开 PowerShell 和浏览器，跑一遍两条命令
- [ ] 提前 5 分钟：登录 Zoom，测麦克风，手机翻译准备好
- [ ] 讲完后记下教授的反馈，写进会议记录

# 幻灯片与资产说明

入口为 [slides.py](../slides.py)，共 30 页。
完整讲稿见 [README.md](../README.md)，参考文献见 [ref/](../ref/README.md)。

## 放映与维护

在 `2026/` 目录下，首次使用运行 `uv sync`，编辑运行 `just edit`，放映运行 `just present`。
也可运行 [`./present.sh`](../present.sh)，默认端口为 `2718`，`./present.sh 3000` 可改端口。
现场放映使用已准备好的本地依赖、图片、字体与音频。

空格或右方向键前进，左方向键后退。
暖场页第一次空格播放音乐，第二次进入标题页；标题页与 EVA 页保留分步展示。
答谢页的音乐延时播放可能受浏览器策略影响，保留原生播放器作为手动入口。

- [chapters.toml](chapters.toml)：23 个正文页，包含 19 个配图页、3 个代码页及 1 个纯文字展望页。
- [speaker-notes.toml](speaker-notes.toml)：正文关联的 35 个备注主题，包含事实边界、来源和示例。
- [prompts.json](prompts.json)：19 张最终配图的生成指令、来源路径、获取日期、尺寸和 SHA-256。

讲者备注保留可复制代码和参考资料。
marimo 0.24 的 `run` 模式在 2026-09-11 的讲者窗口检查中返回 `KIOSK_NOT_ALLOWED`，现场请直接查阅备注文件。
进程池和解释器池示例另存为 `.py` 文件运行，自由线程示例需预装对应解释器。

修改后先运行 `just format`，再运行 `just check`。
检查覆盖 justfile、uv 锁文件、Ruff、rumdl、ty、marimo、页面顺序、备注覆盖、配图尺寸与哈希，并执行可运行示例。

## 页面与配图

| 页码 | 展示主题 | 合并或保留方式 |
| --- | --- | --- |
| 1–3 | 暖场、标题、EVA | 保留开场节奏 |
| 4 | 全场历史坐标 | [三个历史锚点](../public/illustrations/01-timeline.png) |
| 5 | 任务怎样被组织？ | 三问导航 |
| 6 | 暂停 | 一段生成器代码 |
| 7 | 等待 | [A/B/A 执行图](../public/illustrations/02-02-wait.png) |
| 8 | 任务归属 | [函数结束与任务继续](../public/illustrations/02-03-ownership.png) |
| 9 | TaskGroup | [异常、取消与清理](../public/illustrations/02-04-taskgroup.png) |
| 10 | 任务怎样真并行？ | 三问导航 |
| 11 | 三条路线 | [并行边界对照](../public/illustrations/03-04-parallel.png) |
| 12 | 多进程 | 一段进程池代码 |
| 13 | 多解释器 | [状态局部化与数据交接](../public/illustrations/03-02-interpreters.png) |
| 14 | 自由线程 | [共享运行时中的并行执行](../public/illustrations/03-03-threads.png) |
| 15 | 任务怎样共享状态？ | 三问导航 |
| 16 | 减少共同写入 | [本地、传递、不变](../public/illustrations/04-01-boundaries.png) |
| 17 | 本地状态 | [ContextVar 的绑定隔离](../public/illustrations/04-01a-local.png) |
| 18 | 数据传递 | [元数据与带外缓冲](../public/illustrations/04-01b-transfer.png) |
| 19 | 不可变 | [frozendict 与可变内部值](../public/illustrations/04-01c-immutable.png) |
| 20 | 保护完整操作 | [竞态与同一把锁](../public/illustrations/04-02-race.png) |
| 21 | 引用计数 | [本地与共享计数](../public/illustrations/04-04-refcounts.png) |
| 22 | 少记与分散记 | [延迟引用与分线程计数](../public/illustrations/04-04b-deferred-counting.png) |
| 23 | 对象与引用 | [mimalloc 与 tp_traverse](../public/illustrations/04-05a-gc-heap.png) |
| 24 | GC 的两次暂停 | [终结器前后两次检查](../public/illustrations/04-05-memory-gc.png) |
| 25 | 容器保护 | [内部保护与完整应用操作](../public/illustrations/04-06-containers.png) |
| 26 | 扩展适配 | 一段 C API 教学片段 |
| 27 | 三个责任 | [任务、执行、状态](../public/illustrations/05-summary.png) |
| 28 | 让关系进入运行时？ | 纯文字问句，保留停顿 |
| 29 | 自由不是没有顺序 | [同一 A/B/C 工作的手动协调与 BOC](../public/illustrations/05-02-bocpy.png) |
| 30 | 答谢 | 保留音乐、二维码与收束 |

## 媒体来源与使用

以下记录从制作期资产说明保留，整理日期为 2026-09-14。

### 技术配图

19 张技术图由内置 `image_gen.imagegen` 于 2026-09-11 至 2026-09-12 生成，均为 1536 × 1024 PNG。
内容及适用页面见上表，最终生成记录见 `prompts.json`。
它们用于概念说明，不是测量结果；参考资料链接是内容依据，不表示插图来自这些资料。
原生标题和正文位于图外，图片完整等比显示，不裁切、不叠字。
深蓝线条配合蓝、橙色区分任务、状态或等待，少量绿色表示保护与收尾。

### 会场背景

三张背景均为 1920 × 1080，来源关联大会 [视觉设计说明](https://github.com/PyConChina/PyConChina2026/blob/main/DESIGN_2026.md)。
下表排版框按 `left / top / width / height` 记录。

| 背景 | 场景与内容 | 文字安全区 | 可读性与使用状态 |
| --- | --- | --- | --- |
| [bg-cover.png](../public/bg-cover.png) | 暖场与标题，积木背景 | `30% / 29% / 65% / 57%` | 标题页单独上提；避让下方积木，公开传播权限待确认 |
| [bg-content.png](../public/bg-content.png) | 常规正文，会场内容背景 | `3% / 15% / 78% / 79%` | 正文限制在排版框内，公开传播权限待确认 |
| [bg-collaboration.png](../public/bg-collaboration.png) | 答谢，右侧协作插画 | `3% / 4% / 69% / 82%` | 文案与二维码使用白色底板，点阵需投影复测，公开传播权限待确认 |

### 开场图片

四张图用于第一章 EVA 与 Python 装甲比喻，成对切换，保留原有图内字幕，不覆盖额外正文。
深色画面与字幕需要在最终投影上复测；原始截图和衍生图的演讲、直播及录像传播权限待确认。

| 图片 | 尺寸 | 内容与来源 |
| --- | --- | --- |
| [eva_not_armor_large.png](../public/eva_not_armor_large.png) | 1448 × 1086 | EVA 截图："那不是装甲"；原始出处待确认 |
| [eva_restraint_large.png](../public/eva_restraint_large.png) | 1449 × 1085 | EVA 截图：限制力量的拘束器；原始出处待确认 |
| [python_not_restraint.png](../public/python_not_restraint.png) | 1448 × 1086 | 基于 EVA 截图改写的 Python 梗图："那不是拘束器" |
| [python_armor.png](../public/python_armor.png) | 1448 × 1086 | 基于 EVA 截图改写的 Python 梗图：保护 Python 的装甲 |

### 音频、字体与二维码

[ai.flac](../public/ai.flac) 为小虎队《爱》，用于暖场与答谢；公播、直播和录像授权待确认。
暖场通过空格或原生控件启动音乐，现场应准备独立播放器。
字体保存在 [fonts/](../public/fonts/)，随附 [OFL 许可证](../public/fonts/OFL.txt)。
[博客二维码](../public/blog-qr.svg) 指向 `https://blog.wh2099.com`，页内另有可读域名。

现场前应完成一次飞行模式冷启动，并在实际电脑、浏览器、投影和音响上预演。

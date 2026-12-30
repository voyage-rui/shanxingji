# 山行记 · 一日徒步规划 Agent

**14:28 要从剑门关坐高铁回成都，上午最晚几点该往回走？**

山行记把徒步路线、交通接驳和火车时刻放在同一张行程单里。输入目的地先看路线，补充出发地和日期后，就能结合车次和天气安排这一天。

[▶ 观看 51 秒案例回放](https://voyage-rui.github.io/portfolio/assets/hike.mp4)　·　[下载 MP4](https://raw.githubusercontent.com/voyage-rui/portfolio/f4d341d06b0c5600b1deb3da58a913e426efdb3d/assets/hike.mp4)　·　[路线校验代码节选](https://github.com/voyage-rui/portfolio/blob/f4d341d06b0c5600b1deb3da58a913e426efdb3d/excerpts/route_check.py)　·　[模型评测](#模型评测)

[![剑门关一日往返案例，点击观看演示](https://raw.githubusercontent.com/voyage-rui/portfolio/f4d341d06b0c5600b1deb3da58a913e426efdb3d/assets/hero.webp)](https://voyage-rui.github.io/portfolio/assets/hike.mp4)

## 成都往返剑门关

两个人从成都东站出发，从剑门关南门步行到关楼，再原路返回。案例里最重要的时间是 **11:26**。如果这时还没走到关楼，就该折返了。

| 时间 | 安排 | 怎样算出来的 |
| --- | --- | --- |
| 09:21 | 抵达剑门关站 | 去程乘坐 07:50 发车的 D2008 |
| 10:36 | 从景区南门出发 | 给接驳、排队和入园留 75 分钟 |
| 11:26 | 建议最晚折返 | 给步行返回和休息留 70 分钟 |
| 12:36 | 计划出园 | 给返程接驳留 60 分钟，到站后仍有余量 |
| 13:43 | 建议最晚到站 | 给进站候车留 45 分钟 |
| 14:28 | 返回成都 | 乘坐 D1957 |

| 选路线 | 查车次 | 算折返时间 | 备装备 |
| :---: | :---: | :---: | :---: |
| ![路线](https://raw.githubusercontent.com/voyage-rui/portfolio/f4d341d06b0c5600b1deb3da58a913e426efdb3d/assets/step-0.png) | ![车次](https://raw.githubusercontent.com/voyage-rui/portfolio/f4d341d06b0c5600b1deb3da58a913e426efdb3d/assets/step-1.png) | ![折返](https://raw.githubusercontent.com/voyage-rui/portfolio/f4d341d06b0c5600b1deb3da58a913e426efdb3d/assets/step-2.png) | ![装备](https://raw.githubusercontent.com/voyage-rui/portfolio/f4d341d06b0c5600b1deb3da58a913e426efdb3d/assets/step-3.png) |

> 这是 2026 年 12 月 27 日的案例回放。实际出行前需要重新核对开放情况、接驳、车次和天气。

## 怎样避免把路标排错？

本地 Qwen3-1.7B 根据问题选择工具。检索到游记后，程序在同一段原文中逐个匹配路标，每匹配一站就从该站的末尾继续向后找。资料不足时，行程单会标出仍需确认的信息。

| 待核对的路线 | 结果 |
| --- | --- |
| 南门 → 剑阁牌坊 → 姜维神像 → 关楼 | 通过，四站依次出现 |
| 南门 → 姜维神像 → 剑阁牌坊 → 关楼 | 未通过，原文在姜维神像之后找不到剑阁牌坊 |

[查看可独立运行的 Python 代码节选](https://github.com/voyage-rui/portfolio/blob/f4d341d06b0c5600b1deb3da58a913e426efdb3d/excerpts/route_check.py)。下载后用 Python 3.9 或更高版本执行 `python route_check.py`，即可检查路标颠倒、重复与遗漏必经点等情况。

## 模型评测

使用相同的工具、提示和网页快照，让基座模型和 LoRA 微调模型各运行一次 364 道课程留出题。

| 指标 | Qwen3-1.7B | LoRA 微调后 | 多通过 |
| --- | ---: | ---: | ---: |
| 工具使用 | 314 / 364（86.26%） | **356 / 364（97.80%）** | 42 题 |
| 最终答案 | 332 / 364（91.21%） | **346 / 364（95.05%）** | 14 题 |

缺少可靠资料时，如实说明也可能通过。以上数字仅衡量课程测试表现。

---

其他项目　[驾驶员状态监测与预警系统](https://github.com/voyage-rui/dms-demo) · [重庆黄桷湾立交仿真](https://github.com/voyage-rui/huangjuewan-simulation)

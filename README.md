# COMSOL 光子晶体能带工具箱

一个面向 Codex 的中文插件，帮助你建 COMSOL 周期电磁模型、查错和解释能带。可以给它一份参考 MPH、一张元胞图，或一份已经导出的复本征频率表。提供原生模型时，Codex 可通过你环境中已有的 COMSOL 接口工作；离线检查 CSV 只需 Python 3。

## 安装

```sh
codex plugin marketplace add Ding-zhenke/comsol-photonics
codex plugin add comsol-photonics@comsol-photonics-tools
```

安装后在新对话里描述问题，或点名某个 skill。已有同名个人技能时，可在技能选择器中选择本插件下的条目。

## 按手头的问题选择

| 你遇到的问题 | 调用 | 交付 |
|---|---|---|
| 孔画对了，算出来却像实心硅 | [comsol-model-preflight](skills/comsol-model-preflight/SKILL.md) | 域与材料对照、周期配对和层厚核查 |
| 建二维或薄板 Γ–M–K–Γ 能带，或与参考模型对比 | [comsol-photonic-bands](skills/comsol-photonic-bands/SKILL.md) | 实际倒格路径、研究设置和带边收敛依据 |
| 在 AB/BA 超胞中识别域壁态 | [comsol-interface-bands](skills/comsol-interface-bands/SKILL.md) | 投影体带、界面场和宽度对照 |
| CSV 只有最后一个 k 点，或分支疑似连错 | [comsol-band-results](skills/comsol-band-results/SKILL.md) | 扫描覆盖、模态配对及场图索引 |
| 时间调制后要比较两个方向的衰减 | [comsol-modulated-bands](skills/comsol-modulated-bands/SKILL.md) | 谐波设置、静态与反泵对照、方向差 |
| MCP 连不上，或要交给服务器跑 | [comsol-run-handoff](skills/comsol-run-handoff/SKILL.md) | 会话诊断、可重开的 MPH 和运行状态 |

## 可以直接发给 Codex

> 用 $comsol-model-preflight 只读检查这份 MPH。请在最终几何里指出两个三角孔的域号和实际介电常数，给我看两组周期面的平移方向。

> 用 $comsol-photonic-bands 配置一个三角晶格薄板的体能带。先画出实空间元胞及 Γ、M、K 的坐标，写明搜索中心的单位。这次只配置研究。

> 用 $comsol-interface-bands 看 AB 和 BA 各自的界面支。把同一纵向波矢的投影体带画在背景里，给出带隙内候选态在界面和外边界的场分布。

> 用 $comsol-band-results 检查两个偏振导出的复频率表。先按偏振和 k 点核对模式数，再解释图中过带边的那一支。

原有个人技能 `comsol-photonic-bands` 的名称沿用。建模和参考模型比对仍从该入口开始，导出诊断与执行环境排错分别有独立入口。插件提供操作知识与离线检查工具，实际求解使用本机或服务器的 COMSOL 安装与相应许可。

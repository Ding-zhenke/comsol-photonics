---
name: comsol-run-handoff
description: 排查 COMSOL 桌面配置目录报错及 MCP、MPh、Java 或 batch 连接问题，准备原生 MPH 服务器交付，核对求解状态、外层扫描、回读和结果导出位置。
---

# 连接、保存与交付

## 桌面启动时无法创建配置目录

按弹窗中报告的实际路径检查 COMSOL 启动账号是否可创建和写入目录，检查路径重定向、同名文件和磁盘空间。用当前账号在可写的本机目录建独立配置目录，单次启动原 COMSOL 可执行文件并附加 `-configuration "<可写本地目录>"`。确认桌面能打开，再打开原 MPH 验证。如需迁移旧配置，保留原目录备份，先确认相关桌面实例已退出。MCP 的 Python/JVM 探测和服务端口检查用于对应的连接报错。

[COMSOL Windows 启动参数](https://doc.comsol.com/6.3/doc/com.comsol.help.comsol/comsol_ref_running.38.31.html)

## 连接失败

记录触发错误的实际进程和解释器。在 MCP 使用的环境探测 Python 位数、MPh 版本、后端发现结果和 COMSOL JVM 的可读性；用经授权、具有安装目录读取权限的本机环境做同一探测。若两个环境结果不同，优先定位权限或运行时选取。用原 MCP 工具重新连一次，读版本或模型列表并报告结果。

遇到 “Server is in use by another client”，先识别监听端口、服务器实例和正在使用它的任务。可使用已有的所属会话，或在许可与资源允许时开独立实例。保留其他任务的客户端。准备交给服务器时，模型和已有输入文件即可作为交付内容。

## 保存与运行

- 配置任务保存为输入 MPH；有求解授权时将输出另存。记录版本、所需模块、默认 study、参数组合和外部依赖。多研究模型应明确批处理采用的 study tag。
- 已配置研究的单模型例子：Windows 使用 `comsolbatch -inputfile cell.mph -outputfile cell_solved.mph -study std1 -batchlog cell.log`；Linux 使用 `comsol batch` 加相同参数。按本机版本的帮助确认选项。Java 构建源可先用 `comsolcompile` 编译后执行；用户给定的已解模型优先直接回读。
- 运行时核对日志中的实际参数点、完成状态及输出路径。保存后重新打开目标 MPH，定位解集、外层参数和代表场图，再导出原始复频率。相对表格路径可能从 modelPath 解析，回读输出文件的绝对位置、行数和末参数。
- “只配置”交付说明列出已建立的几何、网格、材料、研究及结果节点，并记录实际做过的检查。若保存时尚无解，表格可为空。续跑前确认已完成点的参数、模型版本与研究设置一致。

交付记录写清输入、执行命令、输出、已完成点和下一处待核查项。清理中间文件前，先核对最终 MPH、原始表、绘图源和用户提供的参考模型。

批处理参数见 [COMSOL 6.3 官方命令说明](https://doc.comsol.com/6.3/doc/com.comsol.help.comsol/comsol_ref_running.38.32.html)。

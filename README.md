# 高原光伏试验组的双面辐照与积雪判读

fixtures/program.txt 保存工位规程。fixtures/records.json 保存与之对应的合成设备能力及记录。

## 交换约定

flux 用相对单位。spectrum 分可见和近红外。rearView 是组件与参考片在当前姿态下的比例范围。cover 的 clear 表示实见。scan 的 iv 为逐工作点 [电流,电压]。fixture 提供的 shadowBand 可在固定片和组串不同。至少一个组串保持原物理雪况。

## 读取资料

fixtures/wire.json 含两次 TCP 连接的分片，十六进制内容拼接后为 UTF-8 的换行分隔 JSON。测试只用回环地址重新传送字节。channel 标明记录种类，session 是来源局部键，record 为原记录。分片边界没有消息含义。

使用 Python 3.11.2 和标准库。运行 python3 -m unittest discover 核对输入及回环通信，运行 python3 read_input.py 查看输入摘要。读取入口也接受同结构资料目录。manifest.json 保存规程和记录原件的 SHA-256。

# 上一批 L2 成品（剩余文本 500 本，11-02 定稿）

L2 成品快照（`L2_final/` 打成 `L2_final_20261102.tar.gz`，切成 4 个 40 MiB 分卷）。

- 书 500 本，单元 14709 个，有输出 14708 个（1 个无输出，见 index.json 的 no_output）
- 解开后 29420 个文件，0.54 GB；压缩包 136,168,031 字节
- 压缩包 sha256 `0b6c480416c14ac6d8daf9e72c58d60f9b4e266b7af69899a45c3bb9e8e72e44`

还原：`python3 unpack.py`（只用标准库；逐卷校验 sha256，拼回后再校验整包，解到 `L2_final/`，核对文件数）。
内容说明见解开后的 `L2_final/README.md` 和 `index.json`。

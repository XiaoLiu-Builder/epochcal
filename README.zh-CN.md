<div align="center">

# epochcal

**命令行时间戳与可读时间互转工具 —— 零硬依赖，完全离线。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross%20Platform-lightgrey.svg)](#)
[![Status](https://img.shields.io/badge/status-MVP-orange.svg)](#roadmap)

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

## 为什么做这个

排查日志、接口返回和数据库记录时，里面全是时间戳，你总要在数字和可读日期之间来回切换。在线转换工具要开网页、要联网，而且粘贴的数据往往不便外传。`epochcal` 在终端里完成整条转换链路：自动识别秒 / 毫秒 / 微秒 / 纳秒，支持 UTC 与本地时间，还能直接从自由文本里抽取时间戳。

- **零硬依赖** —— 仅使用 Python 标准库。
- **离线私密** —— 全部在本机运行。
- **单位自适应** —— 自动识别 10 / 13 / 16 / 19 位时间戳。
- **管道友好** —— 文本可来自参数、文件或标准输入。

## 演示

```text
$ epochcal now --ms
2026-12-27 11:05:22 +0800
epoch: 1798340722204

$ epochcal from-epoch 1700000000 --relative
2023-11-15 06:13:20 +0800
relative: 1138 days ago

$ epochcal to-epoch "2024-01-01 00:00:00"
1704038400

$ epochcal extract "log 1700000000 then 1700000000000"
1700000000 -> 2023-11-15 06:13:20 +0800
1700000000000 -> 2023-11-15 06:13:20 +0800
```

## 快速开始

> 需要 Python 3.11 及以上版本。

### 从源码安装

```bash
git clone https://github.com/XiaoLiu-Builder/epochcal.git
cd epochcal
pip install -e .
```

### 免安装运行

```bash
set PYTHONPATH=src
python -m epochcal now
```

## 命令一览

| 命令 | 作用 |
|---|---|
| `epochcal now [--utc] [--ms]` | 输出当前可读时间与时间戳。 |
| `epochcal from-epoch <value> [--utc] [--relative]` | 把时间戳（任意单位）转成可读时间。 |
| `epochcal to-epoch <datetime> [--ms]` | 把 ISO-8601 或 `YYYY-MM-DD HH:MM:SS` 字符串转成秒 / 毫秒时间戳。 |
| `epochcal extract [text] [--file F] [--utc] [--relative]` | 从文本中抽取时间戳并逐个转换。 |

### 单位识别

数字按位数判断：不超过 10 位为秒，不超过 13 位为毫秒，不超过 16 位为微秒，其余为纳秒。

## 代码导读

```text
src/epochcal/
├── convert.py   # 单位识别、时间戳与日期互转、文本抽取、相对时间描述
├── cli.py       # 命令行参数与输出格式化
└── __main__.py  # 模块入口
```

## Roadmap

- [ ] 支持指定 IANA 时区
- [ ] 从 CSV / 日志文件批量转换
- [ ] 计算两个时间戳之间的可读时长
- [ ] 输出周序号与 ISO 日期
- [ ] 可选的彩色终端输出

## 参与贡献

欢迎提 Issue 与 PR。请坚持标准库优先原则：引入新的硬依赖需要充分理由。从 `convert.py` 入手可以看清时间计算的流向。

## 许可证

[MIT](./LICENSE)

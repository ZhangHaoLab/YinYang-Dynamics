# 阴阳振子的多尺度抵消与状态恢复

**[预印本 · Zenodo · 10.5281/zenodo.25857313](https://doi.org/10.5281/zenodo.25857313)**  
Hao Zhang, Lili Wang, Yujun Qi & Yulan Feng (2027) · *Multiscale cancellation and state recovery in Yin-Yang oscillators*

[English](README.md) · [实验与章节对照](research/README.md) · [验证记录](VALIDATION.md)

四个椭圆运动相加可以得到圆，即使中间两组各自仍是椭圆。模型用两轴振幅之和 T 和带符号的差 U 记录每组状态。只保留局部对比度会失去尺度和优势轴方向，从而影响后续组合的预测。

## Windows 快速复现

在仓库根目录打开 PowerShell。以下命令直接调用虚拟环境中的 Python，无需修改脚本执行策略。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe reproduce.py figures
```

只检查文件完整性可以直接执行 `py -3.12 reproduce.py verify`。默认复现会校验原始文件、运行数值检查并输出 11 张 PDF。打开终端显示的 runs 子目录，在 research/figures 下查看结果。每次运行都创建新副本，可按需清理 runs。

## 如何查看结果

- 从 [图 9 数据](research/new/edges_summary.csv) 读取 pair 列，乘 100 得到百分数。固定相位与局部对比度，改变振幅尺度后，八邻域首次配对抵消比例从 36.47% 降至 24.30%。
- [方向判别表](research/new/sign.csv) 中 wrong_per_input 以全部输入为分母，wrong_per_decision 以实际作出判断的样本为分母。接近平衡时尤其需要同时关注覆盖率。
- 把 figures 换成 `extended --workers 4` 可额外重算新实验。历史异频模拟需另按 [基线说明](research/baseline/README.txt) 在 Linux 下编译运行。请在副本中操作，保留 research 原始文件。

## 许可与引用

- 原创 Python、C++ 源码、测试、构建及自动化脚本和工作流配置采用 [Apache License 2.0](LICENSE)。项目署名见 [NOTICE](NOTICE)。
- 两个研究子目录中的原创模拟输出与数值结果表采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。具体范围及例外见[数据与图表许可](DATA_LICENSE.md)。
- 上述授权不涵盖已生成的图表、论文及说明文档。第三方材料沿用原许可。

学术使用时建议按 [CITATION.cff](CITATION.cff) 引用软件，并注明使用的版本或提交编号。

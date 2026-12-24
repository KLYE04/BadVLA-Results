# BadVLA · LIBERO-Goal 统计复核

对应《机器学习》期末报告第 4、5 节。使用 Python 3.8 或更高版本，无需 GPU 或第三方包。在项目目录运行

```bash
python analysis.py
```

将终端输出与 [analysis.txt](analysis.txt) 对照。脚本仅复核汇总统计，不执行模型训练或仿真。

## 数据与结果

- [results_summary.csv](results_summary.csv) 按原始模型对照、主评测、尺度补充实验的顺序列出七组数据。脚本按行序读取，请保留原顺序。
- [tasks.csv](tasks.csv) 列出正常输入下 10 项任务各 50 回合的结果。失败次数最多的三项合计占 21/30。
- 主评测每条件 500 回合，原始模型对照每条件 50 回合。95.9% 是以小样本对照估算的 ASR。两模型的成功率降幅相差 92 个百分点，不能解释为逐回合配对的新增失败率。
- 补充实验每档 50 回合。等权统计为 34.0%，2:1:1 加权为 50.5%。后者仅演示权重影响，没有新增实验。

![图 1 不同尺度下的任务成功率](figure1.png)

研究背景见 [Zhou 等，NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/file/b94925a92f2271cd60c9f3f7a7d366fe-Paper-Conference.pdf)。

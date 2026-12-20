# ai-business-decision-assistant

# AI 企业经营决策助手

一个面向初创企业的经营决策辅助原型。用户可以输入企业经营数据、选择经营策略并说明决策理由，系统根据现有信息生成初步分析，帮助识别潜在收益、主要风险、缺失数据和下一步实验方向。

## 项目背景

初创企业在资源有限的情况下，经常需要决定下一笔预算应该投入到哪里。

例如：应该增加营销预算、改善产品体验、调整定价，还是先进行用户调研？

本项目尝试将经营数据与结构化分析结合，为这类决策提供辅助参考。

## 当前功能

- 输入注册用户数、付费用户数、月运营成本和剩余现金
- 自动计算付费转化率和现金可支撑月数
- 提供四种经营策略供用户选择
- 接收用户填写的决策理由
- 生成包含潜在收益、风险、缺失数据和建议实验的分析报告

## 技术栈

- Python
- Streamlit
- Requests（计划用于后续模型 API 接入）

## 本地运行

### 1. 克隆项目

```bash
git clone https://github.com/igarashikei-41/ai-business-decision-assistant.git
cd ai-business-decision-assistant
```

### 2. 创建虚拟环境

```bash
python -m venv .venv
```

Windows PowerShell：

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux：

```bash
source .venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 启动应用

```bash
streamlit run app.py
```

浏览器打开：

http://localhost:8501

## 数据说明

当前版本使用虚构的模拟经营数据，不连接真实企业数据库。

## 当前限制

- 当前分析由预设规则生成，尚未接入真实大语言模型。
- 分析结论依赖用户输入，缺少真实用户行为、获客成本和毛利率等数据。
- 输出仅用于辅助讨论，不应直接作为经营决策依据。

## 后续迭代方向

- 接入大语言模型 API，生成更具上下文理解能力的分析报告
- 记录模型调用、Token 消耗和 API 成本
- 增加人工审核与分析结果反馈机制
- 引入历史经营数据，支持不同策略的效果对比

# AI Business Analyst 商业分析助手 (RAG)  

An AI-powered business analysis assistant that automatically generates structured reports from raw datasets using LLMs and Retrieval-Augmented Generation (RAG).  
基于大语言模型（LLM）与检索增强生成（RAG）的 AI 商业分析助手，可从原始数据自动生成结构化商业分析报告。

---

## Overview｜项目简介

This project simulates a real-world AI product that enables users to upload data, analyze patterns, retrieve business knowledge, and generate structured reports automatically.  
本项目模拟一个真实AI产品，帮助用户上传数据、自动分析数据结构、检索商业知识，并生成结构化分析报告。

The system integrates data processing, retrieval, and large language models into a unified end-to-end workflow.  
系统将数据处理、知识检索与大语言模型整合为完整端到端流程。

---

## Key Features｜核心功能

### Automated Data Analysis｜自动数据分析  
Automatically summarizes dataset structure, including row count, column types, missing values, and statistical distributions.  
自动分析数据结构，包括行数、字段类型、缺失值以及统计分布。

---

### RAG-based Knowledge Retrieval｜基于RAG的知识检索  
Builds a custom business knowledge base covering funnel analysis, retention analysis, user segmentation, and key business metrics.  
构建商业分析知识库，包括漏斗分析、留存分析、用户分群和核心业务指标。

Retrieves relevant context using embedding and vector search to enhance analysis quality.  
通过向量检索引入相关知识，提高分析结果的专业性。

---

### LLM-powered Report Generation｜LLM报告生成  
Combines data summary, user questions, and retrieved knowledge to generate structured business reports.  
融合数据摘要、用户问题与知识库内容，生成结构化商业分析报告。

Outputs include:  
数据输出包括：

- Data Overview｜数据概览  
- Key Findings｜核心发现  
- Business Issues｜业务问题  
- Recommendations｜优化建议  
- Next-Step Analyses｜后续分析方向  

---

### Visualization｜数据可视化  
Provides distribution charts for numeric and categorical variables to improve interpretability.  
提供数值分布和类别分布图，提升分析可解释性。

---

### Interactive UI｜交互界面  
Built with Streamlit, enabling a full workflow from data upload to report generation.  
基于 Streamlit 构建，实现从数据上传到报告生成的完整流程。

---

## System Architecture｜系统架构

User uploads data and inputs a question → system processes data → retrieves relevant knowledge → constructs prompt → generates report using LLM.  
用户上传数据并输入问题 → 系统分析数据 → 检索相关知识 → 构建Prompt → 调用大模型生成报告。

---

## Tech Stack｜技术栈

Python  
pandas / numpy（数据处理）  
sentence-transformers（文本向量化）  
FAISS（向量检索）  
OpenAI API（大模型生成）  
Streamlit（前端界面）  

---

## Project Structure｜项目结构

Core modules include data processing, retrieval system, prompt construction, and report generation components.  
项目由数据分析模块、RAG检索模块、Prompt构建模块和报告生成模块组成。

---

## Example Use Case｜使用场景

Upload an e-commerce dataset and request analysis on business opportunities or potential issues.  
上传电商数据，并请求系统分析业务机会或潜在问题。

The system generates a consulting-style report automatically.  
系统自动生成类似咨询报告的分析结果。

---

## Why RAG?｜为什么使用RAG

Pure LLM outputs may be generic or inaccurate.  
纯大模型输出可能泛化或产生幻觉。

RAG improves results by grounding responses in domain knowledge and structured frameworks.  
RAG通过引入专业知识与分析框架，提高结果的准确性与业务相关性。

---

## Future Improvements｜未来优化方向

Support for multiple data formats  
时间序列分析能力增强  
自动识别业务分析场景  
增强数据可视化能力  
支持多轮交互式分析  

---

## Author｜作者

Xinyi Wu    

---

## Notes｜说明

This project is designed as an AI product prototype emphasizing real-world usability, product thinking, and the integration of LLM, data analysis, and retrieval systems.  
本项目为AI产品原型，重点在于真实业务场景、产品思维以及LLM与数据分析能力的结合

# NLP 句法分析演示应用

这是一个使用 Streamlit 构建的自然语言处理句法分析 Web 应用，可以同时展示依存句法树和成分句法树。

## 功能特点

- 🔗 **依存句法分析**: 使用 spaCy 和 displaCy 渲染精美的 SVG 依存句法树
- 🌲 **成分句法分析**: 使用 Berkeley Neural Parser (benepar) 和 svgling 渲染成分句法树
- 📝 文本格式的成分句法树展示
- 🚀 自动下载所需的语言模型

## 安装步骤

1. 安装 Python 依赖：
```bash
pip install -r requirements.txt
```

2. 运行应用：
```bash
streamlit run app.py
```

## 使用说明

1. 应用启动后，会自动在浏览器中打开
2. 在顶部输入框中输入要分析的句子（默认句子："The boy saw the man with the telescope."）
3. 左侧显示依存句法树，右侧显示成分句法树
4. 页面底部还会显示文本格式的成分句法树

## 技术栈

- **Streamlit**: Web 应用框架
- **spaCy**: 依存句法分析
- **benepar**: 成分句法分析 (Berkeley Neural Parser)
- **svgling**: 成分句法树 SVG 渲染
- **nltk**: 句法树处理工具


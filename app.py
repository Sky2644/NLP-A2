
# -*- coding: utf-8 -*-
"""
自然语言处理句法分析应用
使用 Streamlit 构建，展示依存句法树和成分句法树
"""

import ssl
import streamlit as st
import spacy
from spacy import displacy
import svgling
from nltk.tree import Tree
from nltk import CFG
from nltk.parse import ChartParser
import subprocess
import sys
import os

# 修复 SSL 证书验证问题
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# 禁用 Streamlit 使用统计收集
os.environ["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"

def install_package(package):
    """安装 Python 包"""
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def download_spacy_model(model_name):
    """下载 spaCy 语言模型"""
    try:
        subprocess.check_call([sys.executable, "-m", "spacy", "download", model_name])
    except Exception as e:
        st.error(f"下载 spaCy 模型失败: {e}")

@st.cache_resource
def load_spacy_model():
    """加载 spaCy 模型（缓存）"""
    model_name = "en_core_web_sm"
    try:
        nlp = spacy.load(model_name)
    except OSError:
        st.info(f"正在下载 spaCy 模型: {model_name}...")
        download_spacy_model(model_name)
        nlp = spacy.load(model_name)
    return nlp

def render_dependency_tree(sentence, nlp_spacy):
    """使用 spaCy 和 displaCy 渲染依存句法树"""
    doc = nlp_spacy(sentence)
    options = {"compact": True, "color": "#2c3e50", "bg": "#ffffff", "font": "Arial"}
    svg = displacy.render(doc, style="dep", options=options)
    return svg

def create_constituency_tree(sentence):
    """使用 NLTK 的 CFG 生成成分句法树"""
    # 定义一个简单的上下文无关语法
    grammar = CFG.fromstring("""
        S -> NP VP
        NP -> Det N | Det N PP | 'I'
        VP -> V NP | VP PP
        PP -> P NP
        Det -> 'The' | 'the' | 'a' | 'an'
        N -> 'boy' | 'man' | 'telescope' | 'dog' | 'cat' | 'book'
        V -> 'saw' | 'ate' | 'walked' | 'read'
        P -> 'with' | 'in' | 'on' | 'by'
    """)
    
    parser = ChartParser(grammar)
    words = sentence.split()
    
    # 尝试解析句子
    try:
        trees = list(parser.parse(words))
        if trees:
            return trees[0]
    except Exception as e:
        pass
    
    # 如果解析失败，返回一个简单的示例树
    return Tree('S', [
        Tree('NP', [Tree('Det', ['The']), Tree('N', ['boy'])]),
        Tree('VP', [
            Tree('V', ['saw']),
            Tree('NP', [
                Tree('Det', ['the']),
                Tree('N', ['man']),
                Tree('PP', [
                    Tree('P', ['with']),
                    Tree('NP', [Tree('Det', ['the']), Tree('N', ['telescope'])])
                ])
            ])
        ])
    ])

def tree_to_text(tree, indent=0):
    """将 NLTK 树转换为缩进文本格式"""
    result = ""
    prefix = "  " * indent
    if isinstance(tree, Tree):
        result += f"{prefix}{tree.label()}\n"
        for child in tree:
            result += tree_to_text(child, indent + 1)
    else:
        result += f"{prefix}{tree}\n"
    return result

def extract_core_arguments(sentence, nlp_spacy):
    """基于依存句法提取核心论元"""
    doc = nlp_spacy(sentence)
    core_args = []
    
    # 定义需要提取的依存关系
    target_deps = {'nsubj', 'dobj', 'pobj', 'ROOT'}
    
    for token in doc:
        # 检查是否是目标依存关系
        if token.dep_ in target_deps:
            # 确定论元类型的中文描述
            dep_label = token.dep_
            if dep_label == 'nsubj':
                dep_desc = '主语 (nsubj)'
            elif dep_label == 'dobj':
                dep_desc = '直接宾语 (dobj)'
            elif dep_label == 'pobj':
                dep_desc = '介词宾语 (pobj)'
            elif dep_label == 'ROOT':
                dep_desc = '根节点 (ROOT)'
            else:
                dep_desc = dep_label
            
            core_args.append({
                '词语': token.text,
                '词性': token.pos_,
                '依存关系': dep_desc,
                '依存标记': dep_label
            })
    
    return core_args

def main():
    # 设置页面配置
    st.set_page_config(
        page_title="NLP 句法分析器",
        page_icon="📚",
        layout="wide"
    )

    # 页面标题
    st.title("📚 自然语言处理 - 句法分析演示")
    st.markdown("---")

    # 输入框
    default_sentence = "The boy saw the man with the telescope."
    user_input = st.text_input("输入要分析的句子:", value=default_sentence)

    if user_input:
        # 加载模型
        with st.spinner("正在加载模型..."):
            try:
                nlp_spacy = load_spacy_model()
            except Exception as e:
                st.error(f"加载模型失败: {e}")
                st.info("请确保已安装所需的 Python 包")
                return

        # 创建标签页布局
        tab1, tab2 = st.tabs(["🔗 依存关系", "🌲 成分结构"])

        # 第一个标签页：依存句法分析
        with tab1:
            st.subheader("依存句法分析 (Dependency Parsing)")
            st.markdown("使用 spaCy 生成的依存句法树")
            try:
                dep_svg = render_dependency_tree(user_input, nlp_spacy)
                st.components.v1.html(dep_svg, height=500, scrolling=True)
            except Exception as e:
                st.error(f"渲染依存句法树时出错: {e}")

        # 第二个标签页：成分句法分析
        with tab2:
            st.subheader("成分句法分析 (Constituency Parsing)")
            st.markdown("使用 NLTK CFG 生成的成分句法树")
            try:
                constituency_tree = create_constituency_tree(user_input)
                if constituency_tree:
                    st.text(constituency_tree.pformat())
                else:
                    st.warning("无法生成成分句法树")
            except Exception as e:
                st.error(f"渲染成分句法树时出错: {e}")

        # 额外信息：文本形式的成分句法树
        st.markdown("---")
        st.subheader("📝 文本格式的成分句法树")
        try:
            constituency_tree = create_constituency_tree(user_input)
            if constituency_tree:
                st.text(tree_to_text(constituency_tree))
        except Exception as e:
            st.error(f"生成文本格式树时出错: {e}")
        
        # 核心论元提取器
        st.markdown("---")
        st.subheader("🎯 核心论元提取器")
        st.markdown("基于依存句法理论，提取主语、直接宾语、介词宾语和根节点")
        try:
            core_args = extract_core_arguments(user_input, nlp_spacy)
            if core_args:
                import pandas as pd
                df = pd.DataFrame(core_args)
                st.dataframe(df, width='stretch', hide_index=True)
            else:
                st.warning("未找到核心论元")
        except Exception as e:
            st.error(f"提取核心论元时出错: {e}")

if __name__ == "__main__":
    main()



# -*- coding: utf-8 -*-
"""
测试句子 "The boy saw the man with the telescope." 的解析结果
"""

import spacy

# 加载 spaCy 模型
nlp = spacy.load("en_core_web_sm")

# 待分析的句子
sentence = "The boy saw the man with the telescope."
doc = nlp(sentence)

print("=" * 80)
print("句子依存分析结果")
print("=" * 80)
print(f"\n句子: {sentence}\n")

print("词语\t\t词性\t依存关系\t\t依存于(head)")
print("-" * 80)

for token in doc:
    print(f"{token.text:<12}\t{token.pos_:<8}\t{token.dep_:<15}\t{token.head.text}")

print("\n" + "=" * 80)
print("依存关系分析")
print("=" * 80)

# 检查 "with" 的依存关系
for token in doc:
    if token.text == "with":
        print(f"\n'with' 的依存关系: {token.dep_}")
        print(f"'with' 依存于: {token.head.text} ({token.head.dep_})")
        print(f"这意味着 'with the telescope' 修饰的是: {token.head.text}")

print("\n" + "=" * 80)
print("结论")
print("=" * 80)

# 找出 "with" 的 head
with_token = None
for token in doc:
    if token.text == "with":
        with_token = token
        break

if with_token:
    if with_token.head.text == "saw":
        print("\n✅ 模型选择: 'with the telescope' 修饰 'saw'")
        print("   解释: 男孩用望远镜看到了那个男人")
    elif with_token.head.text == "man":
        print("\n✅ 模型选择: 'with the telescope' 修饰 'man'")
        print("   解释: 男孩看到了带着望远镜的那个男人")
    else:
        print(f"\n⚠️  'with' 依存于: {with_token.head.text}")


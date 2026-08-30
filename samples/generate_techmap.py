#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
重新生成「技术路线代际谱系」SVG —— industry-chain-investing 技术路线谱系模块。
读取同目录 .dot 源文件，用 Graphviz dot 引擎渲染为矢量 SVG。

依赖：Graphviz（命令行 dot 需在 PATH）
  Windows: winget install Graphviz.Graphviz
  macOS:   brew install graphviz
  Linux:   sudo apt install graphviz

用法：python generate_techmap.py [输入.dot] [输出.svg]
"""
import os
import sys
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DOT = os.path.join(HERE, "光模块-tech-lineage.dot")
DEFAULT_SVG = os.path.join(HERE, "光模块-技术路线谱系.svg")


def find_dot():
    exe = shutil.which("dot")
    if exe:
        return exe
    for cand in (r"C:\Program Files\Graphviz\bin\dot.exe",
                 r"C:\Program Files (x86)\Graphviz\bin\dot.exe"):
        if os.path.exists(cand):
            return cand
    return None


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DOT
    out = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_SVG
    dot = find_dot()
    if not dot:
        sys.exit("未找到 Graphviz dot —— 请先安装：winget install Graphviz.Graphviz")
    if not os.path.exists(src):
        sys.exit(f"找不到源文件：{src}")
    subprocess.run([dot, "-Tsvg", src, "-o", out], check=True)
    print(f"已生成矢量谱系图：{out}（引擎：{dot}）")


if __name__ == "__main__":
    main()

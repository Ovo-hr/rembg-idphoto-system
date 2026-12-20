# rembg-idphoto-system
基于 rembg 的批量证件照抠图与背景替换系统（二次开发）

## 项目简介
本项目基于开源项目 rembg 进行二次开发，实现批量证件照抠图、一寸照尺寸裁切，以及白、蓝、红三种底色自动替换，并通过 OpenCV 窗口预览处理结果。

- 官方 rembg：https://github.com/danielgatis/rembg
- 本项目地址：https://github.com/Ovo-hr/rembg-idphoto-system

## 功能
- 批量读取 input 文件夹中的图片
- 使用 u2netp 模型进行人像抠图
- 等比缩放并居中裁切为一寸照（295 × 413，300 dpi）
- 生成白、蓝、红三种底色证件照
- 保存到 output 文件夹
- 使用 OpenCV 独立窗口预览结果

## 环境
- Windows 11
- Python 3.11（conda 环境 rembg_idphoto）
- rembg
- Pillow
- opencv-python
- numpy

## 安装
```bat
conda activate rembg_idphoto
pip install rembg
pip install pillow
pip install opencv-python
pip install numpy

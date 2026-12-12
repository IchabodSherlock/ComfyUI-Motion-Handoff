# 按剪辑出点取动作接续

[English](README.en.md) · MIT

递物、转身等动作接镜时，同时取运动来向和真实末帧，不用锐度替剪辑选帧。

## 使用

按播放顺序输入同一个 Take 的 IMAGE 帧序列，in_frame 在本次剪点之后或等于本镜入点，out_exclusive 是不包含的出点（-1 表示末尾），默认回取 9 帧。anchor 接支持的第 0 帧引导，motion_reference 接实际视频参考图像序列口。

## 安装和自测

在 ComfyUI 的 `custom_nodes` 目录执行：

```sh
git clone https://github.com/IchabodSherlock/ComfyUI-Motion-Handoff.git
```

重启空闲的 ComfyUI，在 `shot tools` 分类查找。在同一 Python 环境进入本仓库执行 `python smoke_test.py`，只用合成数据，不需要模型或网络。

## 边界

本机测试的 MiniMax H3 Ref2VA 实现会把视频参考从尾部截到 5、22、39……帧。需要保住剪点时，请把 context_frames 设为能完整取到的档位，例如 22；不要把 9 帧交给模型后假定最后一帧仍在视频参考内。真正的接续还要对照模型第 0 帧引导。不适用于所有模型。

不含音频，不重排或造帧，不检测硬切；不能跨切，也不适合反打。短窗口实际可用长度不足两帧时报错。不是运动延伸模型，不保证后段动作接得住。

本工具为解决制作中的具体问题而整理，不主张首创。无云端调用、人物素材或项目配置。

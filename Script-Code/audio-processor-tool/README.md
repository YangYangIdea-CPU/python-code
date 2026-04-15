# 前提准备

推荐使用Windows自带录音软件录制音频。Windows10.

## 录音时

我在录音时一般喜欢把word里的内容复制到txt文本中，这也是很重要的。同时要一行一行读。读完一行就结束录音。因为在用python重命名时，如果发生串行，那么就影响很大。

如下图。

![image-20250821212701609](README.assets/image-20250821212701609.png)

在这里，可以检查自己有没有读错。

第三行的文本内容`需要在未来的行政法规中得到明确界定`应该对应`录音(3)`文件。

![image-20250821213420304](README.assets/image-20250821213420304.png)

## 录音后

录完音后，打开录音的保存文件，修改`录音.m4a`文件，修改成`录音(1).m4a`。因为我要让python可以按照1,2,3,4,5...的顺序读取文件。

![image-20250821210558141](README.assets/image-20250821210558141.png)

然后打开录音保存的目录。

为了防止意外发生，把所有文件全选移动到项目根目录下的`input_dir`目录下面。同时还有 文本文件。

# 环境搭建

```bash
conda create -n audio_annotation python=3.9
conda activate audio_annotation
pip install -r requirements.txt
```

这里还需要下载一个软件ffmpag，需要环境配置。完成后在命令行执行命令

```bash
ffmpeg -version
```

结果如下

![image-20250821215335368](README.assets/image-20250821215335368.png)

# 运行程序

程序的主入口在项目根目录下的`audio_processor/app.py`文件，


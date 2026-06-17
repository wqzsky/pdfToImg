# PDF转图片工具 EXE版

这个版本的目标是：最终用户只拿一个 `PdfToImages.exe`，不用安装 Python，不用安装 Poppler，也不用下载 `pdftoppm.exe`。

## 给最终用户

只需要双击：

```text
PdfToImages.exe
```

然后：

1. 点击 `选择PDF`。
2. 选择输出目录。
3. 点击 `开始转换`。

输出结果：

```text
输出目录
└─ PDF文件名
   ├─ page-001.png
   ├─ page-002.png
   └─ page-003.png
```

默认清晰度是 `200 DPI`，也可以在界面里选择 `150 / 200 / 300 DPI`。

## 给打包人员

打包 EXE 需要在 Windows 电脑上做一次。

准备：

- Windows 10 或 Windows 11
- Python 3.10 或以上
- 能访问 pip 下载依赖

操作：

1. 双击 `build-exe.bat`。
2. 等待完成。
3. 生成文件在：

```text
dist\PdfToImages.exe
```

最终只需要把 `dist\PdfToImages.exe` 发给用户。

## 没有 Windows 电脑时

可以使用 GitHub Actions 自动打包。

查看上一级目录的：

```text
GITHUB_ACTIONS_BUILD_CN.md
```

## 说明

- EXE 内部使用 PyMuPDF 渲染 PDF。
- 不依赖 `pdftoppm.exe`。
- 不依赖 Poppler。
- 不需要管理员权限。
- 用户选择多个 PDF 时，会逐个转换。

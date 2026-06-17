from pathlib import Path
import threading
import traceback
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

try:
    import fitz
except Exception:
    fitz = None


APP_TITLE = "PDF转图片工具"
DEFAULT_DPI = 200


class PdfToImagesApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("720x520")
        self.root.minsize(640, 460)

        self.pdf_files = []
        self.output_dir = tk.StringVar(value=str(Path.cwd() / "output"))
        self.dpi = tk.IntVar(value=DEFAULT_DPI)
        self.busy = False

        self.build_ui()

    def build_ui(self):
        main = ttk.Frame(self.root, padding=16)
        main.pack(fill=tk.BOTH, expand=True)

        file_row = ttk.Frame(main)
        file_row.pack(fill=tk.X)

        ttk.Button(file_row, text="选择PDF", command=self.choose_pdfs).pack(side=tk.LEFT)
        ttk.Button(file_row, text="清空", command=self.clear_pdfs).pack(side=tk.LEFT, padx=(8, 0))

        output_row = ttk.Frame(main)
        output_row.pack(fill=tk.X, pady=(12, 0))
        ttk.Label(output_row, text="输出目录").pack(side=tk.LEFT)
        ttk.Entry(output_row, textvariable=self.output_dir).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=8)
        ttk.Button(output_row, text="选择", command=self.choose_output_dir).pack(side=tk.LEFT)

        option_row = ttk.Frame(main)
        option_row.pack(fill=tk.X, pady=(12, 0))
        ttk.Label(option_row, text="清晰度").pack(side=tk.LEFT)
        dpi_box = ttk.Combobox(option_row, textvariable=self.dpi, width=10, state="readonly")
        dpi_box["values"] = (150, 200, 300)
        dpi_box.pack(side=tk.LEFT, padx=8)
        ttk.Label(option_row, text="DPI").pack(side=tk.LEFT)

        self.convert_button = ttk.Button(option_row, text="开始转换", command=self.start_convert)
        self.convert_button.pack(side=tk.RIGHT)

        ttk.Label(main, text="待转换PDF").pack(anchor=tk.W, pady=(16, 4))
        list_frame = ttk.Frame(main)
        list_frame.pack(fill=tk.BOTH, expand=True)

        self.file_list = tk.Listbox(list_frame, height=8)
        self.file_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.file_list.yview)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.file_list.configure(yscrollcommand=scroll.set)

        self.progress = ttk.Progressbar(main, mode="determinate")
        self.progress.pack(fill=tk.X, pady=(12, 0))

        ttk.Label(main, text="运行日志").pack(anchor=tk.W, pady=(12, 4))
        log_frame = ttk.Frame(main)
        log_frame.pack(fill=tk.BOTH, expand=True)

        self.log_text = tk.Text(log_frame, height=8, wrap=tk.WORD)
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        log_scroll = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        log_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.log_text.configure(yscrollcommand=log_scroll.set)

        self.log("选择一个或多个PDF，然后点击“开始转换”。")

    def choose_pdfs(self):
        files = filedialog.askopenfilenames(
            title="选择PDF文件",
            filetypes=[("PDF文件", "*.pdf"), ("所有文件", "*.*")]
        )
        if files:
            for file_name in files:
                path = str(Path(file_name))
                if path not in self.pdf_files:
                    self.pdf_files.append(path)
            self.refresh_file_list()

    def clear_pdfs(self):
        if self.busy:
            return
        self.pdf_files = []
        self.refresh_file_list()

    def choose_output_dir(self):
        path = filedialog.askdirectory(title="选择输出目录")
        if path:
            self.output_dir.set(path)

    def refresh_file_list(self):
        self.file_list.delete(0, tk.END)
        for path in self.pdf_files:
            self.file_list.insert(tk.END, path)

    def log(self, message):
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()

    def start_convert(self):
        if self.busy:
            return
        if fitz is None:
            messagebox.showerror("缺少组件", "程序缺少PDF渲染组件。请使用打包后的完整EXE。")
            return
        if not self.pdf_files:
            messagebox.showwarning("未选择PDF", "请先选择一个或多个PDF文件。")
            return

        output_root = Path(self.output_dir.get()).expanduser()
        if not str(output_root).strip():
            messagebox.showwarning("未选择输出目录", "请先选择输出目录。")
            return

        self.busy = True
        self.convert_button.configure(state=tk.DISABLED)
        self.progress.configure(value=0, maximum=len(self.pdf_files))

        worker = threading.Thread(target=self.convert_all, args=(output_root,), daemon=True)
        worker.start()

    def convert_all(self, output_root):
        success = 0
        failed = 0
        try:
            output_root.mkdir(parents=True, exist_ok=True)
            for index, pdf_path in enumerate(self.pdf_files, start=1):
                try:
                    self.convert_one(Path(pdf_path), output_root)
                    success += 1
                except Exception as exc:
                    failed += 1
                    self.log(f"[失败] {pdf_path}")
                    self.log(str(exc))
                    self.log(traceback.format_exc())
                self.root.after(0, self.progress.configure, {"value": index})

            self.log("")
            self.log(f"完成。成功 {success} 个，失败 {failed} 个。")
            self.log(f"输出目录：{output_root}")
            if failed == 0:
                self.root.after(0, messagebox.showinfo, "转换完成", f"已完成转换。\n输出目录：{output_root}")
            else:
                self.root.after(0, messagebox.showwarning, "部分失败", f"成功 {success} 个，失败 {failed} 个。\n请查看运行日志。")
        finally:
            self.busy = False
            self.root.after(0, self.convert_button.configure, {"state": tk.NORMAL})

    def convert_one(self, pdf_path, output_root):
        if not pdf_path.exists():
            raise FileNotFoundError(f"文件不存在：{pdf_path}")
        if pdf_path.suffix.lower() != ".pdf":
            raise ValueError(f"不是PDF文件：{pdf_path}")

        safe_name = self.safe_dir_name(pdf_path.stem)
        out_dir = output_root / safe_name
        out_dir.mkdir(parents=True, exist_ok=True)

        self.log("")
        self.log(f"[开始] {pdf_path.name}")
        self.log(f"输出：{out_dir}")

        for old_file in out_dir.glob("page-*.png"):
            old_file.unlink()

        zoom = self.dpi.get() / 72.0
        matrix = fitz.Matrix(zoom, zoom)

        with fitz.open(str(pdf_path)) as doc:
            total = doc.page_count
            self.log(f"页数：{total}")
            for page_index in range(total):
                page = doc.load_page(page_index)
                pix = page.get_pixmap(matrix=matrix, alpha=False)
                out_file = out_dir / f"page-{page_index + 1:03d}.png"
                pix.save(str(out_file))
                if (page_index + 1) % 5 == 0 or page_index + 1 == total:
                    self.log(f"已转换 {page_index + 1}/{total} 页")

        self.log(f"[成功] {pdf_path.name}")

    @staticmethod
    def safe_dir_name(name):
        invalid = '<>:"/\\|?*'
        result = "".join("_" if char in invalid else char for char in name).strip()
        return result or "pdf-output"


def main():
    root = tk.Tk()
    style = ttk.Style(root)
    if "vista" in style.theme_names():
        style.theme_use("vista")
    app = PdfToImagesApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

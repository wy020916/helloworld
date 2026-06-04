# Hello World CI/CD

这是题目3“搭建一个简单的 CI/CD”的真实可运行项目。

## 项目结构

```text
.github/workflows/main.yml
app/main.py
tests/test_main.py
requirements.txt
README.md
```

## 本地运行

```bash
pip install -r requirements.txt
python app/main.py
python -m pytest -q
```

## GitHub Actions

将本项目的所有文件直接放到 GitHub 仓库根目录。每次 push 到 main 分支后，GitHub Actions 会自动执行测试。

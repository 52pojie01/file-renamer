# 📁 File Renamer

批量文件重命名工具，支持正则匹配。

## 使用

```bash
# 预览模式
python3 renamer.py ./photos ".jpg" ".png" -n

# 实际重命名
python3 renamer.py ./docs "报告" "report"

# 递归子目录
python3 renamer.py ./data "\s+" "_" -r
```

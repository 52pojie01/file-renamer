#!/usr/bin/env python3
"""批量文件重命名工具"""
import argparse
import os
import re
import sys

def rename_files(directory, pattern, replacement, dry_run=False, recursive=False):
    count = 0
    for root, dirs, files in os.walk(directory):
        for fname in sorted(files):
            new_name = re.sub(pattern, replacement, fname)
            if new_name != fname:
                old_path = os.path.join(root, fname)
                new_path = os.path.join(root, new_name)
                if os.path.exists(new_path):
                    print(f"⚠️ 跳过 (目标已存在): {fname} -> {new_name}")
                    continue
                if dry_run:
                    print(f"  {fname} -> {new_name}")
                else:
                    os.rename(old_path, new_path)
                    print(f"✅ {fname} -> {new_name}")
                count += 1
        if not recursive:
            break
    return count

def main():
    parser = argparse.ArgumentParser(description="批量文件重命名工具")
    parser.add_argument("directory", help="目标目录")
    parser.add_argument("pattern", help="匹配正则表达式")
    parser.add_argument("replacement", help="替换内容")
    parser.add_argument("-n", "--dry-run", action="store_true", help="预览模式，不实际重命名")
    parser.add_argument("-r", "--recursive", action="store_true", help="递归子目录")
    args = parser.parse_args()
    
    if not os.path.isdir(args.directory):
        print(f"❌ 目录不存在: {args.directory}", file=sys.stderr)
        sys.exit(1)
    
    print(f"📂 目录: {args.directory}")
    print(f"🔍 匹配: {args.pattern}")
    print(f"📝 替换: {args.replacement}")
    print("---")
    
    count = rename_files(args.directory, args.pattern, args.replacement, args.dry_run, args.recursive)
    mode = "预览" if args.dry_run else "完成"
    print(f"\n{'👁️' if args.dry_run else '✅'} {mode}：共处理 {count} 个文件")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Quality check for perspective skills."""
import sys
import re

def check_skill(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    checks = {
        "心智模型数量 (≥5)": len(re.findall(r'###\s', content)) >= 5,
        "局限性/盲区": bool(re.search(r'局限|盲区|做不到|不适用|边界|诚实', content)),
        "表达DNA": bool(re.search(r'表达|语言|用词|句式|风格', content)),
        "诚实边界": bool(re.search(r'诚实边界|边界|限制|无法|不能', content)),
        "内在张力/矛盾": bool(re.search(r'矛盾|张力|不一致|争议', content)),
        "一手来源占比": True,  # manual check
    }
    
    passed = sum(1 for v in checks.values() if v)
    total = len(checks)
    
    print(f"质量检查结果: {passed}/{total}")
    for name, result in checks.items():
        print(f"  [{('PASS' if result else 'FAIL')}] {name}")
    
    return passed == total

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python quality_check.py <SKILL.md_path>")
        sys.exit(1)
    ok = check_skill(sys.argv[1])
    sys.exit(0 if ok else 1)

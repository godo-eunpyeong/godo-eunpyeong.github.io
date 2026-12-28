#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
고도 은평본점 공식 홈페이지(GitHub Pages 팩)의 사이트 주소를 한 번에 바꾸는 도우미.

현재 주소는 sitemap.xml의 <loc>에서 읽어, 그 주소를 새 주소로 한 번에 바꿉니다.
저장소 주소를 옮길 때 한 번 실행하세요.

예)
  python3 tools/set_site_url.py --base https://my-id.github.io/godo-eunpyeong/
  python3 tools/set_site_url.py --base https://godo.example.com/      (커스텀 도메인)
  python3 tools/set_site_url.py --base https://my-id.github.io/godo-eunpyeong/ --dry-run

바꾸는 파일: index.html, llms.txt, robots.txt, sitemap.xml, README_DEPLOY.md
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGETS = ["index.html", "llms.txt", "robots.txt", "sitemap.xml", "README_DEPLOY.md"]


def current_base() -> str:
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    m = re.search(r"<loc>(.*?)</loc>", sm)
    if not m:
        sys.exit("sitemap.xml에서 <loc>를 찾지 못했습니다.")
    return m.group(1)


def main() -> None:
    ap = argparse.ArgumentParser(description="사이트 기본 주소(base URL) 일괄 변경")
    ap.add_argument("--base", required=True, help="새 기본 주소 (끝에 / 를 붙여 정규화합니다)")
    ap.add_argument("--dry-run", action="store_true", help="파일을 쓰지 않고 바뀔 개수만 출력")
    args = ap.parse_args()

    base = args.base.strip()
    if not base.startswith(("https://", "http://")):
        sys.exit("--base 는 https:// 로 시작해야 합니다.")
    if not base.endswith("/"):
        base += "/"

    old = current_base()
    if old == base:
        print(f"이미 같은 주소입니다: {old}")
        return

    print(f"기존 주소: {old}")
    print(f"새 주소  : {base}")
    total = 0
    for name in TARGETS:
        p = ROOT / name
        text = p.read_text(encoding="utf-8")
        n = text.count(old)
        total += n
        if n and not args.dry_run:
            p.write_text(text.replace(old, base), encoding="utf-8")
        print(f"  {name}: {n}곳")
    print(("(dry-run) " if args.dry_run else "") + f"총 {total}곳 " + ("변경 예정" if args.dry_run else "변경 완료"))


if __name__ == "__main__":
    main()

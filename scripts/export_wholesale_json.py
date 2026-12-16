#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""위탁공급처 단가 엑셀 → GitHub 공개 저장소용 JSON 변환 스크립트

자연성지 위탁판매 도매처 수집 결과(엑셀)를 웹 프로그램(SELLER_AUTO 등)에서
바로 fetch 해 쓸 수 있도록 compact JSON 3종으로 내보낸다.

  latest_prices.json : 전체 유효 행 (기본 55,058행)
  top13_prices.json  : 13대 품목만 (경량)
  vendors.json       : 수집 공급처 목록·요약

사용 예)
  python3 scripts/export_wholesale_json.py \
      --master  "../downloads/위탁공급처_전체_품목별_최저가_통합_2026-12-16.xlsx" \
      --top13   "../downloads/13대품목_공급처별_최저가_정리_2026-12-16.xlsx" \
      --out     . \
      --source-date 2026-12-16

--master / --top13 를 생략하면 아래 DEFAULT_* 경로를 쓴다.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

try:
    import openpyxl
except ImportError:  # pragma: no cover
    sys.exit("openpyxl 이 필요합니다: pip install openpyxl")

KST = ZoneInfo("Asia/Seoul")

DEFAULT_MASTER = "downloads/위탁공급처_전체_품목별_최저가_통합_2026-12-16.xlsx"
DEFAULT_TOP13 = "downloads/13대품목_공급처별_최저가_정리_2026-12-16.xlsx"

# 13대 품목 (엑셀 대표품목 표기와 동일)
TOP13_CATEGORIES = [
    "사과", "당근", "고구마", "감자", "오렌지", "가지", "오이",
    "애호박", "부추", "블루베리", "시래기", "멸치", "진미채",
]

# 전체_품목별_최저가순 시트 컬럼(위치 순서) → JSON 키
ITEM_COLUMNS = [
    ("cat", "대표품목"),
    ("rank", "순위"),
    ("vendor", "공급처"),
    ("platform", "플랫폼"),
    ("name", "품목명"),
    ("opt", "옵션·규격"),
    ("cost", "공급가(원)"),
    ("ship", "배송비(원)"),
    ("total", "실질합계(원)"),
    ("kg", "중량(kg)"),
    ("unit_won", "kg당 단가(원)"),
    ("tax", "과세·면세"),
    ("cutoff", "발주마감"),
    ("status", "상태"),
    ("note", "비고"),
    ("url", "출처URL"),
]

# 공급처별_현황_요약 시트 컬럼(위치 순서) → JSON 키
VENDOR_COLUMNS = [
    ("no", "번호"),
    ("vendor", "공급처"),
    ("platform", "플랫폼"),
    ("status", "수집상태"),
    ("items", "수집 품목수"),
    ("rows", "수집 행수"),
    ("min_cost", "최저 공급가(원)"),
    ("max_cost", "최고 공급가(원)"),
    ("min_unit", "최저 kg단가(원/kg)"),
    ("ship_policy", "배송비"),
    ("tax", "과세·면세"),
    ("cutoff", "발주마감"),
    ("note", "비고"),
    ("bookmark", "북마크 번호"),
    ("url", "URL"),
]

INT_KEYS = {"rank", "cost", "ship", "total", "unit_won", "no", "items", "rows",
            "min_cost", "max_cost", "min_unit"}


def clean(value, key: str):
    """셀 값을 JSON 친화적으로 정리한다. 빈 값은 None."""
    if value is None:
        return None
    if isinstance(value, str):
        value = value.strip()
        if value == "" or value == "-":
            return None
    if key in INT_KEYS:
        if isinstance(value, bool):
            return None
        if isinstance(value, (int, float)):
            return int(round(value))
        text = str(value).replace(",", "").replace("원", "").strip()
        try:
            return int(round(float(text)))
        except ValueError:
            return None
    if key == "kg":
        if isinstance(value, (int, float)):
            return round(float(value), 3)
        text = str(value).replace("kg", "").replace(",", "").strip()
        try:
            return round(float(text), 3)
        except ValueError:
            return None
    return str(value)


def read_sheet_rows(path: str, sheet: str, header_first_cell: str, columns):
    """시트에서 header_first_cell 로 시작하는 헤더 행을 찾아 그 아래를 dict 로 읽는다."""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    if sheet not in wb.sheetnames:
        sys.exit(f"[오류] '{path}' 에 '{sheet}' 시트가 없습니다. 시트 목록: {wb.sheetnames}")
    ws = wb[sheet]

    header_row = None
    for idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
        if row and row[0] and str(row[0]).strip() == header_first_cell:
            header_row = idx
            break
    if header_row is None:
        sys.exit(f"[오류] '{sheet}' 시트에서 헤더 '{header_first_cell}' 행을 찾지 못했습니다.")

    records = []
    for row in ws.iter_rows(min_row=header_row + 1, values_only=True):
        if row is None or all(v is None or str(v).strip() == "" for v in row):
            continue
        rec = {}
        for pos, (key, _label) in enumerate(columns):
            rec[key] = clean(row[pos] if pos < len(row) else None, key)
        # 대표품목(또는 공급처) 이 비면 머리말·안내 행이므로 버린다
        first_key = columns[0][0] if columns[0][0] != "cat" else "cat"
        if not rec.get(first_key):
            continue
        records.append(rec)
    wb.close()
    return records


def dump_json(path: str, payload: dict) -> int:
    """compact JSON 저장 후 바이트 크기 반환."""
    text = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return os.path.getsize(path)


def mb(size: int) -> str:
    return f"{size / (1024 * 1024):.2f} MB"


def main() -> int:
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(description="위탁공급처 단가 엑셀 → JSON 내보내기")
    ap.add_argument("--master", default=os.path.join(here, "..", DEFAULT_MASTER))
    ap.add_argument("--top13", default=os.path.join(here, "..", DEFAULT_TOP13))
    ap.add_argument("--out", default=here, help="JSON 을 저장할 디렉터리 (기본: 저장소 루트)")
    ap.add_argument("--source-date", default=None, help='자료 기준일 YYYY-MM-DD (기본: 오늘 KST)')
    args = ap.parse_args()

    now = datetime.now(KST)
    source_date = args.source_date or now.strftime("%Y-%m-%d")
    updated_at = now.replace(microsecond=0).isoformat()

    # 1) 전체 유효 행
    items = read_sheet_rows(args.master, "전체_품목별_최저가순", "대표품목", ITEM_COLUMNS)
    if not items:
        sys.exit("[오류] 전체_품목별_최저가순 시트에서 유효 행을 읽지 못했습니다.")

    vendors_used = sorted({it["vendor"] for it in items if it.get("vendor")})
    latest = {
        "updated_at": updated_at,
        "source_date": source_date,
        "vendor_count": len(vendors_used),
        "total_count": len(items),
        "items": items,
    }
    size_latest = dump_json(os.path.join(args.out, "latest_prices.json"), latest)

    # 2) 13대 품목만
    top13 = [it for it in items if it.get("cat") in TOP13_CATEGORIES]
    top13_vendors = sorted({it["vendor"] for it in top13 if it.get("vendor")})
    per_cat = {c: sum(1 for it in top13 if it.get("cat") == c) for c in TOP13_CATEGORIES}
    payload_top13 = {
        "updated_at": updated_at,
        "source_date": source_date,
        "vendor_count": len(top13_vendors),
        "total_count": len(top13),
        "items": top13,
    }
    size_top13 = dump_json(os.path.join(args.out, "top13_prices.json"), payload_top13)

    # 3) 공급처 목록·요약
    vendors = read_sheet_rows(args.master, "공급처별_현황_요약", "번호", VENDOR_COLUMNS)
    collected = [v for v in vendors if (v.get("status") or "") == "수집완료"]
    payload_vendors = {
        "updated_at": updated_at,
        "source_date": source_date,
        "vendor_count": len(vendors),
        "collected_count": len(collected),
        "rows_used": len(items),
        "vendors": vendors,
    }
    size_vendors = dump_json(os.path.join(args.out, "vendors.json"), payload_vendors)

    # 4) 13대 품목 워크북과 교차 확인 (있으면)
    if os.path.exists(args.top13):
        wb = openpyxl.load_workbook(args.top13, read_only=True, data_only=True)
        missing = [c for c in TOP13_CATEGORIES if c not in wb.sheetnames]
        if missing:
            print(f"[참고] 13대품목 워크북에 없는 시트: {', '.join(missing)}")
        wb.close()

    print("=== export 완료 ===")
    print(f"updated_at          : {updated_at}")
    print(f"source_date         : {source_date}")
    print(f"latest_prices.json  : {len(items):,}행 · 공급처 {len(vendors_used)}곳 · {mb(size_latest)}")
    print(f"top13_prices.json   : {len(top13):,}행 · 공급처 {len(top13_vendors)}곳 · {mb(size_top13)}")
    print(f"vendors.json        : {len(vendors)}곳(수집완료 {len(collected)}곳) · {mb(size_vendors)}")
    print("13대 품목별 행수    : " + " · ".join(f"{c} {n:,}" for c, n in per_cat.items()))
    print("JSON 필드           : " + ", ".join(k for k, _ in ITEM_COLUMNS))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

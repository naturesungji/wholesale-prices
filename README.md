# 위탁판매 도매처 최신 단가 데이터 (wholesale-prices)

자연성지가 위탁판매(드롭배송) 공급처 126곳에서 수집한 상품 단가를 **JSON 으로 바로 불러 쓸 수 있게** 정리한 공개 저장소입니다.
HTML 프로그램(예: `SELLER_AUTO`)에서 `fetch()` 한 줄로 최신 단가표를 읽어 갈 수 있습니다.

- 자료 기준일: **2026-12-28** (18:59 KST 훈이농장 구글시트 고구마 74행 추가 반영 — 한섬누리 18:49·프링스로지스 18:26 추가)
- 유효 데이터: **62,838행** / 수집 완료 공급처 **126곳** (북마크 136개 + 누락 구글시트 4곳 + 누락 어드민플러스 1곳 + 발주오라 12곳·어드민플러스 4곳 중 수집 완료분 · 2026-12-28 프링스로지스 291행·한섬누리 11행·훈이농장(구글시트) 고구마 74행 추가)
- 갱신 방식: 새 엑셀이 나오면 아래 [다시 내보내기](#다시-내보내기) 스크립트를 실행해 덮어쓰기

## Raw URL (프로그램에서 바로 불러오기)

| 파일 | 내용 | 크기 | 행 수 |
|---|---|---|---|
| [`latest_prices.json`](https://raw.githubusercontent.com/naturesungji/wholesale-prices/main/latest_prices.json) | 전체 유효 단가 | 약 29.1 MB | 62,838 |
| [`top13_prices.json`](https://raw.githubusercontent.com/naturesungji/wholesale-prices/main/top13_prices.json) | 13대 품목만 (경량) | 약 9.0 MB | 19,603 |
| [`vendors.json`](https://raw.githubusercontent.com/naturesungji/wholesale-prices/main/vendors.json) | 공급처 목록·요약 | 약 92 KB | 145곳(수집완료 126곳) |

```
https://raw.githubusercontent.com/naturesungji/wholesale-prices/main/latest_prices.json
https://raw.githubusercontent.com/naturesungji/wholesale-prices/main/top13_prices.json
https://raw.githubusercontent.com/naturesungji/wholesale-prices/main/vendors.json
```

## JSON 스키마

### latest_prices.json / top13_prices.json

```json
{
  "updated_at": "2026-12-16T22:50:10+09:00",
  "source_date": "2026-12-16",
  "vendor_count": 119,
  "total_count": 63339,
  "items": [
    {
      "cat": "사과",
      "rank": 1,
      "vendor": "프리어드",
      "platform": "어드민플러스",
      "name": "★특가★ 햇 부사사과 1kg",
      "opt": null,
      "cost": 3700,
      "ship": 0,
      "total": 3700,
      "kg": 1.0,
      "unit_won": 3700,
      "tax": "비과세",
      "cutoff": null,
      "status": null,
      "note": "배송비: 무료 / 제주도 : 4,000원 추가 / 도서산간 : 7,000원 추가",
      "url": "https://rhdnsl2236.adminplus.co.kr/partner/?mod=product&actpage=prt.list"
    }
  ]
}
```

| 키 | 의미 | 타입 | 비고 |
|---|---|---|---|
| `cat` | 대표품목 | string | 예: `사과`, `당근`. 같은 품목끼리 묶여 있음 |
| `rank` | 순위 | int \| null | 품목 그룹 안에서 **판매중 행만** 매긴 실질합계 오름차순 순위. 품절·판매중단 행은 `null` |
| `vendor` | 공급처 | string | 도매처(판매처) 이름 |
| `platform` | 플랫폼 | string | 예: `어드민플러스`, `자체몰`, `발주모아`, `구글시트` |
| `name` | 품목명 | string | 공급처에 등록된 상품명 원문 |
| `opt` | 옵션·규격 | string \| null | 예: `10kg`, `1kg 5-8과 내외` |
| `cost` | 공급가 | int \| null | 원. 부가세 별도 표기 그대로 |
| `ship` | 배송비 | int \| null | 원. `0`=무료, `null`=미표기·조건부(이때 `total`=공급가만) |
| `total` | 실질합계 | int \| null | `cost + ship` (확인된 배송비만 반영) |
| `kg` | 중량 | float \| null | kg 환산값. 중량 표기가 없는 상품은 `null` |
| `unit_won` | kg당 단가 | int \| null | `total ÷ kg` 반올림. `kg` 가 없으면 `null` |
| `tax` | 과세·면세 | string \| null | 예: `비과세`, `과세`, `면세` |
| `cutoff` | 발주마감 | string \| null | 공급처 원문 표기 그대로 (예: `09:30`) |
| `status` | 상태 | string \| null | `null`=판매중(또는 미표기), 그 외 `품절`·`판매중단` 등 |
| `note` | 비고 | string \| null | 배송비 조건·상품코드·제외 사유 등 원문 |
| `url` | 출처URL | string \| null | 해당 공급처 파트너(관리) 페이지 주소 |

### vendors.json

```json
{
  "updated_at": "2026-12-16T22:50:10+09:00",
  "source_date": "2026-12-16",
  "vendor_count": 142,
  "collected_count": 119,
  "rows_used": 63339,
  "vendors": [
    {
      "no": 1,
      "vendor": "최고집",
      "platform": "자체몰",
      "status": "수집완료",
      "items": 411,
      "rows": 3126,
      "min_cost": 2500,
      "max_cost": 378000,
      "min_unit": 685,
      "ship_policy": "전량 무료(제주 +3,000원 · 도서산간 +6,000원 별도)",
      "tax": "비과세 2537/과세 589",
      "cutoff": "위탁 09:00 / 센터 10:30",
      "note": "12-16 로그인 후 상품 엑셀 전체(3,126옵션)로 비로그인 388행 대체 · 위탁발주 가능",
      "bookmark": "106",
      "url": "https://partner.choigozip.co.kr/"
    }
  ]
}
```

`status`가 `수집완료` 가 아닌 공급처(승인대기·계정필요·인증필요·연결필요·만료·미지원·참고·양식·참고)도 목록에 남아 있습니다. 단가 행은 `수집완료` 126곳에서만 나옵니다. `양식·참고`는 인천 삼산동시장 농협 중매인 발주 엑셀처럼 단가가 없는 양식·참고 시트(0행)입니다.

| 키 | 의미 |
|---|---|
| `no` | 목록 번호 |
| `vendor` / `platform` / `status` | 공급처 이름 · 플랫폼 · 수집상태 |
| `items` / `rows` | 수집 품목수 · 수집 행수 |
| `min_cost` / `max_cost` | 해당 공급처 최저·최고 공급가(원) |
| `min_unit` | 해당 공급처 최저 kg당 단가(원/kg) |
| `ship_policy` | 배송비 정책 원문 |
| `tax` / `cutoff` / `note` | 과세·면세 구성 · 발주마감 · 비고 |
| `bookmark` | 원본 북마크 번호 |
| `url` | 파트너(관리) 페이지 주소 |

## 13대 품목

사과 · 당근 · 고구마 · 감자 · 오렌지 · 가지 · 오이 · 애호박 · 부추 · 블루베리 · 시래기 · 멸치 · 진미채

`top13_prices.json` 은 위 13개 `cat` 만 모은 파일입니다(19,603행 / 114곳). `cat`(대표품목) 기준으로 잘라낸 것이라 즙·잼·칩 같은 가공품 일부와 중량 표기가 없는 행도 들어 있습니다. kg당 단가로 비교할 때는 `kg != null` 로 걸러 쓰세요. (중량 환산이 가능한 판매중 원물 16,243행을 추린 별도 자료는 `13대품목_공급처별_최저가_정리_2026-12-16.xlsx` 입니다.)

## 금액 계산 기준

- **실질합계(`total`) = 공급가(`cost`) + 확인된 배송비(`ship`)**
- 배송비가 `무료` 면 0원으로 계산, `미표기`·`조건부`·`수량별` 이면 공급가만 반영하고 원문을 `note` 에 남김
- 품절·판매중단 행은 최저가·kg단가 집계에서 제외 (파일에는 `status` 로 남아 있음)
- kg당 단가(`unit_won`)는 표기 중량 기준입니다. 중량 표기가 실제와 다른 상품이 일부 있으니 큰 단가 차이는 상품 페이지에서 확인하는 편이 안전합니다.

## 불러오는 예시

```javascript
// 브라우저(HTML 프로그램)
const RAW = "https://raw.githubusercontent.com/naturesungji/wholesale-prices/main/top13_prices.json";
const data = await (await fetch(RAW)).json();
console.log(data.source_date, data.total_count);

// 품목별 최저가 3개
const apples = data.items
  .filter(x => x.cat === "사과" && x.rank !== null)
  .sort((a, b) => a.rank - b.rank)
  .slice(0, 3);
```

```python
import json, urllib.request
url = "https://raw.githubusercontent.com/naturesungji/wholesale-prices/main/latest_prices.json"
with urllib.request.urlopen(url) as r:
    data = json.load(r)
```

## 다시 내보내기

원본 엑셀이 갱신되면 저장소 안에서 스크립트를 실행합니다.

```bash
python3 scripts/export_wholesale_json.py \
  --master  "downloads/위탁공급처_전체_품목별_최저가_통합_YYYY-MM-DD.xlsx" \
  --top13   "downloads/13대품목_공급처별_최저가_정리_YYYY-MM-DD.xlsx" \
  --out     . \
  --source-date YYYY-MM-DD

git add latest_prices.json top13_prices.json vendors.json
git commit -m "단가 갱신 YYYY-MM-DD"
git push
```

스크립트는 `전체_품목별_최저가순` 시트(전체 행)와 `공급처별_현황_요약` 시트를 읽어 compact JSON(`separators=(',', ':')`, `ensure_ascii=False`)으로 저장합니다. 엑셀 컬럼 이름이 바뀌면 `scripts/export_wholesale_json.py` 의 `ITEM_COLUMNS` / `VENDOR_COLUMNS` 를 맞춰 주면 됩니다.

## 원본

- **2026-12-28 18:59 훈이농장 구글시트 추가(고구마 74행)**: 어드민 미운영·구글시트 단독 운영 확인(사용자 제공 북마크 `docs.google.com/spreadsheets/d/1xnTh3zmgL5TOyq6A27u_DPERc73ToP7lMxqSSMAiBWM`, 탭 `★특가 과일★`, 최종 수정 2026-12-13 11:11) — 해남 고구마 74옵션 전량 반영(제외 0·전 행 판매중·무료배송), 고구마만 취급 확인으로 숨김 `김치류` 탭 제외. 저가형 고구마 30옵션(꿀 15·호박 15) / 정품 꿀 고구마 22옵션(비세척·세척 각 11) / 정품 호박 고구마 22옵션(비세척·세척 각 11), 2/3/5/10kg, 공급가 4,800~27,300원, kg단가 1,210~3,900원/kg, 발주마감 오전 09:00~09:30(품목마다 상이), 과세 시트 미표기(계산서 익월 10일 일괄 발행), CS 수령 후 48시간 이내 사진 3장(도서산간 CS·배송 불가). 기존 어드민플러스 승인대기 0행 행을 구글시트·수집완료·74행으로 교체(승인대기 4→3). 13대 품목 고구마 5kg 최저가 칸이 하루팜 7,400원(조건부)→훈이농장 7,200원(무료)으로 변경, kg 최저 1,130원/kg(에코앤팜)은 유지.
- **2026-12-28 18:42 한섬누리 신규 추가**: `hsnuri17.adminplus.co.kr`(어드민플러스) 상품목록 엑셀 5개 상품(감귤류 3·만감류 2)·11개 옵션(제외 0·품절 0, 전 옵션 재고 무제한) — 노지감귤 로얄과 2.5/4.5/9kg·꼬마과 4.5kg, 타이벡감귤 2.5kg·선물세트 1.5/3kg, 한라봉 선물세트 2.5/4.5kg, 레드향 선물세트 2.5/4.5kg. 전 상품 무료배송(CJ대한통운·제주도 산지출고, 도서산간 10,000원 추가)·비과세·당일 오전 8시 마감. 연말·연초 공지: 12/31 오전 8시 이전 주문 당일 출고, 1/1 신정 택배사 휴무로 전 품목 미출고. 13대 품목 해당 없음(감귤·만감류만 취급), 주요품목 28개 섹션 최저 변동 없음.
- **2026-12-28 18:26 프링스로지스 신규 추가**: `frinxlogis.com/portal/catalog` 상품리스트 엑셀 61개 상품·291개 옵션(판매중 195·품절 96, 제외 0) — 플랫폼 `자체몰(발주정산마스터)`, 무료배송 158·유료 44·배송비 미확정 89행, 과세 139·면세 152. 같은 날 북마크 136곳 기준으로 `인천 삼산동시장 농협 중매인-발주엑셀`(단가 없는 발주서 양식, `양식·참고` 0행)을 참고로 등록하고 `바른상회` 북마크 44번을 반영했습니다(기존 48행 유지).
- `downloads/위탁공급처_전체_품목별_최저가_통합_2026-12-28.xlsx` · `downloads/13대품목_공급처별_최저가_정리_2026-12-28.xlsx`
- `downloads/위탁공급처_전체_품목별_최저가_통합_2026-12-16.xlsx`
- `downloads/13대품목_공급처별_최저가_정리_2026-12-16.xlsx`

수집 원본 64,373행에서 품절·가격없음·더미 등 1,034행을 제외한 63,339행이 실려 있습니다.
- 2026-12-16 새로 로그인 연결한 발주오라 12곳(과일하다 191·농업회사법인 세남 129·달다함 61·두고푸드 1,825·모두의과일 108·모티스템 765·별미 73·삐삐팜 104·송강물산 469·신선장터 856·여수총각 63·풀픽 557)과 어드민플러스 4곳(진프레시 155·품담 183·협성상회 279·황제청과 4)을 추가해 5,822행을 반영했습니다(제외 699행: 품절 693·마케팅 더미 등 6). 강담유통·장미네농원·훈이농장은 승인대기로 남아 있습니다.
- 누락 어드민플러스·발주오라·오더플로우 11곳을 검증해 어드민플러스 바른상회 8행(감귤·단감·대봉감·부사사과)을 추가했습니다. 삼해는 계정 사용기간 만료, 감자씨·담을래·부산농공판·제철한입·프루티에(푸르티에)는 해외 IP 휴대폰 인증 필요, 푸드림은 발주오라 몰 주소 404(도매몰 없음), 농부의꿈·팜샵플라이는 오더플로우 계정 없음, 과일그루브는 기존 과일그로브(778행)와 동일 몰입니다.
- 누락 구글시트 14곳을 검증해 열람 가능한 4곳(과즙바다 18행·노다지농산 167행·팡팡농원 25행·한국애그리 67행, 총 277행)을 추가했습니다. 나머지 10곳은 Google Sheets 404(요청한 파일 없음)로 제외했습니다.
- **신흥유통 전체 단가 재수집 반영(2026-12-16 22:41)**: 어드민플러스 전체제품 엑셀 354행(무료 348·유료 4,000원 6행)으로 12-11~12 구단가 341행을 대체했습니다 — 애호박 2개입 7,500·5개입 13,800·10개입 24,800·20개입 43,800원, 가지 1kg 11,000·2kg 18,900·5kg 43,800·10kg 82,900원(무료배송).
- **웰그린푸드(구 업푸르트) 교체 반영(2026-12-16)**: 발주오라 몰 529행(구 단가)을 빼고 구글시트 `웰그린푸드_공급가`의 12/16(수)·12/17(목)·최신단가 열 기준 613행으로 교체했습니다(국산과일 329·채소 199·곱창김참기름들기름 17·수산물(수정) 68, 미정·품절·공란 제외) — 가지(특) 1kg 9,500·2kg 16,000·3kg 22,500·4kg 29,000·5kg 35,500원, 애호박(개당400g내외) 5개입 8,100·10개입 13,200·15개입 18,300·20개입 23,400원. 공급가에 배송비 포함(수산물(수정)만 배송비 4,500원 별도로 실질합계에 합산).

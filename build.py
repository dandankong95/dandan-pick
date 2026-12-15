# -*- coding: utf-8 -*-
"""단단콩 픽 — 큐레이션 모음 페이지 생성기 (index.html)
링크는 전부 실제 발급·배포된 것만 넣는다. 새 항목은 ITEMS에 추가하고 다시 실행한다.
"""
import html
import json

CREAM = "f8f2e7"

# cat: digital / item / stay / recipe / tool
ITEMS = [
    # ── 디지털·가계부 ────────────────────────────────────────────────
    dict(cat="digital", title="2027 만년형 가계부 · 플래너 7종 풀세트", price="4,900원",
         src="스마트스토어 · LUNEMOA 루네모아", url="https://naver.me/FJOSEouG", badge="오픈특가",
         desc="습관·예산·주간·하루·지출·무지출까지 7장. 프린트해서 바로 쓰는 PDF예요.",
         tags="가계부 플래너 2027 다이어리 굿노트 pdf 루네모아 LUNEMOA"),
    dict(cat="digital", title="체험단 · 기자단 복붙 신청멘트 30선", price="9,900원",
         src="스마트스토어 · LUNEMOA 루네모아", url="https://naver.me/xSBXqdT6", badge="NEW",
         desc="23쪽. 멘트 30종 + 원고 구조 8단 + 14일 복구 루틴까지 한 번에.",
         tags="체험단 기자단 신청멘트 원고 전자책 pdf"),
    dict(cat="digital", title="2026·2027 자취생 · 청년 지원금 총정리", price="9,900원",
         src="스마트스토어 · LUNEMOA 루네모아", url="https://naver.me/FTdlaJIe", badge="NEW",
         desc="25쪽. 월세지원·주거급여·청약통장·교통비·통신비까지 숨은 돈 찾기.",
         tags="지원금 청년 자취생 월세 환급 전자책 pdf"),
    dict(cat="digital", title="LUNEMOA 루네모아 스토어 전체 보기", price="9종 판매중",
         src="스마트스토어 · LUNEMOA 루네모아", url="https://smartstore.naver.com/atelierdalbit",
         desc="가계부·신청멘트·지원금 PDF에 AI 프롬프트, 아기 산타 양말까지. 네이버에서 바로 결제돼요.",
         tags="스마트스토어 루네모아 LUNEMOA 스토어 아기양말"),
    dict(cat="digital", title="래피드 · 2027 플래너 7종 세트", price="5,000원",
         src="래피드", url="https://www.latpeed.com/products/WmxTd",
         desc="스마트스토어와 같은 플래너를 래피드에서도 살 수 있어요.",
         tags="래피드 플래너 가계부 2027"),
    dict(cat="digital", title="래피드 · 체험단 지원멘트 & 후기 템플릿 40선", price="7,900원",
         src="래피드", url="https://www.latpeed.com/products/McP08",
         desc="지원멘트와 후기 템플릿 40종. 19쪽 PDF.",
         tags="래피드 체험단 후기 템플릿"),
    dict(cat="digital", title="래피드 · 자취생 · 청년 지원금 총정리", price="7,900원",
         src="래피드", url="https://www.latpeed.com/products/hxGDg",
         desc="받을 수 있는 돈만 골라 담은 25쪽. 신청 순서까지 정리했어요.",
         tags="래피드 지원금 청년 자취생"),
    dict(cat="digital", title="래피드 · 블로그 · 릴스 제목 카피 120선", price="9,900원",
         src="래피드", url="https://www.latpeed.com/products/-SF82",
         desc="눌리게 만드는 제목 120개. 18쪽 PDF.",
         tags="래피드 카피 제목 블로그 릴스"),
    dict(cat="digital", title="크몽 · 단단콩 전문가 페이지", price="판매중 7건",
         src="크몽", url="https://kmong.com/@단단콩",
         desc="블로그 원고·카드뉴스·숏폼 편집·AI 연출컷까지. 필요한 작업만 골라 요청해요.",
         tags="크몽 외주 원고 카드뉴스 숏폼 대행"),
    dict(cat="digital", title="마플샵 · LUNEMOA 루네모아", price="33종 판매중",
         src="마플샵", url="https://marpple.shop/kr/lunemoa",
         desc="폰케이스·후드티·모찌 굿즈. 주문하면 바로 제작에 들어가요.",
         tags="마플샵 폰케이스 굿즈 모찌 후드티"),
    dict(cat="digital", title="단단한 지원금 15초", price="유튜브 채널",
         src="유튜브", url="https://www.youtube.com/@dandan_support15",
         desc="놓치기 쉬운 지원금·환급금을 15초로 정리해요. 매일 한 편.",
         tags="지원금 유튜브 환급 숏츠"),
    dict(cat="digital", title="내 링크 한 번에 모아 보기", price="링크 허브",
         src="인포크", url="https://link.inpock.co.kr/dandankong",
         desc="블로그·스토어·판매채널을 한 페이지에 정리해 뒀어요.",
         tags="인포크 링크허브 sns"),

    # ── 10초 꿀템 (올리브영 큐레이터 · 토스 쉐어링크) ─────────────────
    dict(cat="item", title="바이오더마 아토덤 립스틱 1+1", price="12,100원",
         src="올리브영", url="https://oy.run/c6rYRwFuYvmwRn",
         desc="겨울 입술 각질엔 이거. 끈적임 적고 번들거림도 덜해요.",
         tags="립밤 립스틱 바이오더마 겨울 입술"),
    dict(cat="item", title="비욘드 클래식 핸드크림 100ml 4종", price="7,400원",
         src="올리브영", url="https://oy.run/nARD7cbu2B8ls6",
         desc="살냄새 난다는 그 핸드크림. 네 개 들이로 이 가격이면 충분해요.",
         tags="핸드크림 비욘드 살냄새"),
    dict(cat="item", title="어노브 딥 데미지 리페어 헤어 마스크 더블", price="29,800원",
         src="올리브영", url="https://oy.run/v11Ucwm1SieDx5",
         desc="상한 머리카락 정리할 때 가장 먼저 찾는 마스크예요.",
         tags="헤어마스크 어노브 손상모 머리카락"),
    dict(cat="item", title="에스트라 아토베리어365 크림 80ml 더블", price="44,500원",
         src="올리브영", url="https://oy.run/c2ORSI1PsDvwxX",
         desc="건조할 때 무조건 이거. 두 개 묶음이 제일 싸요.",
         tags="크림 에스트라 아토베리어 보습 건조"),
    dict(cat="item", title="펨프레쉬 여성청결제 250ml 2종 택1", price="8,910원",
         src="올리브영", url="https://oy.run/j8fIEpwdnBkeRg",
         desc="순한 걸로 바꾸고 싶을 때. 향 두 가지 중에 고르면 돼요.",
         tags="여성청결제 펨프레쉬 이너케어"),
    dict(cat="item", title="미닉 딥 클린 클레이 모공 클렌저 150ml", price="17,000원",
         src="올리브영", url="https://oy.run/lk1TGATm1rkh3J",
         desc="코 옆 모공 신경 쓰일 때 쓰는 클레이 클렌저예요.",
         tags="클렌저 모공 미닉 클레이"),
    dict(cat="item", title="비레디 트루톤 커버로션 24H 40ml", price="27,900원",
         src="올리브영", url="https://oy.run/Gq4qdcgfNsXP5M",
         desc="파운데이션 부담스러울 때 한 겹. 톤만 정리돼요.",
         tags="커버로션 비레디 톤업 메이크업"),
    dict(cat="item", title="포엘리에 이너퍼퓸 미스트 20ml 3종", price="15,900원",
         src="올리브영", url="https://oy.run/jGk1TewUFbFTPl",
         desc="여름철 찝찝함 잡는 쿨링 케어. 향이 가볍게 남아요.",
         tags="이너퍼퓸 미스트 포엘리에 쿨링"),
    dict(cat="item", title="트리코닉스 탈모완화 볼륨 샴푸 500ml", price="29,600원",
         src="올리브영", url="https://oy.run/WfqiUB84YUK8pK",
         desc="뿌리 볼륨 살리고 싶을 때. 두피 케어까지 같이 돼요.",
         tags="샴푸 트리코닉스 탈모 볼륨 두피"),
    dict(cat="item", title="유시몰 퍼플 화이트닝 치약 기획 106g", price="13,900원",
         src="올리브영", url="https://oy.run/bec1C14wtUl6MT",
         desc="커피 얼룩 신경 쓰이면 퍼플 치약. 미니 혀클리너까지 와요.",
         tags="치약 유시몰 화이트닝 미백"),
    dict(cat="item", title="퓨리븐 퍼플 가루 치약 40g 기획", price="28,800원",
         src="올리브영", url="https://oy.run/i8ZfmaFfFjN4jO",
         desc="가루 치약 처음이면 이걸로. 30g 리필까지 붙은 구성이에요.",
         tags="가루치약 퓨리븐 미백 치아"),
    dict(cat="item", title="메디온 락토리메디 레이디스 카밍크림 15ml", price="29,600원",
         src="올리브영", url="https://oy.run/ZsvFtG2tPRkCuS",
         desc="이너케어 라인 중에 데일리로 쓰기 좋은 카밍크림이에요.",
         tags="메디온 이너케어 카밍크림"),
    dict(cat="item", title="수뜰리에 퍼퓸 고체 탈취제 310g 2개", price="9,900원",
         src="토스쇼핑", url="https://toss.shopping/_m/T5XMMYUh",
         desc="화장실·신발장 냄새 잡는 고체 탈취제. 두 개 들이예요.",
         tags="탈취제 고체 수뜰리에 냄새"),
    dict(cat="item", title="스페시핏 곰팡이 제거제 500ml 2개", price="7,600원",
         src="토스쇼핑", url="https://toss.shopping/_m/TK6SZmpu",
         desc="욕실 실리콘 곰팡이에. 두 통이면 겨울 한 철은 버텨요.",
         tags="곰팡이제거 욕실 청소 스페시핏"),
    dict(cat="item", title="미생물 배수구 냄새 제거제 1,000ml", price="6,600원",
         src="토스쇼핑", url="https://toss.shopping/_m/JHJWWD8D",
         desc="세면대·싱크대 냄새 올라올 때. 한 통이면 오래 써요.",
         tags="배수구 냄새 제거 세면대 싱크대"),
    dict(cat="item", title="10초 꿀템 검증소", price="유튜브 채널",
         src="유튜브", url="https://www.youtube.com/@10sec_item",
         desc="사기 전에 10초만 보고 결정하는 채널. 매일 두 번 올라와요.",
         tags="꿀템 유튜브 숏츠 리뷰"),

    # ── 숙소·여행 ───────────────────────────────────────────────────
    dict(cat="stay", title="연말 온천 숙소 3곳 (아산 · 수안보 · 부산)", price="영상 14초",
         src="유튜브 · 오늘의 숙소 특가", url="https://youtube.com/shorts/lIl1I0qoF_4", badge="NEW",
         desc="연말에 몸 녹이기 좋은 온천 숙소만 골랐어요.",
         tags="온천 숙소 호캉스 연말 여행"),
    dict(cat="stay", title="새해 첫날 해맞이 숙소 3곳 (강릉 · 포항 · 태안)", price="영상 13초",
         src="유튜브 · 오늘의 숙소 특가", url="https://youtube.com/shorts/uNPziOjIBT0",
         desc="1월 1일 일출 보기 좋은 바닷가 숙소 위주로 담았어요.",
         tags="해맞이 일출 숙소 새해 여행"),
    dict(cat="stay", title="연말 가성비 감성 펜션 · 풀빌라 3곳", price="영상 14초",
         src="유튜브 · 오늘의 숙소 특가", url="https://youtube.com/shorts/HIErLM8Y9e8",
         desc="가평·양양·태안. 연말인데 가격 안 터지는 곳만 골랐어요.",
         tags="펜션 풀빌라 가평 양양 태안 여행"),
    dict(cat="stay", title="12월 주말 겨울 호캉스 · 스파룸", price="영상 12초",
         src="유튜브 · 오늘의 숙소 특가", url="https://youtube.com/shorts/zhabqcoCqQE",
         desc="주말에 그냥 쉬러 가기 좋은 스파 있는 방이에요.",
         tags="호캉스 스파 주말 여행"),
    dict(cat="stay", title="오늘의 숙소 특가", price="유튜브 채널",
         src="유튜브", url="https://www.youtube.com/@today_stay_deal",
         desc="매일 저녁, 그날 기준으로 싼 숙소만 올려요. 가격은 영상 기준일 확인!",
         tags="숙소 특가 유튜브 여행"),

    # ── 자취 레시피 ─────────────────────────────────────────────────
    dict(cat="recipe", title="전자레인지 3분 콘치즈 토스트", price="영상 16초",
         src="유튜브 · 자취생 3분 레시피", url="https://youtube.com/shorts/EqtDTBkEeaQ", badge="NEW",
         desc="재료 4개, 3분. 아침에 제일 자주 만드는 조합이에요.",
         tags="레시피 토스트 콘치즈 자취 요리"),
    dict(cat="recipe", title="전자레인지 3분 콘치즈밥", price="영상 16초",
         src="유튜브 · 자취생 3분 레시피", url="https://youtube.com/shorts/hJ8lZbJ-ZxE",
         desc="밥에 콘치즈만 올리면 끝. 야식으로도 좋아요.",
         tags="레시피 콘치즈밥 자취 야식"),
    dict(cat="recipe", title="전자레인지 3분 참치마요 덮밥", price="영상 15초",
         src="유튜브 · 자취생 3분 레시피", url="https://youtube.com/shorts/0WBhkX2Prb4",
         desc="참치·마요·간장 세 개면 되는 한 끼예요.",
         tags="레시피 참치마요 덮밥 자취"),
    dict(cat="recipe", title="전자레인지 3분 토마토 파스타", price="영상 14초",
         src="유튜브 · 자취생 3분 레시피", url="https://youtube.com/shorts/YuTO_gWDWgo",
         desc="냄비 없이 전자레인지로. 설거지도 줄어요.",
         tags="레시피 파스타 토마토 자취"),
    dict(cat="recipe", title="자취생 3분 레시피", price="유튜브 채널",
         src="유튜브", url="https://www.youtube.com/@jachwi_3min",
         desc="재료 4개 이하, 3분 안에 끝나는 자취 요리만 올려요.",
         tags="레시피 자취 요리 유튜브"),

    # ── 웹툴·타로 ───────────────────────────────────────────────────
    dict(cat="tool", title="달빛콩 타로 · 오늘의 운세", price="무료",
         src="웹툴 · 직접 만든 페이지", url="https://dandankong95.github.io/dandan-tarot/", badge="NEW",
         desc="카드 5장 중 1장을 뒤집으면 총운·재물운·연애운이 나와요.",
         tags="타로 운세 무료 재물운 연애운"),
    dict(cat="tool", title="2027 정미년 내 재물운 테스트", price="무료",
         src="웹툴", url="https://dandankong95.github.io/dandan-2027-luck/",
         desc="30초 문항으로 2027년 돈 흐름을 확인해요.",
         tags="재물운 2027 운세 테스트 무료"),
    dict(cat="tool", title="연말정산 카드 25% 계산기", price="무료",
         src="웹툴", url="https://dandankong95.github.io/dandan-money-calc/",
         desc="카드 황금비율과 월급 실수령액을 12월에 맞춰 계산해요.",
         tags="연말정산 카드 계산기 실수령액"),
    dict(cat="tool", title="자취·생활 지원금 체크기", price="무료",
         src="웹툴", url="https://dandankong95.github.io/dandan-support/",
         desc="내 조건으로 받을 수 있는 지원금 후보 9종을 뽑아 줘요.",
         tags="지원금 체크 자취 생활 무료"),
    dict(cat="tool", title="오늘 뭐 먹지? 메뉴 룰렛", price="무료",
         src="웹툴", url="https://dandankong95.github.io/dandan-what-to-eat/",
         desc="메뉴 못 고를 때 돌려 보세요. 냉장고 재료로도 찾아 줘요.",
         tags="메뉴 룰렛 냉장고 레시피 무료"),
    dict(cat="tool", title="무지출 저금통 · 30일 챌린지", price="무료",
         src="웹툴", url="https://dandankong95.github.io/dandan-nospend/",
         desc="참은 커피값·배달값을 눌러서 모으는 저금통이에요.",
         tags="무지출 저금통 챌린지 절약"),
    dict(cat="tool", title="내 소비 MBTI 테스트", price="무료",
         src="웹툴", url="https://dandankong95.github.io/dandan-spend-mbti/",
         desc="12문항으로 소비 성향과 2027년 돈 모으는 법을 알려 줘요.",
         tags="소비 mbti 테스트 돈관리"),
    dict(cat="tool", title="자취방 복비 계산 & 사기 체크", price="무료",
         src="웹툴", url="https://dandankong95.github.io/dandan-house-check/",
         desc="법정 중개보수와 계약 전 사기 체크 52개를 한 번에.",
         tags="복비 중개보수 전세 사기 체크"),
    dict(cat="tool", title="화장대 유통기한 수첩", price="무료",
         src="웹툴", url="https://dandankong95.github.io/dandan-vanity/",
         desc="개봉일만 넣으면 사용기한 D-day를 세어 줘요.",
         tags="화장품 유통기한 pao 뷰티"),
    dict(cat="tool", title="커플 문답 · 디데이 · 데이트 빙고", price="무료",
         src="웹툴", url="https://dandankong95.github.io/dandan-couple-app/",
         desc="100일·기념일 자동 계산에 질문 50선까지.",
         tags="커플 디데이 기념일 문답"),
    dict(cat="tool", title="달빛콩 타로", price="유튜브 채널",
         src="유튜브", url="https://www.youtube.com/@dalbit_tarot_lab",
         desc="매일 저녁 오늘의 운세를 카드로 한 장씩 풀어요.",
         tags="타로 유튜브 운세 숏츠"),
]

CATS = [
    ("all", "전체"),
    ("babypin", "아기"),
    ("jachwi", "자취꿀템"),
    ("digital", "디지털·가계부"),
    ("item", "10초 꿀템"),
    ("stay", "숙소·여행"),
    ("recipe", "자취 레시피"),
    ("tool", "웹툴·타로"),
]
CATLABEL = dict(CATS)

# ── 아기 큐레이션 (2026-12-09 준비, 2026-12-10 탭 이름 아기핀 → 아기) ────────────
# 단단콩님이 실제 제휴 링크(쿠팡 파트너스 등)를 주시면 아래 형식 그대로 추가한다.
# 리스트가 비어 있으면 '아기' 탭도 카드도 화면에 나타나지 않는다(빈 탭·임시 문구 없음).
# 탭·카드 표기는 '아기'지만, tags에 '아기핀'을 남겨 두어 "아기핀"으로 검색해도 계속 잡힌다.
# 형식 예) dict(cat="babypin", title="아기 똑딱핀 6종 세트", price="9,900원",
#               src="쿠팡 파트너스", url="https://...", badge="NEW",
#               desc="끝이 둥글어 머리 자국이 안 남는 5g 핀.", tags="아기 머리핀 똑딱핀")
BABYPIN = [
    dict(cat="babypin", title="국산 아기 유아 크리스마스 산타 양말 4켤레 세트", price="14,900원",
         src="스마트스토어 · LUNEMOA 루네모아", url="https://smartstore.naver.com/atelierdalbit/products/13940618700", badge="NEW",
         img="assets/baby-santa-socks.jpg", imgw=640, img_alt="국산 아기 유아 크리스마스 산타 양말 4켤레 세트",
         desc="루돌프·트리·눈송이·스트라이프 네 켤레가 한 세트. 국산 KC 안전확인에 무료배송이에요.",
         tags="아기양말 유아양말 산타양말 크리스마스양말 트리산타 돌선물 어린이집 유치원 선물 루네모아 LUNEMOA"),
    dict(cat="babypin", title="채니봉봉 플라밍고 헤어핀세트 8종", price="9,800원",
         src="쿠팡 · 로켓배송", url="https://link.coupang.com/a/jkmSctZd4m", badge="NEW",
         desc="리본핀·꽃집게핀·레이스핀·스팽글핀까지 8종이 한 박스에. 뚜껑 덮인 선물박스라 그대로 줘도 돼요. KC인증(36개월 이상).",
         tags="아기핀 유아머리핀 여아헤어핀 리본핀 똑딱핀 헤어핀세트 돌선물 채니봉봉 플라밍고"),
    dict(cat="babypin", title="라라데이 똑딱핀 위드플라워 9p 세트", price="9,900원",
         src="쿠팡 · 로켓배송", url="https://link.coupang.com/a/jkmXpD8I2u", badge="NEW",
         desc="앞머리·잔머리 잡는 납작 똑딱핀 9개. 노랑·핑크·브라운 세 톤에 체크·꽃·도트 무늬가 섞여 있어요. KC인증(4세 이상).",
         tags="아기핀 똑딱핀 아기똑딱핀 앞머리핀 잔머리핀 유아헤어핀 라라데이 위드플라워 9p"),
    dict(cat="babypin", title="미미모 여아 헤어핀 선물세트 9종", price="11,900원",
         src="쿠팡", url="https://link.coupang.com/a/jkm1zExED6", badge="NEW",
         desc="리본·꽃자수·코사지까지 9종을 라벤더·그레이·크림으로 맞춘 선물박스. 정가 25,900원에서 내려온 가격이에요. KC인증(3세 이상).",
         tags="아기핀 헤어핀선물세트 출산선물 돌선물 라일락 미미모 유아액세서리"),
]
# ── 자취꿀템 큐레이션 (2026-12-09 오픈) ───────────────────────────────
# 아기와 같은 형식. sponsored=True면 rel에 sponsored가 붙고, img/note를 넣으면 카드에 사진·안내가 붙는다.
# 이미지는 assets/에 원본 그대로(경로 규칙은 avatar.jpg와 동일, 별도 리사이즈 없음).
JACHWI = [
    dict(cat="jachwi", title="키친아트 라팔 라면 멀티포트 1L 블랙 (KK-550MH)", price="14,400원",
         src="쿠팡 파트너스", url="https://link.coupang.com/a/jloowWqdxI", badge="NEW", sponsored=True,
         img="assets/jachwi-multipot.jpg", imgw=640, img_alt="키친아트 라팔 라면 멀티포트 1L 블랙",
         desc="가스레인지 없이 라면·커피 한 번에. 1만원대, 리뷰 1,500개",
         note="가격은 쿠팡에서 확인",
         tags="멀티포트 전기포트 라면포트 커피포트 자취 꿀템 키친아트 라팔 1L"),
    dict(cat="jachwi", title="두리펀 엘린 특대형 빨래건조대 6단", price="24,900원",
         src="쿠팡 파트너스", url="https://link.coupang.com/a/jloqYyTWbQ", badge="NEW", sponsored=True,
         img="assets/jachwi-rack.jpg", imgw=640, img_alt="두리펀 엘린 특대형 빨래건조대 6단",
         desc="건조기 없는 원룸 1순위. 6단 확장, 리뷰 3만 6천 개",
         note="가격은 쿠팡에서 확인",
         tags="빨래건조대 대형건조대 6단 원룸 자취 꿀템 두리펀 엘린"),
    dict(cat="jachwi", title="홈플래닛 핸디형 스탠드 스팀다리미 (MW-801)", price="26,990원",
         src="쿠팡 파트너스", url="https://link.coupang.com/a/jlosV8TAo8", badge="NEW", sponsored=True,
         img="assets/jachwi-steamer.png", imgw=1080, img_alt="홈플래닛 핸디형 스탠드 스팀다리미",
         desc="다리미판 놓을 자리 없을 때. 핸디·스탠드 겸용, 리뷰 5만 3천 개",
         note="가격은 쿠팡에서 확인",
         tags="스팀다리미 핸디형 스탠드형 다리미 원룸 자취 꿀템 홈플래닛"),
]
# 아기는 인스타 프로필 링크에서 바로 들어오므로 맨 앞, 자취꿀템은 그다음.
ITEMS = BABYPIN + JACHWI + ITEMS

e = html.escape


def card(i, it):
    no = f"{i:02d}"
    badge = f'<span class="badge">{e(it["badge"])}</span>' if it.get("badge") else ""
    rel = "noopener noreferrer sponsored" if it.get("sponsored") else "noopener noreferrer"
    w = it.get("imgw", 640)
    thumb = (f'\n          <span class="thumb"><img src="{e(it["img"])}" alt="{e(it.get("img_alt", it["title"]))}"'
             f' width="{w}" height="{w}" loading="lazy" decoding="async"></span>') if it.get("img") else ""
    note = f'\n          <p class="note">{e(it["note"])}</p>' if it.get("note") else ""
    return f"""      <article class="card" data-cat="{it['cat']}" data-search="{e((it['title'] + ' ' + it['desc'] + ' ' + it['tags'] + ' ' + it['src']).lower())}">
        {badge}
        <a class="card-main" href="{e(it['url'])}" target="_blank" rel="{rel}">{thumb}
          <span class="no">No.{no}</span>
          <span class="cat-chip">{e(CATLABEL[it['cat']])}</span>
          <h3>{e(it['title'])}</h3>
          <p>{e(it['desc'])}</p>{note}
        </a>
        <div class="foot">
          <span class="price">{e(it['price'])}</span>
          <span class="src">{e(it['src'])}</span>
          <button class="copy" type="button" data-url="{e(it['url'])}" aria-label="링크 복사">
            <svg viewBox="0 0 24 24" width="13" height="13" aria-hidden="true"><path d="M9 9h9v9H9z" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M6 15H4V4h11v2" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>
            <span>링크 복사</span>
          </button>
        </div>
      </article>"""


cards = "\n".join(card(i + 1, it) for i, it in enumerate(ITEMS))
# 항목이 하나도 없는 카테고리는 탭을 만들지 않는다(빈 탭이 화면에 남지 않도록).
_used = {it["cat"] for it in ITEMS}
VISIBLE_CATS = [(k, label) for k, label in CATS if k == "all" or k in _used]
tabs = "\n".join(
    f'        <button class="tab{" on" if k == "all" else ""}" type="button" data-filter="{k}">{e(label)}</button>'
    for k, label in VISIBLE_CATS
)

HTML = f"""<!DOCTYPE html>
<html lang="ko" data-wide>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>단단콩 픽 · 놓치면 아쉬운 것만</title>
<meta name="description" content="단단콩이 직접 써보고 만든 것만 골라 담았다. 아기핀·아기 산타 양말·자취꿀템(멀티포트·빨래건조대·스팀다리미)·가계부·꿀템·숙소·자취 레시피·웹툴을 한 페이지에.">
<meta property="og:title" content="단단콩 픽 · 놓치면 아쉬운 것만">
<meta property="og:description" content="KC인증 아기핀·산타 양말부터 자취꿀템 3종, 가계부 PDF, 올리브영 꿀템, 연말 숙소, 3분 레시피, 무료 웹툴까지 한 번에.">
<meta property="og:type" content="website">
<meta name="theme-color" content="#f8f2e7">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%233f1733'/%3E%3Cpath d='M40 16a18 18 0 1 0 8 24 14 14 0 0 1-8-24z' fill='%23e3cea0'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&display=swap" rel="stylesheet">
<style>
:root {{
  --cream: #f8f2e7;
  --paper: #fffdf7;
  --paper2: #fdf7ea;
  --plum: #3f1733;
  --plum-mid: #653c58;
  --plum-soft: #8d6a80;
  --gold: #b08a45;
  --gold-line: #ddc79b;
  --ink: #2d1b26;
  --shadow: 0 1px 0 rgba(63,23,51,.04), 0 10px 24px -18px rgba(63,23,51,.55);
  --display: "Gowun Batang", "Nanum Myeongjo", "Apple SD Gothic Neo", serif;
  --body: -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Pretendard", "Malgun Gothic", system-ui, sans-serif;
}}
@media (prefers-color-scheme: dark) {{
  :root {{
    --cream: #1b1017;
    --paper: #241620;
    --paper2: #2a1a25;
    --plum: #f6ece1;
    --plum-mid: #e2c9d8;
    --plum-soft: #b394a6;
    --gold: #dcb877;
    --gold-line: #5c4433;
    --ink: #f4e9df;
    --shadow: 0 1px 0 rgba(0,0,0,.3), 0 12px 26px -18px rgba(0,0,0,.9);
  }}
}}
* {{ box-sizing: border-box; }}
html {{ -webkit-text-size-adjust: 100%; }}
body {{
  margin: 0;
  background-color: var(--cream);
  background-image:
    radial-gradient(120% 60% at 50% -10%, rgba(176,138,69,.10), transparent 62%),
    repeating-linear-gradient(0deg, rgba(63,23,51,.014) 0 1px, transparent 1px 4px);
  color: var(--ink);
  font-family: var(--body);
  font-size: 15px;
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}}
.wrap {{ width: 100%; max-width: 1100px; margin: 0 auto; padding: 0 18px; }}

/* ── hero ── */
.hero {{ padding: 34px 0 8px; position: relative; }}
.hero .inner {{
  position: relative;
  border: 1px solid var(--gold-line);
  border-radius: 4px;
  padding: 24px 20px 22px;
  background: linear-gradient(180deg, var(--paper) 0%, var(--paper2) 100%);
  box-shadow: var(--shadow);
  overflow: hidden;
}}
.hero .inner::after {{
  content: "";
  position: absolute; inset: 5px;
  border: 1px solid color-mix(in srgb, var(--gold-line) 60%, transparent);
  border-radius: 2px;
  pointer-events: none;
}}
.moon {{
  position: absolute; right: -22px; top: -26px;
  width: 168px; height: 168px;
  color: var(--gold);
  opacity: .5;
  pointer-events: none;
}}
@media (max-width: 420px) {{
  .moon {{ width: 132px; height: 132px; right: -30px; top: -20px; opacity: .42; }}
}}
.hero-top {{
  display: flex; align-items: center; gap: 14px;
  position: relative; z-index: 1;
}}
.avatar {{
  flex: 0 0 auto;
  width: 68px; height: 68px; border-radius: 50%;
  object-fit: cover;
  border: 1px solid var(--gold);
  box-shadow: 0 0 0 4px rgba(176,138,69,.14);
  background: var(--paper2);
}}
.hero-text {{ min-width: 0; }}
.seal {{
  position: absolute; top: 12px; right: 12px;
  width: 36px; height: 36px; border-radius: 50%;
  border: 1px solid var(--gold);
  display: grid; place-items: center;
  color: var(--gold);
  font-family: var(--display);
  font-size: 10.5px; letter-spacing: .02em;
  background: var(--paper2);
  opacity: .92;
}}
.overline {{
  font-family: var(--body);
  font-size: 10.5px; letter-spacing: .28em; text-transform: uppercase;
  color: var(--gold); margin: 0 0 8px;
}}
h1 {{
  font-family: var(--display);
  font-weight: 700;
  font-size: clamp(26px, 7.2vw, 42px);
  line-height: 1.2;
  letter-spacing: -.01em;
  margin: 0 0 6px;
  color: var(--plum);
}}
.tagline {{ margin: 0; color: var(--plum-mid); font-size: 13.5px; }}
.stats {{
  display: flex; flex-wrap: wrap; gap: 6px 14px;
  margin-top: 18px; padding-top: 14px;
  border-top: 1px solid var(--gold-line);
  font-size: 12px; color: var(--plum-soft);
}}
.stats b {{ color: var(--plum); font-weight: 600; }}

/* ── shortcut (크리에이터샵 등 바로가기) ── */
.shortcut {{
  margin-top: 12px;
  display: flex; align-items: center; gap: 12px; flex-wrap: wrap;
  padding: 13px 16px;
  border: 1px solid var(--gold-line);
  border-radius: 4px;
  background: linear-gradient(180deg, var(--paper) 0%, var(--paper2) 100%);
  box-shadow: var(--shadow);
  text-decoration: none;
  color: inherit;
}}
a.shortcut:hover {{ border-color: var(--gold); }}
.shortcut .sc-text {{ flex: 1 1 180px; min-width: 0; }}
.shortcut .sc-title {{
  display: block; font-family: var(--display); font-weight: 700;
  font-size: 15px; color: var(--plum); margin: 0 0 2px;
}}
.shortcut .sc-desc {{ display: block; font-size: 12px; color: var(--plum-soft); }}
.shortcut .sc-go {{
  flex: 0 0 auto;
  font-size: 12.5px; font-weight: 600;
  color: #fdf8ef; background: var(--plum);
  border-radius: 999px; padding: 8px 15px;
  box-shadow: inset 0 0 0 1px rgba(227,206,160,.55);
  white-space: nowrap;
}}

/* ── toolbar ── */
.toolbar {{
  position: sticky; top: 0; z-index: 20;
  margin-top: 16px;
  padding: 10px 0 11px;
  background: var(--cream);
  background: color-mix(in srgb, var(--cream) 92%, transparent);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--gold-line);
}}
.searchrow {{ display: flex; align-items: center; gap: 10px; }}
.search {{
  flex: 1 1 0%; min-width: 0;
  display: flex; align-items: center; gap: 8px;
  background: var(--paper);
  border: 1px solid var(--gold-line);
  border-radius: 999px;
  padding: 9px 14px;
}}
.search svg {{ color: var(--gold); flex: none; }}
.search input {{
  flex: 1 1 auto; min-width: 0;
  border: 0; outline: 0; background: transparent;
  font-family: var(--body); font-size: 14.5px; color: var(--ink);
}}
.search input::placeholder {{ color: var(--plum-soft); }}
.count {{ flex: 0 0 auto; font-size: 11.5px; color: var(--plum-soft); white-space: nowrap; padding-right: 1px; }}
.count b {{ color: var(--plum); }}
.tabs {{
  display: flex; gap: 8px; margin-top: 10px;
  overflow-x: auto; overflow-y: hidden;
  scrollbar-width: none; -webkit-overflow-scrolling: touch;
  padding-bottom: 2px;
}}
.tabs::-webkit-scrollbar {{ display: none; }}
.tab {{
  flex: 0 0 auto;
  font-family: var(--body); font-size: 13px; font-weight: 500;
  color: var(--plum-mid);
  background: transparent;
  border: 1px solid var(--gold-line);
  border-radius: 999px;
  padding: 7px 13px;
  cursor: pointer;
  transition: background .18s, color .18s, border-color .18s;
}}
.tab:hover {{ border-color: var(--gold); color: var(--plum); }}
.tab.on {{
  background: var(--plum); color: #fdf8ef;
  border-color: var(--plum);
  box-shadow: inset 0 0 0 1px rgba(227,206,160,.55);
}}

/* ── grid ── */
main {{ padding: 18px 0 8px; }}
.grid {{
  display: grid; gap: 14px;
  grid-template-columns: minmax(0, 1fr);
}}
@media (min-width: 560px) {{ .grid {{ grid-template-columns: repeat(2, minmax(0,1fr)); }} }}
@media (min-width: 900px) {{ .grid {{ grid-template-columns: repeat(3, minmax(0,1fr)); gap: 16px; }} }}

.card {{
  position: relative;
  display: flex; flex-direction: column;
  background: var(--paper);
  border: 1px solid var(--gold-line);
  border-radius: 10px;
  box-shadow: var(--shadow);
  overflow: hidden;
  transition: transform .18s ease, box-shadow .18s ease, border-color .18s ease;
}}
.card::before {{
  content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 3px;
  background: linear-gradient(180deg, var(--gold), transparent 85%);
  opacity: .55;
}}
.card:hover {{ transform: translateY(-2px); border-color: var(--gold); }}
.card.hide {{ display: none; }}
.badge {{
  position: absolute; top: 10px; right: 10px; z-index: 2;
  font-size: 10px; letter-spacing: .06em; font-weight: 700;
  color: #fdf8ef; background: var(--gold);
  padding: 3px 7px; border-radius: 3px;
}}
.card-main {{
  display: block; flex: 1 1 auto;
  padding: 14px 15px 10px 17px;
  color: inherit; text-decoration: none;
}}
.no {{
  display: inline-block;
  font-family: var(--body); font-size: 10px; letter-spacing: .16em;
  color: var(--gold); margin-bottom: 6px;
}}
.cat-chip {{
  display: inline-block;
  font-size: 10.5px; letter-spacing: .04em;
  color: var(--plum-soft);
  border: 1px solid var(--gold-line);
  border-radius: 3px;
  padding: 1px 6px;
  margin-left: 6px;
}}
.card h3 {{
  font-family: var(--display);
  font-size: 17.5px; font-weight: 700; line-height: 1.42;
  margin: 8px 0 6px; color: var(--plum);
  letter-spacing: -.005em;
}}
.card p {{ margin: 0; font-size: 13px; line-height: 1.62; color: var(--plum-mid); }}
.thumb {{
  display: block; margin: 0 0 11px;
  border: 1px solid var(--gold-line); border-radius: 8px;
  overflow: hidden; background: #fff;
}}
.thumb img {{ display: block; width: 100%; height: auto; aspect-ratio: 1 / 1; object-fit: contain; }}
.card p.note {{ margin-top: 6px; font-size: 11.5px; color: var(--plum-soft); }}

.tabnote {{
  margin: 0 0 13px; padding: 9px 12px;
  font-size: 11.5px; line-height: 1.65; color: var(--plum-mid);
  background: var(--paper2); border: 1px dashed var(--gold-line); border-radius: 8px;
}}
.tabnote[hidden] {{ display: none; }}
.foot {{
  display: flex; align-items: center; gap: 8px;
  padding: 10px 12px 11px 17px;
  border-top: 1px dashed var(--gold-line);
  margin-top: 10px;
}}
.price {{
  font-family: var(--display); font-weight: 700; font-size: 14.5px;
  color: var(--plum); white-space: nowrap;
}}
.src {{
  flex: 1 1 auto; min-width: 0;
  font-size: 11px; color: var(--plum-soft);
  line-height: 1.4; word-break: keep-all; white-space: normal;
}}
.copy {{
  flex: none; display: inline-flex; align-items: center; gap: 5px;
  font-family: var(--body); font-size: 11.5px; font-weight: 500;
  color: var(--plum-mid);
  background: transparent;
  border: 1px solid var(--gold-line);
  border-radius: 999px;
  padding: 5px 9px;
  cursor: pointer;
  transition: background .16s, color .16s, border-color .16s;
}}
.copy:hover {{ color: var(--plum); border-color: var(--gold); background: var(--paper2); }}
.copy.done {{ background: var(--plum); color: #fdf8ef; border-color: var(--plum); }}

.empty {{
  display: none;
  text-align: center; padding: 44px 12px; color: var(--plum-mid);
  border: 1px dashed var(--gold-line); border-radius: 10px; background: var(--paper2);
}}
.empty.show {{ display: block; }}
.empty strong {{ display: block; font-family: var(--display); font-size: 17px; color: var(--plum); margin-bottom: 6px; }}

/* ── footer ── */
footer {{
  margin-top: 28px; padding: 22px 0 calc(30px + env(safe-area-inset-bottom));
  border-top: 1px solid var(--gold-line);
  color: var(--plum-soft); font-size: 11.5px; line-height: 1.75;
}}
footer h2 {{
  font-family: var(--display); font-size: 13px; color: var(--plum);
  margin: 0 0 6px; letter-spacing: .02em;
}}
footer section + section {{ margin-top: 14px; }}
footer .fine {{ margin: 16px 0 0; font-size: 11px; }}
footer .mark {{ color: var(--gold); }}

.toast {{
  position: fixed; left: 50%; bottom: calc(22px + env(safe-area-inset-bottom));
  transform: translate(-50%, 14px);
  background: var(--plum); color: #fdf8ef;
  font-size: 12.5px; padding: 9px 16px; border-radius: 999px;
  opacity: 0; pointer-events: none;
  transition: opacity .2s, transform .2s;
  box-shadow: 0 10px 24px -12px rgba(0,0,0,.6);
  z-index: 60;
}}
.toast.show {{ opacity: 1; transform: translate(-50%, 0); }}
@media (prefers-reduced-motion: reduce) {{
  * {{ transition: none !important; animation: none !important; }}
}}
</style>
</head>
<body>
<div class="wrap">

  <header class="hero">
    <div class="inner">
      <svg class="moon" viewBox="0 0 120 120" aria-hidden="true">
        <path d="M76 8a52 52 0 1 0 34 78A44 44 0 0 1 76 8z" fill="none" stroke="currentColor" stroke-width="1.1"/>
        <path d="M76 8a52 52 0 1 0 34 78A44 44 0 0 1 76 8z" fill="currentColor" opacity=".07"/>
      </svg>
      <div class="seal">달빛</div>
      <div class="hero-top">
        <img class="avatar" src="assets/avatar.jpg" alt="단단콩 캐릭터" width="68" height="68" loading="eager">
        <div class="hero-text">
          <p class="overline">Lunemoa</p>
          <h1>단단콩 큐레이션</h1>
          <p class="tagline">놓치면 아쉬운 것만 골라 담았어요.</p>
        </div>
      </div>
      <div class="stats">
        <span><b>{len(ITEMS)}</b>개 담음</span>
        <span>카테고리 <b>{len(VISIBLE_CATS) - 1}</b>개</span>
        <span>업데이트 <b>2026.12.15</b></span>
      </div>
    </div>
  </header>

  <a class="shortcut" href="https://cshop.naver.com/dandankong" target="_blank" rel="noopener noreferrer">
    <span class="sc-text">
      <span class="sc-title">네이버 크리에이터샵 · 단단콩</span>
      <span class="sc-desc">겨울 뷰티·자취 리빙·연말 선물까지 직접 고른 컬렉션 5개 (지금은 구매확정 시 수수료 +2% 구간)</span>
    </span>
    <span class="sc-go">컬렉션 구경하기 →</span>
  </a>

  <div class="toolbar">
    <div class="searchrow">
      <label class="search">
        <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="1.8"/></svg>
        <input id="q" type="search" placeholder="아기, 자취꿀템, 가계부, 립밤…" autocomplete="off" aria-label="큐레이션 검색">
      </label>
      <span class="count" id="count"><b>{len(ITEMS)}</b>개</span>
    </div>
    <nav class="tabs" aria-label="카테고리">
{tabs}
    </nav>
  </div>

  <main>
    <p class="tabnote" id="tabnote" hidden><span class="mark">✦</span> 이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다. 아래 가격은 2026년 12월 10일 확인 기준이라, 지금 쿠팡에서 보이는 가격이 우선이에요.</p>
    <div class="grid" id="grid">
{cards}
    </div>
    <div class="empty" id="empty">
      <strong>아직 안 담은 것 같아요</strong>
      다른 말로 찾아보거나 <b>전체</b>로 돌아가 볼까요?
    </div>
  </main>

  <footer>
    <section>
      <h2>제휴 · 판매 링크 안내</h2>
      이 페이지에는 제휴·판매 링크가 들어 있어요. 링크를 거쳐 구매가 이루어지면 일정액의 수수료를 받을 수 있고, 구매 가격은 달라지지 않아요.<br>
      · 쿠팡 — 이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다. 구매 가격은 달라지지 않아요.<br>
      · 올리브영 — 쇼핑 큐레이터 활동의 일환으로, 구매가 발생할 경우 일정액의 수수료를 제공받습니다.<br>
      · 토스쇼핑 — 쉐어링크 활동의 일환으로, 구매 시 일정액의 수수료를 제공받습니다.<br>
      · 네이버 크리에이터샵 — 컬렉션을 거쳐 구매확정되면 브랜드 커넥트를 통해 일정액의 수수료를 받습니다.<br>
      · 스마트스토어·크몽·래피드·마플샵 — 직접 판매하는 상품·서비스예요.
    </section>
    <section>
      <h2>가격과 재고</h2>
      적어 둔 가격은 <b>2026년 12월 10일 확인 기준</b>이에요. 판매처 사정으로 바뀔 수 있으니, 링크를 눌렀을 때 보이는 가격이 우선이에요. 아기핀 3종은 12월 8~9일 쿠팡 판매가, 산타 양말은 12월 10일 스마트스토어 판매가, 자취꿀템 3종은 12월 9일 쿠팡 판매가 기준이고, 숙소·꿀템 영상은 기준일과 가격 변동 안내를 함께 봐 주세요.
    </section>
    <section>
      <h2>개인정보</h2>
      이 페이지는 개인정보를 저장하지 않아요. 검색어와 탭 선택은 브라우저 안에서만 쓰이고 어디로도 보내지 않아요. 로그인도, 결제 정보 입력도 없어요.
    </section>
    <p class="fine"><span class="mark">✦</span> 단단콩 · LUNEMOA 루네모아 · 2026</p>
  </footer>
</div>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
(function () {{
  var grid = document.getElementById('grid');
  var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tab'));
  var q = document.getElementById('q');
  var countEl = document.getElementById('count');
  var empty = document.getElementById('empty');
  var tabnote = document.getElementById('tabnote');
  var toast = document.getElementById('toast');
  var total = cards.length;
  var active = 'all';

  function apply() {{
    var term = (q.value || '').trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (c) {{
      var okCat = active === 'all' || c.getAttribute('data-cat') === active;
      var okTerm = !term || c.getAttribute('data-search').indexOf(term) !== -1;
      var show = okCat && okTerm;
      c.classList.toggle('hide', !show);
      if (show) shown++;
    }});
    countEl.innerHTML = '<b>' + shown + '</b>개' + (shown === total ? '' : ' / ' + total);
    empty.classList.toggle('show', shown === 0);
    tabnote.hidden = active !== 'jachwi';
  }}

  function setActive(key) {{
    var found = false;
    tabs.forEach(function (x) {{
      var on = x.getAttribute('data-filter') === key;
      x.classList.toggle('on', on);
      if (on) found = true;
    }});
    active = found ? key : 'all';
    apply();
  }}

  tabs.forEach(function (t) {{
    t.addEventListener('click', function () {{
      var key = t.getAttribute('data-filter');
      setActive(key);
      if (history.replaceState) history.replaceState(null, '', key === 'all' ? location.pathname + location.search : '#' + key);
    }});
  }});

  q.addEventListener('input', apply);

  var deep = (location.hash || '').replace('#', '');
  if (deep) setActive(deep);

  var timer;
  function say(msg) {{
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(timer);
    timer = setTimeout(function () {{ toast.classList.remove('show'); }}, 1800);
  }}

  function legacyCopy(text) {{
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.top = '-1000px';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try {{ ok = document.execCommand('copy'); }} catch (err) {{ ok = false; }}
    document.body.removeChild(ta);
    return ok;
  }}

  grid.addEventListener('click', function (ev) {{
    var btn = ev.target.closest('.copy');
    if (!btn) return;
    ev.preventDefault();
    ev.stopPropagation();
    var url = btn.getAttribute('data-url');
    var done = function () {{
      btn.classList.add('done');
      var label = btn.querySelector('span');
      var old = label.textContent;
      label.textContent = '복사됨';
      say('링크를 복사했어요');
      setTimeout(function () {{ btn.classList.remove('done'); label.textContent = old; }}, 1600);
    }};
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(url).then(done, function () {{
        if (legacyCopy(url)) done(); else say('복사가 안 되면 카드를 길게 눌러 주세요');
      }});
    }} else if (legacyCopy(url)) {{
      done();
    }} else {{
      say('복사가 안 되면 카드를 길게 눌러 주세요');
    }}
  }});

  apply();
}})();
</script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(HTML)

by_cat = {}
for it in ITEMS:
    by_cat[it["cat"]] = by_cat.get(it["cat"], 0) + 1
print("items:", len(ITEMS), by_cat)
print(json.dumps([{"cat": it["cat"], "url": it["url"]} for it in ITEMS], ensure_ascii=False)[:200])

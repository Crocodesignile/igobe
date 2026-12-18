"""Write the product detail pages from one template: tiye/, hatshe/, akhen/ and unknown/ (each an index.html).

Run:  python3 build_detail.py
Edit the copy in SCENTS below, then run again. The copy marked TEMP is placeholder text until the real details arrive.
Pages share detail.css and detail.js; photographs live in assets/detail/.
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).parent
LOGO = (ROOT / "assets/logo.svg").read_text().replace("<svg ", '<svg aria-hidden="true" ', 1)
CONTACT = "mailto:hello@igobe.example"
SOON = "곧 오픈합니다. 조금만 기다려 주세요."

ORDER = ["hatshe", "akhen", "tiye"]
SCENTS = {
    "hatshe": {
        "name": "HATSHÉ",
        "kr": "하트셉수트",
        "sub": "The Power of Silence",
        "line": "시더우드와 베티버. 고요하고 단단합니다.",
        "price": "₩68,000",
        "colour": "노란빛",
        "story": [  # TEMP
            "하트셉수트는 스스로 파라오의 자리에 오른 여왕입니다. 파라오의 왕관과 수염을 갖추고 20년 넘게 이집트를 다스렸습니다.",
            "HATSHÉ는 신전의 질서와 고요한 권위를 세이지의 마른 풀 내음, 시더우드와 베티버의 단단한 나무 향으로 옮겼습니다. 화려하게 퍼지기보다, 가까이 다가와야 알 수 있는 향입니다.",
        ],
        "notes": [("Sage", "세이지"), ("Cedarwood", "시더우드"), ("Vetiver", "베티버")],
        "mood": ["권위", "강인함", "절제미"],
        "still": "still-hatshe.jpg",
    },
    "akhen": {
        "name": "AKHEN",
        "kr": "아케나텐",
        "sub": "The Eternal Sun",
        "line": "시트러스와 사프란. 뜨겁고 밝습니다.",
        "price": "₩68,000",
        "colour": "산호빛",
        "story": [  # TEMP
            "아케나텐은 수많은 신 대신 태양 원반 아텐 하나만을 섬긴 파라오입니다. 수도를 옮기고, 그림과 조각의 양식까지 바꿨습니다.",
            "AKHEN은 태양의 빛과 열기를 시트러스의 밝은 첫 향으로 시작해, 사프란과 앰버의 온기로 오래 남깁니다.",
        ],
        "notes": [("Citrus", "시트러스"), ("Saffron", "사프란"), ("Amber", "앰버")],
        "mood": ["태양", "신성함", "에너지"],
        "still": "still-akhen.jpg",
    },
    "tiye": {
        "name": "TIYE",
        "kr": "티예",
        "sub": "The Grace of a Queen",
        "line": "연꽃과 재스민. 화려하고 섬세합니다.",
        "price": "₩68,000",
        "colour": "청록빛",
        "story": [  # TEMP
            "티예는 아멘호테프 3세의 왕비이자, 이웃 나라 왕들이 직접 편지를 보낼 만큼 영향력이 컸던 인물입니다.",
            "TIYE는 달빛이 내려앉은 왕비의 정원을 떠올리며, 연꽃과 재스민의 꽃 향에서 부드러운 머스크로 이어집니다.",
        ],
        "notes": [("Lotus", "연꽃"), ("Jasmine", "재스민"), ("Soft musk", "부드러운 머스크")],
        "mood": ["우아함", "관능미", "화려함", "섬세함"],
        "still": "still-tiye.jpg",
    },
}

e = html.escape


def head(title, desc, current):
    cur = ' aria-current="page"'
    nav = "".join(
        f'<a class="t-ui{" is-wide" if k != current else ""}" href="../{k}/"{cur if k == current else ""}>{SCENTS[k]["name"]}</a>'
        for k in ORDER
    )
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://api.fontshare.com">
<link rel="preconnect" href="https://cdn.fontshare.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=switzer@300,400,500&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="../detail.css?v=10">
<script>document.documentElement.classList.add('js')</script>
</head>
<body{' class="has-buybar"' if current in SCENTS else ''}>
<header class="head">
  <a class="head__logo" href="../" aria-label="IGOBE 메인으로">{LOGO}<span class="head__latin t-ui" aria-hidden="true">IGOBE</span></a>
  <nav class="head__nav" aria-label="향">
    {nav}
    <a class="t-ui" href="../#shop">Shop</a>
  </nav>
</header>
"""


def foot():
    return f"""<footer class="sfoot">
  <div class="sfoot__mark" role="img" aria-label="IGOBE 자칼 심볼"></div>
  <div class="sfoot__grid">
    <p class="sfoot__lede kr">시간을 발굴하고, 감각을 깨우다.<br>조각형 고체 향수, IGOBE.</p>
    <nav class="sfoot__nav t-title" aria-label="Scents">
      <p class="sfoot__label t-small">Scents</p>
      <a href="../hatshe/">HATSHÉ</a>
      <a href="../akhen/">AKHEN</a>
      <a href="../tiye/">TIYE</a>
      <a href="../unknown/">UNKNOWN</a>
    </nav>
    <nav class="sfoot__nav t-title" aria-label="Site">
      <p class="sfoot__label t-small">Site</p>
      <a href="../">Home</a>
      <a href="../#shop">Shop</a>
      <a href="{CONTACT}">Contact</a>
    </nav>
  </div>
  <div class="sfoot__base t-small">
    <span>© 2026 IGOBE</span>
    <a href="#">맨 위로</a>
  </div>
  <p class="sfoot__note t-small kr">IGOBE는 실제로 판매하는 브랜드가 아닙니다. 학생이 졸업 작품으로 만든 가상의 브랜드입니다.</p>
</footer>
<p class="toast t-ui" role="status" aria-live="polite"></p>
<script src="../detail.js" defer></script>
</body>
</html>
"""


def card(k, img, label=None):
    s = SCENTS.get(k)
    name = s["name"] if s else "UNKNOWN"
    right = s["price"] if s else '<span class="is-demoted">Soon</span>'
    return f"""<a class="card" href="../{k}/" data-in>
      <div class="card__media"><img src="../assets/{img}" alt="{e(label or name)}" loading="lazy"></div>
      <div class="card__meta t-title"><span>{name}</span><span>{right}</span></div>
    </a>"""


def scent_page(k):
    s = SCENTS[k]
    n = s["name"]
    tiers = ["top", "mid", "base"]
    labels = ["첫 향 · Top", "가운데 향 · Heart", "마지막 향 · Base"]
    pyramid = "\n".join(
        f'<div class="tier tier--{t}"><span class="tier__label t-small">{lab}</span><span class="t-title">{en}</span><span class="t-small is-demoted">{kr}</span></div>'
        for t, lab, (en, kr) in zip(tiers, labels, s["notes"])
    )
    mood = "".join(f'<span class="chip t-small">{m}</span>' for m in s["mood"])
    story = "".join(f'<p class="t-body-lg kr">{e(p)}</p>' for p in s["story"])
    others = "\n    ".join(card(o, f"detail/{o}-pov.webp", f"{SCENTS[o]['name']} 조각을 두 손에 담은 모습") for o in ORDER if o != k)
    others += "\n    " + card("unknown", "detail/unknown.webp", "흙 속에 묻힌 UNKNOWN 케이스")

    return head(f"{n} — IGOBE", f"{n}, {s['line']}", k) + f"""
<main>
  <section class="hero" aria-labelledby="name">
    <div class="hero__media"><img src="../assets/detail/{k}-pov.webp" alt="두 손 위에 담긴 {s['colour']} {n} 고체 향수 조각" width="1200" height="1500" fetchpriority="high"></div>
    <div class="hero__info">
      <p class="t-ui is-muted">Solid perfume · {s['kr']} · {s['sub']}</p>
      <h1 class="hero__name t-display" id="name">{n}</h1>
      <p class="hero__line t-lead kr">{e(s['line'])}</p>
      <div class="hero__facts t-title">
        <div class="fact"><span class="is-demoted">가격</span><span>{s['price']}</span></div>
        <div class="fact"><span class="is-demoted">용량</span><span>8 g</span></div>
        <div class="fact"><span class="is-demoted">구성</span><span>피라미드 조각, 종이 케이스</span></div>
      </div>
      <div class="hero__actions"><button class="btn t-ui" type="button" data-reserve="{SOON}">예약하기</button></div>
    </div>
  </section>

  <section class="sec" aria-labelledby="story">
    <p class="sec__label t-ui" id="story">이야기</p>
    <div class="split">
      <div class="story__text" data-in>
        <h2 class="t-h1 kr">{s['kr']}에게서 태어난 향</h2>
        {story}
      </div>
      <div class="story__media" data-in><img src="../assets/detail/{k}-model.webp" alt="{n} 피라미드 패키지를 든 모델" loading="lazy" width="1200" height="1600"></div>
    </div>
  </section>

  <section class="sec" aria-labelledby="notes">
    <p class="sec__label t-ui" id="notes">향의 구성</p>
    <div class="notes">
      <div class="notes__intro" data-in>
        <h2 class="t-h1 kr">피라미드를 따라 내려가는 향</h2>
        <p class="t-body-lg kr">처음 닿는 향은 꼭대기에서 가볍게 피어나고, 시간이 지날수록 아래층의 깊은 향이 드러납니다.</p>
      </div>
      <div data-in>
        <div class="pyramid">
{pyramid}
        </div>
        <div class="notes__mood" aria-label="인상">{mood}</div>
      </div>
    </div>
  </section>

  <section class="sec" aria-labelledby="object">
    <p class="sec__label t-ui" id="object">오브제</p>
    <div class="object__grid">
      <figure class="object__a" data-in>
        <div><img src="../assets/detail/{k}-case.webp" alt="모래 위에 열린 {n} 케이스 안의 {s['colour']} 조각들" loading="lazy"></div>
        <figcaption class="t-small">케이스를 열면 쪼개진 조각들이 담겨 있습니다.</figcaption>
      </figure>
      <figure class="object__b" data-in>
        <div><img src="../assets/detail/{k}-hand.webp" alt="손바닥 위에 올린 {n} 조각" loading="lazy"></div>
        <figcaption class="t-small">조각 하나는 손끝에 쥘 만한 크기입니다.</figcaption>
      </figure>
      <div class="object__facts t-title" data-in>
        <div class="fact"><span class="is-demoted">형태</span><span>피라미드에서 쪼개진 조각</span></div>
        <div class="fact"><span class="is-demoted">색</span><span>{s['colour']}</span></div>
        <div class="fact"><span class="is-demoted">케이스</span><span>상형문자 패턴 종이 케이스</span></div>
      </div>
    </div>
  </section>

  <section class="sec" aria-labelledby="ritual">
    <div class="ritual__head" data-in>
      <p class="sec__label t-ui" id="ritual" style="margin:0">사용법</p>
      <h2 class="t-h1 kr">보기만 하지 말고, 쥐어 보세요</h2>
      <p class="t-body-lg kr">고체 향수는 체온에 닿아야 깨어납니다.</p>
    </div>
    <ol class="steps">
      <li class="step" data-in><span class="step__n t-ui">01</span><h3 class="t-title">꺼내기</h3><p class="t-body-lg kr">케이스를 열고 조각 하나를 꺼냅니다.</p></li>
      <li class="step" data-in><span class="step__n t-ui">02</span><h3 class="t-title">데우기</h3><p class="t-body-lg kr">손끝으로 몇 초간 쥐어 체온을 전합니다.</p></li>
      <li class="step" data-in><span class="step__n t-ui">03</span><h3 class="t-title">바르기</h3><p class="t-body-lg kr">손목이나 귀 뒤처럼 맥박이 뛰는 곳에 가볍게 문지릅니다.</p></li>
    </ol>
  </section>

  <section class="sec" aria-labelledby="info">
    <p class="sec__label t-ui" id="info">제품 정보</p>
    <div class="info t-title">
      <details><summary>용량</summary><p class="t-body-lg kr">8 g</p></details>
      <details><summary>지속 시간</summary><p class="t-body-lg kr">약 4~6시간. 피부와 환경에 따라 달라질 수 있습니다.</p></details>
      <details><summary>전성분</summary><p class="t-body-lg kr">추후 공개됩니다.</p></details>
      <details><summary>보관</summary><p class="t-body-lg kr">직사광선과 높은 온도를 피해 서늘한 곳에 보관해 주세요. 사용 후에는 케이스를 닫아 주세요.</p></details>
      <details><summary>주의사항</summary><p class="t-body-lg kr">상처나 피부 이상이 있는 부위에는 사용하지 마세요. 사용 중 이상이 생기면 사용을 멈추고 전문가와 상담해 주세요.</p></details>
    </div>
  </section>

  <section class="sec" aria-labelledby="more">
    <p class="sec__label t-ui" id="more">다른 향</p>
    <div class="others">
    {others}
    </div>
  </section>
</main>

<div class="buybar" role="region" aria-label="예약">
  <div><p class="t-title">{n}</p><p class="t-small is-demoted">{s['price']} · 8 g</p></div>
  <button class="btn t-ui" type="button" data-reserve="{SOON}">예약하기</button>
</div>
""" + foot()


def unknown_page():
    cards = "\n    ".join(card(o, f"detail/{o}-pov.webp", f"{SCENTS[o]['name']} 조각을 두 손에 담은 모습") for o in ORDER)
    return head("UNKNOWN — IGOBE", "UNKNOWN, The Forgotten Secret. 이름과 정체가 지워진 봉인된 존재.", "unknown") + f"""
<main>
  <section class="sealed" aria-labelledby="name">
    <div class="sealed__media"><img src="../assets/detail/unknown.webp" alt="갈라진 흙 사이에 묻힌 UNKNOWN 케이스" width="846" height="1080" fetchpriority="high"></div>
    <div class="sealed__text" data-in>
      <p class="t-ui is-muted">Unreleased · The Forgotten Secret</p>
      <h1 class="t-display" id="name">UNKNOWN</h1>
      <p class="t-lead kr">이름과 정체가 지워진, 봉인된 존재.</p>
      <p class="t-body-lg kr">네 번째 향은 아직 붕대에 싸여 있습니다. 인센스와 파촐리, 머스크의 서늘하고 어두운 향으로 준비하고 있습니다.</p>
    </div>
  </section>

  <section class="sec" aria-labelledby="more">
    <p class="sec__label t-ui" id="more">먼저 만나 볼 향</p>
    <div class="others">
    {cards}
    </div>
  </section>
</main>
""" + foot()


# ---------- the people behind the scents: <scent>/story/ ----------
# Each page: who the person was, the scene the photographs stage, and how that became the scent.
FACES = {
    "hatshe": {
        "role": "스스로 파라오가 된 여왕",
        "lead": "하트셉수트는 왕의 딸로 태어나, 스스로 파라오의 자리에 올랐습니다.",
        "facts": [("시대", "기원전 15세기, 제18왕조"), ("자리", "파라오"), ("상징", "태양, 신전, 오벨리스크")],
        "hero": "hatshe-throne",
        "chapters": [
            ("인물", "20년 넘게 이집트를 다스린 여왕", "hatshe-story", "어두운 신전의 돌 왕좌에 앉은 HATSHÉ 모델", [
                "하트셉수트는 투트모세 1세의 딸입니다. 어린 왕을 대신해 나라를 맡았다가, 몇 해 뒤 스스로 파라오가 되었습니다.",
                "파라오의 왕관과 수염을 갖춘 모습으로 기록되었고, 20년 넘게 이집트를 다스렸습니다.",
            ]),
            ("장면", "전쟁보다 건축과 교역을 남겼습니다", "hatshe-stairs", "기둥 사이로 햇빛이 쏟아지는 신전 계단에 선 HATSHÉ 모델", [
                "절벽 아래에 층층이 올린 신전을 짓고, 카르나크에 오벨리스크를 세웠습니다.",
                "먼 나라 푼트로 배를 보내 향나무와 향료를 들여왔습니다. 사진 속 기둥과 계단, 곧게 떨어지는 빛은 그 신전의 질서를 옮긴 것입니다.",
            ]),
            ("향", "가까이 다가와야 알 수 있는 향", "hatshe-model", "노란 HATSHÉ 피라미드 패키지를 든 모델", [
                "HATSHÉ는 그 고요한 권위를 향으로 옮겼습니다. 세이지의 마른 풀 내음으로 시작해, 시더우드와 베티버의 단단한 나무 향으로 남습니다.",
            ]),
        ],
        "gallery": [("hatshe-rim", "해 질 녘 해를 등지고 선 HATSHÉ 모델의 옆모습")],
    },
    "akhen": {
        "role": "태양만을 섬긴 파라오",
        "lead": "아케나텐은 수많은 신 대신 태양 하나만을 바라본 파라오입니다.",
        "facts": [("시대", "기원전 14세기, 제18왕조"), ("자리", "파라오"), ("상징", "태양 원반 아텐")],
        "hero": "akhen-story",
        "chapters": [
            ("인물", "이름까지 바꾼 왕", "akhen-close", "모래바람 속에서 해를 등진 AKHEN 모델의 얼굴", [
                "아케나텐은 아멘호테프 3세와 왕비 티예의 아들입니다. 처음 이름은 아멘호테프 4세였습니다.",
                "왕이 된 뒤 태양 원반 아텐만을 섬기기로 하고, 이름을 '아텐에게 이로운 자'라는 뜻의 아케나텐으로 바꿨습니다.",
            ]),
            ("장면", "빈 땅에 세운 태양의 도시", "akhen-story", "해를 등지고 모래 언덕에 앉은 AKHEN 모델", [
                "아무것도 없던 사막에 새 수도 아케타텐을 세웠습니다. 신전에는 지붕을 두지 않아 햇빛이 그대로 들어왔습니다.",
                "그림과 조각의 양식도 바뀌었습니다. 사진 속 인물이 늘 해를 등지고 있는 것은 그 때문입니다.",
            ]),
            ("향", "빛으로 시작해 온기로 남는 향", "akhen-model", "모래 위에 누워 산호빛 AKHEN 피라미드 패키지를 든 모델", [
                "AKHEN은 태양의 빛과 열기를 향으로 옮겼습니다. 시트러스의 밝은 첫 향으로 시작해, 사프란과 앰버의 온기로 오래 남습니다.",
            ]),
        ],
        "gallery": [],
    },
    "tiye": {
        "role": "왕들이 편지를 보낸 왕비",
        "lead": "티예는 왕족이 아닌 집안에서 태어나, 가장 큰 영향력을 가진 왕비가 되었습니다.",
        "facts": [("시대", "기원전 14세기, 제18왕조"), ("자리", "아멘호테프 3세의 왕비"), ("상징", "달빛, 연꽃, 호수")],
        "hero": "tiye-story",
        "chapters": [
            ("인물", "왕의 곁에서 나라를 움직인 사람", "tiye-throne", "등잔불이 켜진 밤, 금빛 왕좌에 앉은 TIYE 모델", [
                "티예는 아멘호테프 3세의 왕비이자 아케나텐의 어머니입니다. 왕족 출신이 아니었지만, 왕의 기록마다 이름이 함께 새겨졌습니다.",
                "이웃 나라의 왕이 티예에게 직접 편지를 보낼 만큼, 나라 안팎의 일에 깊이 관여했습니다.",
            ]),
            ("장면", "왕비를 위해 만든 호수", "tiye-story", "해 진 뒤 연못가에 앉은 TIYE 모델", [
                "아멘호테프 3세는 티예를 위해 큰 호수를 만들고, 그 일을 돌에 새겨 남겼습니다.",
                "사진 속 저녁의 연못과 연꽃은 그 호수에서 가져온 장면입니다. 해가 진 뒤의 푸른 빛으로 달의 시간을 담았습니다.",
            ]),
            ("향", "꽃에서 머스크로 이어지는 향", "tiye-lotus", "연못가에 앉아 흰 연꽃을 들여다보는 TIYE 모델", [
                "TIYE는 달빛이 내려앉은 왕비의 정원을 향으로 옮겼습니다. 연꽃과 재스민의 꽃 향에서 부드러운 머스크로 이어집니다.",
            ]),
        ],
        "gallery": [("tiye-pool", "푸른 저녁 연꽃 연못가에 선 TIYE 모델")],
    },
}


def face_page(k):
    s, f = SCENTS[k], FACES[k]
    n = s["name"]
    facts = "".join(f'<div class="fact"><span class="is-demoted">{a}</span><span>{b}</span></div>' for a, b in f["facts"])
    facts += f'<div class="fact"><span class="is-demoted">향</span><span>{n} · {e(s["line"].split(".")[0])}</span></div>'
    chapters = ""
    for i, (label, title, img, alt, paras) in enumerate(f["chapters"]):
        body = "".join(f'<p class="t-body-lg kr">{e(p)}</p>' for p in paras)
        chapters += f"""
  <section class="sec" aria-labelledby="c{i}">
    <p class="sec__label t-ui" id="c{i}">{i + 1:02d} · {label}</p>
    <div class="split{' split--flip' if i % 2 else ''}">
      <div class="story__text" data-in>
        <h2 class="t-h1 kr">{e(title)}</h2>
        {body}
      </div>
      <div class="story__media" data-in><img src="../assets/detail/{img}.webp" alt="{e(alt)}" loading="lazy" width="1200" height="1600"></div>
    </div>
  </section>
"""
    gallery = ""
    if f["gallery"]:
        figs = "".join(f'<div class="wide__media" data-in><img src="../assets/detail/{g}.webp" alt="{e(a)}" loading="lazy" width="1200" height="1600"></div>' for g, a in f["gallery"])
        gallery = f'\n  <section class="sec sec--wide" aria-label="사진">{figs}</section>\n'
    others = "\n    ".join(
        f"""<a class="card" href="../{o}/story/" data-in>
      <div class="card__media"><img src="../assets/detail/{FACES[o]['hero']}.webp" alt="{SCENTS[o]['name']} 모델" loading="lazy"></div>
      <div class="card__meta t-title"><span>{SCENTS[o]['name']}</span><span class="kr is-demoted">{SCENTS[o]['kr']}</span></div>
    </a>"""
        for o in ORDER if o != k
    )
    page = head(f"{s['kr']} — IGOBE", f"{s['kr']}, {f['role']}. {n} 향의 모티브가 된 인물.", "face-" + k) + f"""
<main>
  <section class="hero" aria-labelledby="name">
    <div class="hero__media"><img src="../assets/detail/{f['hero']}.webp" alt="{n} 모델" width="1200" height="1600" fetchpriority="high"></div>
    <div class="hero__info">
      <p class="t-ui is-muted">인물 · {s['sub']}</p>
      <h1 class="hero__name t-display kr" id="name">{s['kr']}</h1>
      <p class="hero__line t-lead kr">{e(f['lead'])}</p>
      <div class="hero__facts t-title">{facts}</div>
      <div class="hero__actions hero__actions--keep"><a class="btn t-ui" href="../{k}/">{n} 향 보기</a></div>
    </div>
  </section>
{chapters}{gallery}
  <section class="sec" aria-labelledby="more">
    <p class="sec__label t-ui" id="more">다른 인물</p>
    <div class="others others--two">
    {others}
    </div>
  </section>
</main>
""" + foot()
    # these pages sit one folder deeper than the scent pages
    return page.replace('="../', '="../../')


for k in ORDER:
    out = ROOT / k / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(scent_page(k))
    print(out)
    out = ROOT / k / "story" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(face_page(k))
    print(out)
out = ROOT / "unknown" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(unknown_page())
print(out)

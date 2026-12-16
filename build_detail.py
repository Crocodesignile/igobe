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
            "하트셉수트는 스스로 파라오의 자리에 오른 여왕입니다. 파라오의 왕관과 수염을 갖추고 이십 년 넘게 이집트를 다스렸습니다.",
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
<link rel="stylesheet" href="../detail.css?v=7">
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


for k in ORDER:
    out = ROOT / k / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(scent_page(k))
    print(out)
out = ROOT / "unknown" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(unknown_page())
print(out)

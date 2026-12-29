#!/usr/bin/env python3
"""Puts the short scene 'See it working' right after the logo into the four older videos, and shortens the logo to about 2 seconds. Nothing else changes.
Asked by the owner on 30 Dec 2026. Run it again after one of their make_*.py files.     python3 studio/add_live.py
The pictures were recorded from the real programs (studio/record/see_it.py)."""
import html
import json
import re
from pathlib import Path

from screens import SCRCSS, SCRJS, Player

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
ch, g = NS["ch"], NS["g"]
RED, GRN, YEL = "#ff8f8f", "#58c17c", "#ffd43b"
SAY = {
    "pfa_phone_distraction": ["पहले इसे चलते हुए देखिए। कैमरे की जगह हमने एक नमूना फ़ोटो लगाई है। योलो ने इंसान को पहचाना, और उसके हाथ का फ़ोन भी।",
                              "ऊपर फ़ोन वाला टाइमर दौड़ रहा है। पाँच सेकंड हुए, और मैसेज निकल गया, मुझे नीचे रखो! अब इसे एक-एक क़दम बनाते हैं।"],
    "pfa_person_alert": ["पहले इसे चलते हुए देखिए। फ़ोन के कैमरे की जगह यहाँ एक नमूना फ़ोटो है। स्विच ऑन किया, और योलो ने इंसान के चारों तरफ़ डिब्बा बना दिया।",
                         "नीचे लिखा आया, एक इंसान, और अलर्ट निकल गया, इसी फ़ोटो के साथ। अब इसे एक-एक क़दम बनाते हैं।"],
    "pfa_weather_alert": ["पहले इसे चलते हुए देखिए। शहर का नाम लिखा, और उस दिन का असली पूर्वानुमान सामने आ गया। हर घंटे बारिश की संभावना कितनी है, सब दिख रहा है।",
                          "साठ प्रतिशत से ऊपर वाला समय मिल गया, और छाता वाला मैसेज तैयार। अब इसे एक-एक क़दम बनाते हैं।"],
    "pfa_claude_cronjob": ["पहले इसे चलते हुए देखिए। एक कमांड ने पाँच वेबसाइटें खोलकर जाँच लीं। सब ठीक हैं, इसलिए कोई मैसेज नहीं।",
                           "फिर हमने जान-बूझकर एक ऐसा पेज जोड़ा, जो है ही नहीं। वो तुरंत पकड़ा गया, और सिर्फ़ उसी का मैसेज बना। अब देखते हैं, यह रोज़ ख़ुद कैसे चले।"],
}
SFX = {"pfa_phone_distraction": [[1, 4.6, "ding"]], "pfa_person_alert": [[1, 2.6, "ding"]], "pfa_weather_alert": [[1, 2.6, "ding"]], "pfa_claude_cronjob": [[1, 5.0, "impact"]]}
card = lambda x, y, w, h, t, p, a, c=YEL, q=34: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:22px;background:#192c4b;box-shadow:inset 0 0 0 2px #35507c,0 18px 50px #0006;padding:34px 40px;box-sizing:border-box" {a}><div style="font:800 46px/1.2 Inter;color:{c}">{t}</div><div style="font:500 {q}px/1.4 Inter;color:#dbe6f5;margin-top:14px">{p}</div></div>'
note = lambda x, y, t, a: f'<div style="position:absolute;left:{x}px;top:{y}px;font:600 29px Inter;color:#b9c9e0" {a}>{t}</div>'
msg = lambda y, t, a: f'<div style="position:absolute;left:1290px;top:{y}px;width:560px;border-radius:26px;background:#0e1621;box-shadow:inset 0 0 0 2px #2b5278,0 18px 50px #0008;padding:24px 28px 30px;box-sizing:border-box" {a}><div style="font:700 27px Inter;color:#6ab3f3">The message</div><div style="margin-top:14px;border-radius:18px;background:#182533;color:#fff;font:600 32px/1.4 Inter;padding:20px 24px;white-space:pre-line">{t}</div></div>'
W_ = dict(x=70, y=235, w=1170, h=700, wide=(1280, 900))


def scene(video, P, LOG):
    if video == "pfa_phone_distraction":
        assert LOG["phone_got"] and "5 seconds" in LOG["phone_got"][0]
        return (P.show("live", **W_, keys=[(0, None, 0, "phone_a", [250, 60, 780], None), (0, "कैमरे", .3, "phone_b1", None, None), (0, "योलो", 0, "phone_b1", [270, 330, 720], None), (0, "और उसके", 0, "phone_b2", [560, 470, 380], None), (1, None, .1, "phone_b2", [250, 170, 780], None), (1, "दौड़", 0, "phone_b3", None, None), (1, "पाँच", 0, "phone_b4", None, None), (1, "निकल", 0, "phone_b5", None, None), (1, "अब इसे", 0, "phone_c", [250, 90, 780], None)], a=g(0, .05, fx="pop"), title="streamlit run app.py")
                + card(1290, 235, 560, 190, "👤 + 📱", "a person, and a phone in the hand", g(0, w="पहचाना", fx="pop"))
                + card(1290, 450, 560, 170, "⏱️ 5 seconds", "you choose the limit", g(1, w="पाँच", fx="pop"), GRN) + msg(645, html.escape(LOG["phone_got"][0]), g(1, w="मैसेज", fx="pop"))
                + note(80, 960, "Sample photo instead of the webcam: James Sutton, CC0 · a small test server instead of Telegram", g(0, w="नमूना", fx="pop")))
    if video == "pfa_person_alert":
        assert LOG["person_got"] and "Person detected (1)" in LOG["person_got"][0]
        return (P.show("live", **W_, keys=[(0, None, 0, "person_a", [250, 60, 780], None), (0, "ऑन", 0, "person_c", None, None), (0, "योलो", 0, "person_c", [430, 420, 420], None), (1, None, .1, "person_c", [250, 270, 780], None), (1, "एक इंसान", 0, "person_c", [255, 560, 480], None), (1, "अब इसे", 0, "person_d", [250, 60, 900], None)], a=g(0, .05, fx="pop"), title="streamlit run app.py")
                + card(1290, 235, 560, 210, "👤 person 0.69", "YOLO is 69% sure. We ask for 50%", g(0, w="डिब्बा", fx="pop"))
                + msg(480, "🖼️ the photo\n" + html.escape(LOG["person_got"][0]), g(1, w="अलर्ट", fx="pop"))
                + note(80, 960, "Sample photo instead of the phone camera: Verne Ho, CC0 · a small test server instead of Telegram", g(0, w="नमूना", fx="pop")))
    if video == "pfa_weather_alert":
        t = [x for x in LOG["rain_run"] if x]
        assert t[0].startswith("☔") and LOG["rain_got"]
        return (P.show("live", **W_, keys=[(0, None, 0, "rain_a", [250, 40, 780], None), (0, "शहर", .3, "rain_b", None, None), (0, "असली", 0, "rain_c", None, None), (0, "हर घंटे", 0, "rain_c", [250, 330, 780], None), (1, None, .1, "rain_c", [250, 180, 780], None), (1, "अब इसे", 0, "rain_c", [250, 40, 900], None)], a=g(0, .05, fx="pop"), title="streamlit run app.py")
                + card(1290, 235, 560, 190, f"☔ {LOG['city']}", "the real forecast, night of 29 December 2026", g(0, w="असली", fx="pop"), q=30)
                + msg(460, html.escape("\n".join(t)), g(1, w="मैसेज", fx="pop"))
                + note(80, 960, "Weather data by Open-Meteo.com (CC BY 4.0) · a small test server instead of Telegram", g(0, w="पूर्वानुमान", fx="pop")))
    one, two = LOG["night_1"], LOG["night_2"]
    assert sum(x.startswith("OK") for x in one) == 5 and "Nothing changed" in one[-1] and any(x.startswith("BAD") and "Broken" in x for x in two) and sum(x.startswith("OK") for x in two) == 5, (one, two)
    row = lambda x, a: f'<div style="white-space:pre;color:{GRN if x.startswith("OK") else RED if x.startswith("BAD") else YEL}" {a}>{html.escape(x)}</div>'
    say = html.escape(two[-1].split("Message: ")[1].split(" (Telegram")[0])
    term = lambda y, h, t, rows, a: f'<div class="win term" style="left:70px;top:{y}px;width:1170px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{t}</span></div><div class="body" style="font-size:29px;line-height:1.55">{rows}</div></div>'
    return (term(235, 400, "python check_sites.py", "".join(row(x, g(0, round(.25 * i, 2), w="पाँच")) for i, x in enumerate(one[:-1])) + row(one[-1], g(0, w="कोई मैसेज")), g(0, .05, fx="pop"))
            + term(665, 330, "python check_sites.py --break", "".join(row(x, g(1, round(.2 * i, 2), w="तुरंत")) for i, x in enumerate(two[3:-1])) + row("Message: 1", g(1, w="मैसेज")), g(1, .1, fx="pop"))
            + card(1290, 235, 560, 210, "5 / 5 ✅", "opened, words found, certificate read", g(0, w="सब ठीक", fx="pop"), GRN)
            + msg(665, say, g(1, w="मैसेज", fx="pop"))
            + note(1300, 480, "Our real run, 29 December 2026", g(0, w="ठीक", fx="pop")))


def main():
    for video, say in SAY.items():
        P = Player("see_it", {"live": say})
        f = HERE / f"specs/{video}.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        d["scenes"] = [s for s in d["scenes"] if s["id"] != "live"]
        i = [s["id"] for s in d["scenes"]].index("intro")
        d["scenes"][i].update(hold=1.8, sfx=[[0, "whoosh"], [.72, "impact"], [1.6, "whoosh"]])
        d["scenes"].insert(i + 1, dict(id="live", label="See it working", say=say, sfx=SFX[video]))
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        part = f'<!--live--><section class="scene" data-scene="live">{SCRCSS}{ch("THE REAL PROGRAM", "See it working")}{scene(video, P, P.log)}</section><!--/live-->'
        for t in re.findall(r"<[^>]*data-s=[^>]*>", part):
            s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
            assert not w or w[1] in say[int(s)], (video, s, w[1])
        t = HERE / f"templates/{video}.html"
        page = re.sub(r"<!--live-->.*?<!--/live-->|<!--livejs-->.*?<!--/livejs-->", "", t.read_text(encoding="utf-8"), flags=re.S)
        for a, b in (("warp(el,t){ t=t/0.75;", "warp(el,t,s){ t=t/0.75*(s&&s.dur<3.5?4.65/s.dur:1);"), ("intro(w,t){ t=t/0.75;", "intro(w,t,s){ t=t/0.75*(s&&s.dur<3.5?4.65/s.dur:1);")):
            page = page.replace(a, b)
        assert "warp(el,t,s){ t=t/0.75*(s" in page and "intro(w,t,s){ t=t/0.75*(s" in page, video
        k = page.index("<script>")
        page = page[:k] + part + page[k:]
        page = page.replace("</body>", f"<!--livejs--><script>{SCRJS}</script><!--/livejs--></body>")
        t.write_text(page, encoding="utf-8")
        print("ok", video)


if __name__ == "__main__":
    main()

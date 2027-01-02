"""How well does the AI of build_it read? Invented messages, each with what a person reads in them. Result of every line, then: right, found by doubts(), not found."""
import sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE / "build_it"), str(HERE / "build_it/steps")]
import ai
from step4_doubts import doubts
K, T, D, S = "kurta", "t-shirt", "dupatta", "school shirt"
M = [("60 kurte chahiye school ke liye, 20 M aur 40 L", [(K, 20), (K, 40)]), ("100 T-shirts chahiye, 50 M aur 50 L", [(T, 50), (T, 50)]), ("Need 100 T-shirts, 50 M, 50 L, before Friday", [(T, 50), (T, 50)]),
 ("college fest: 100 tshirt, 30 S, 40 M, 30 L", [(T, 30), (T, 40), (T, 30)]), ("12 dupatta red", [(D, 12)]), ("5 kurta L aur 5 dupatta", [(K, 5), (D, 5)]), ("80 school shirts, size 32: 30, size 34: 50", [(S, 30), (S, 50)]),
 ("mujhe 25 t-shirt M aur 15 t-shirt XL chahiye 10 March tak", [(T, 25), (T, 15)]), ("3 kurte M", [(K, 3)]), ("total 90 kurte, 45 M, 30 L, 15 XL", [(K, 45), (K, 30), (K, 15)]), ("kurta 10 M 10 L 10 XL", [(K, 10)] * 3),
 ("50 t-shirt safed aur 50 kaali", [(T, 50), (T, 50)]), ("Hello, 20 kurtas size L for our staff, deliver by 12 January", [(K, 20)]), ("do darjan dupatta", [(D, 24)]), ("2 dozen t-shirts", [(T, 24)]), ("60 kurte, aadhe M aadhe L", [(K, 30), (K, 30)]),
 ("15 school shirt size 28, 10 size 30, 5 size 32", [(S, 15), (S, 10), (S, 5)]), ("200 T-shirts for a run. 80 M, 80 L, 40 XL", [(T, 80), (T, 80), (T, 40)]), ("ek kurta XL", [(K, 1)]), ("40 kurta: 20 M + 20 L, aur 10 dupatta", [(K, 20), (K, 20), (D, 10)]),
 ("10 caps aur 30 t-shirt M", [(T, 30)]), ("hume 120 t-shirt chahiye, 60 medium 60 large", [(T, 60), (T, 60)]), ("35 kurta M, 15 kurta L", [(K, 35), (K, 15)]), ("school ke liye 150 shirt, 75 size 30 aur 75 size 32", [(S, 75), (S, 75)]),
 ("dupatta 8 laal 7 neela", [(D, 8), (D, 7)]), ("6 kurta. nahi, 9 kurta", [(K, 9)]), ("rate kya lagega 55 t-shirt L ka", [(T, 55)]), ("Bhaiya 18 M aur 22 L kurta", [(K, 18), (K, 22)]), ("30 t-shirt chahiye 499 se kam mein", [(T, 30)]), ("50 kurte, 25 M, 25 L. Aur 50 dupatta", [(K, 25), (K, 25), (D, 50)])]
for model in sys.argv[1:] or [ai.MODEL]:
    ai.MODEL = model; n = [0, 0, 0]; took = []
    for text, want in M:
        t = time.time(); got = ai.read(text); took.append(time.time() - t); w = doubts(got, text)
        ok = sorted((p, k) for p, _, k in got) == sorted(want); n[0 if ok else 1 if w else 2] += 1
        print(model, "OK   " if ok else "FOUND" if w else "MISSED", got, "|", text, "|", w, round(took[-1], 1), flush=True)
    print("RESULT", model, "right", n[0], "found", n[1], "not found", n[2], "of", len(M), "seconds", round(sum(took) / len(took), 1), flush=True)

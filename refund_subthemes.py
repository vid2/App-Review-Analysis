"""Second-pass analysis: what is going wrong INSIDE the 'Refunds / support' theme?
Run after analysis.ipynb:  python3 refund_subthemes.py
Keyword rules are approximate and reviews can fall into several groups, so shares overlap and do not sum to 100%."""
import re
import pandas as pd

df = pd.read_csv("data/raw_reviews.csv")[["content", "score", "thumbsUpCount"]].dropna(subset=["content"])
df["content"] = df["content"].astype(str).str.strip()
df = df[df["content"].str.len() >= 15].drop_duplicates("content")
df["t"] = df["content"].str.lower()

WHOLE_WORD = {"bot", "ai", "ban"}   # short words: match whole words only ("bot" must not match "bottle")

def hit(text, kws):
    for k in kws:
        k = k.strip()
        pattern = r"\b" + re.escape(k) + (r"\b" if k in WHOLE_WORD else "")
        if re.search(pattern, text):
            return True
    return False

CORE = ["refund", "support", "customer care", "no response", "complaint", "money back", "compensat", "customer service"]
SUB = {
    "Item problem that triggered the claim (missing / wrong / damaged / expired)": ["missing", "wrong", "damag", "expired", "stale", "leak", "defect", "rotten", "improper", "torn"],
    "Refund / return denied or rejected": ["refund denied", "no refund", "not refund", "won't refund", "wont refund", "refused", "reject", "declin", "denied", "no return", "not accept", "no replacement", "denying"],
    "No human reachable / no reply / bot": ["ai", "bot", "automated", "chatbot", "no one", "nobody", "cannot connect", "can't connect", "not respond", "no response", "no reply", "not pick", "unresponsive", "ignored"],
    "Refund delayed or not received": ["not received", "not credited", "not recieved", "still waiting", "not initiated", "haven't received", "pending", "working days", "weeks"],
    "Photo / video proof or open-box rule mentioned": ["open box", "open delivery", "photo", "video", "proof", "evidence"],
}

m = df[df["t"].apply(lambda s: hit(s, CORE))]
n = len(m)
print(f"Cleaned reviews: {len(df)} | Refund/support reviews: {n} ({n/len(df)*100:.0f}%) | 1-star share inside: {(m.score==1).mean()*100:.0f}%")
one = df[df.score == 1]
print(f"1-star reviews: {len(one)} | of which mention refund/support: {one['t'].apply(lambda s: hit(s, CORE)).sum()}")
rows = []
for name, kws in SUB.items():
    c = int(m["t"].apply(lambda s: hit(s, kws)).sum())
    rows.append({"subtheme": name, "reviews": c, "share_of_refund_reviews_pct": round(c / n * 100)})
out = pd.DataFrame(rows).sort_values("reviews", ascending=False)
print(out.to_string(index=False))
out.to_csv("data/refund_subthemes.csv", index=False)

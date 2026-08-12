#!/usr/bin/env python3
"""Sinh assets/js/publications.js tu file ly lich (.docx).

Chay:  python tools/gen_publications.py duong/dan/ly-lich.docx
"""
import json, re, sys, pathlib, collections

try:
    import docx
except ImportError:
    sys.exit("Can cai: pip install python-docx")

# Bang trong file ly lich: chi so -> loai cong bo
TABLES = {8: "intl-journal", 9: "dom-journal", 10: "intl-conf", 11: "dom-conf"}

# Moi cach viet ten chu nhiem xuat hien trong danh muc — dung de in dam.
PI_VARIANTS = ["Trung Nghia Tran", "Trung-Nghia Tran", "Tran Trung Nghia",
               "Trung Nghia TRAN", "Nghia Trung Tran", "Nghia Tran Trung",
               "Tran TrungNghia", "Trần Trung Nghĩa",
               "T.T. Nghĩa", "TT. Nghĩa", "T.T.Nghĩa", "Trần Trung Nghia"]

# tu khoa -> the chu de
TOPICS = [
    ("EIT",     r"electrical impedance|impedance tomography|bio-impedance|cole parameter|impedance signal"),
    ("MWT",     r"microwave"),
    ("AI",      r"deep learning|neural network|machine learning|efficientnet|mobilenet|vision transformer|"
                r"efficientdet|xception|convolutional|segmentation|classif|detection of covid|anomaly detection"),
    ("Optics",  r"transillumination|near-infrared|near infrared|\bnir\b|scattering|monte carlo|"
                r"light propagation|optical|photon|turbid|point spread|tomography imaging"),
    ("Sensing", r"sensor|sensing|glucose|photoelectrochem|electrochem|biosensor|spectromet|"
                r"food quality|banana|apple|fruit|residue|micropump|microfluidic"),
    ("Laser",   r"laser|low-level|low power|therapy|treatment|burn|acupunct"),
]


def year_of(text):
    yrs = re.findall(r"\b(19[89]\d|20[0-4]\d)\b", text)
    return int(yrs[-1]) if yrs else None


def tags_of(text):
    # Bo dau gach noi de "Deep-Learning-Based" khop voi tu khoa "deep learning".
    low = re.sub(r"[-\u2010-\u2015]", " ", text.lower())
    return [name for name, pat in TOPICS if re.search(pat, low)]


def clean_if(raw):
    """Chuan hoa diem IF: '2838' la loi go cua 2.838."""
    raw = (raw or "").strip().replace(",", ".")
    try:
        v = float(raw)
    except ValueError:
        return None
    if v == 0:
        return None
    # Ly lich co vai o bi mat dau cham: '2838' that ra la 2.838.
    # Khong tap chi nao trong danh muc co IF > 20 nen chia cho 10 den khi hop ly.
    while v > 20:          # 2838 -> 283.8 -> 28.38 -> 2.838
        v /= 10
    return round(v, 3)


def cells(row):
    out = []
    for c in row.cells:
        t = c.text.strip().replace("\n", " ")
        t = re.sub(r"\s+", " ", t)
        if not out or out[-1] != t:
            out.append(t)
    return out


def main(path):
    doc = docx.Document(path)
    pubs, seen = [], set()

    for idx, kind in TABLES.items():
        for row in doc.tables[idx].rows[1:]:
            c = cells(row)
            if len(c) < 2 or not c[1]:
                continue
            citation = c[1]
            if citation in seen:
                continue
            seen.add(citation)

            index = ""
            impact = None
            for field in c[2:]:
                if re.search(r"Web of Science|Scopus|IEEE|Tạp chí quốc tế khác", field):
                    index = field
                elif clean_if(field) and impact is None and field.strip() != "0":
                    impact = clean_if(field)

            pubs.append({
                "year": year_of(citation),
                "kind": kind,
                "citation": citation,
                "index": index,
                "if": impact,
                "tags": tags_of(citation),
            })

    pubs = [p for p in pubs if p["year"]]
    pubs.sort(key=lambda p: (-p["year"], p["citation"]))

    out = pathlib.Path(__file__).resolve().parent.parent / "assets/js/publications.js"
    js = [
        "/* ===========================================================================",
        "   DANH MUC CONG BO — sinh tu dong tu ly lich khoa hoc.",
        "   Sinh lai:  python tools/gen_publications.py <ly-lich.docx>",
        "   Them bai le: chen mot khoi {...} vao dau mang PUBLICATIONS.",
        "   ======================================================================== */",
        "",
        "var HIGHLIGHT_AUTHORS = " + json.dumps(sorted(set(PI_VARIANTS), key=len, reverse=True), ensure_ascii=False) + ";",
        "",
        "var PUBLICATIONS = [",
    ]
    for p in pubs:
        js.append("  " + json.dumps(p, ensure_ascii=False) + ",")
    js += ["];", ""]
    out.write_text("\n".join(js), encoding="utf-8")

    # thong ke de doi chieu
    by_kind = collections.Counter(p["kind"] for p in pubs)
    by_tag = collections.Counter(t for p in pubs for t in p["tags"])
    scie = sum(1 for p in pubs if "SCIE" in p["index"])
    print(f"Tong: {len(pubs)} cong bo -> {out}")
    print("Theo loai :", dict(by_kind))
    print("Theo chu de:", dict(by_tag))
    print("SCIE:", scie, "| co IF:", sum(1 for p in pubs if p["if"]))
    print("Nam:", min(p['year'] for p in pubs), "-", max(p['year'] for p in pubs))
    print("Khong gan duoc the:", sum(1 for p in pubs if not p["tags"]))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "cv.docx")

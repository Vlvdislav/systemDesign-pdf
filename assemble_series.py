"""Merge the six volumes, preserving navigable bookmarks and internal links.

Run with Python 3 and PyMuPDF installed from the repository root.
"""
from pathlib import Path
import fitz

root = Path(__file__).resolve().parent
names = [
    "Сети, вычисления и контракты backend-систем",
    "Данные, кэширование и масштабирование",
    "Распределённые данные и события",
    "Архитектура, надёжность и безопасность",
    "Методология и проектирование систем",
    "Практикум по проектированию систем",
]
combined = fitz.open()
toc = []
expected_links = 0
for number, name in enumerate(names, 1):
    with fitz.open(root / f"System-Design-Handbook-RU-Vol-{number:02}.pdf") as source:
        offset = len(combined)
        combined.insert_pdf(source, links=False, annots=False)
        toc.append([1, f"Том {number}. {name}", offset + 1])
        toc.extend([level+1, title, page+offset]
                   for level, title, page in source.get_toc() if page > 0)
        for page in source:
            dst = combined[offset + page.number]
            for link in page.get_links():
                if link["kind"] == fitz.LINK_URI:
                    dst.insert_link({"kind": fitz.LINK_URI, "from": link["from"],
                                     "uri": link["uri"]})
                elif link["kind"] in (fitz.LINK_NAMED, fitz.LINK_GOTO) and link.get("page", -1) >= 0:
                    target = source[link["page"]]
                    point = link.get("to", fitz.Point(0, 0))
                    if link["kind"] == fitz.LINK_NAMED:
                        point = point * target.transformation_matrix
                    dst.insert_link({"kind": fitz.LINK_GOTO, "from": link["from"],
                                     "page": offset+link["page"], "to": point,
                                     "zoom": link.get("zoom", 0)})
                else:
                    raise ValueError(f"Unresolved link: volume {number}, page {page.number+1}: {link}")
                expected_links += 1

combined.set_toc(toc)
combined.set_metadata({"title": "System Design Handbook — полное издание",
                       "author": "Учебник для backend-разработчиков"})
out = root / "System-Design-Handbook-RU-Complete.pdf"
combined.save(out, garbage=4, deflate=True)
combined.close()
with fitz.open(out) as check:
    links = [link for page in check for link in page.get_links()]
    assert len(links) == expected_links, (len(links), expected_links)
    assert all(0 <= link["page"] < len(check) for link in links
               if link["kind"] == fitz.LINK_GOTO)
    assert len(check.get_toc()) == len(toc)
    print(f"{len(check)} pages, {len(toc)} bookmarks, {len(links)} links")

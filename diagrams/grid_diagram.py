"""Swimlane diagrams on a fixed grid: straight lines, one bend max, boxes aligned.

Usage: copy next to your diagrams, write one function per diagram (see line() below),
run `python3 -I grid_diagram.py <outdir>`. Plain SVG out, embed with ![](d1.svg).
Every rule is an assert, so a diagram that breaks the layout rules fails to build.
"""
import os, sys

C = {"ink": "#1f2328", "quiet": "#57606a", "edge": "#6e7781", "lane": "#f3f4f6", "bg": "#ffffff"}
W, LANE_X, LANE_W = 760, 16, 728
BX0, BX1 = 128, 728      # box area; x 16..128 is the lane title column, no line may enter it
GAP, PAD = 40, 16        # vertical gap between lanes (edge labels live here), lane padding
TITLE_W = 92
CH_N, CH_D, CH_T = 7.8, 6.2, 7.0   # rough glyph widths: box name, box detail, lane title


def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def wrap(text, width):
    rows = [""]
    for w in text.split():
        cand = (rows[-1] + " " + w).strip()
        if len(cand) * CH_T <= width or not rows[-1]:
            rows[-1] = cand
        else:
            rows.append(w)
    return rows


def cols(k, gap):
    """k equal columns across the box area: returns (box width, [centre x])."""
    w = (BX1 - BX0 - gap * (k - 1)) / k
    return w, [BX0 + w / 2 + i * (w + gap) for i in range(k)]


class D:
    def __init__(self, slug, title):
        self.slug, self.title, self.y = slug, title, 16
        self.lanes, self.boxes, self.edges, self.labels = [], [], [], []

    def lane(self, label, h):
        """Add a lane holding one row of boxes of height h; returns the row centre y."""
        top = self.y
        self.lanes.append((label, top, PAD + h + PAD))
        self.y = top + PAD + h + PAD + GAP
        return top + PAD + h / 2

    def box(self, x0, x1, cy, h, name, *details):
        """name is a str or list of str (bold lines); details are grey lines."""
        assert BX0 - .01 <= x0 and x1 <= BX1 + .01, (name, x0, x1)
        names = [name] if isinstance(name, str) else list(name)
        lines = [(t, "n") for t in names] + [(t, "d") for t in details]
        assert len(lines) * 15 + 6 <= h, ("box too short", name)
        for t, s in lines:
            assert len(t) * (CH_N if s == "n" else CH_D) <= x1 - x0 - 10, ("text too wide", t, x1 - x0)
        self.boxes.append((x0, x1, cy, h, lines))
        return {"l": x0, "r": x1, "t": cy - h / 2, "b": cy + h / 2, "cy": cy, "cx": (x0 + x1) / 2}

    def edge(self, pts, label=None, dashed=False):
        """pts = 2 points (straight) or 3 points (one bend), axis-aligned. Arrow ends on the last point.
        label = text, placed right of the first vertical segment, centred in the lane gap."""
        assert len(pts) in (2, 3), "max one bend"
        for a, b in zip(pts, pts[1:]):
            assert abs(a[0] - b[0]) < .01 or abs(a[1] - b[1]) < .01, ("not straight", pts)
        assert all(x >= BX0 for x, _ in pts), ("line enters the title column", pts)
        self.edges.append((pts, dashed))
        if label:
            (x, y0), (_, y1) = pts[0], pts[1]
            self.labels.append((label, x + 6, (y0 + y1) / 2 + 4))

    def svg(self):
        H = self.y - GAP + 16
        mk = f"{self.slug}-arrow"
        o = [f"<defs><marker id='{mk}' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill='{C['edge']}'/></marker></defs>",
             f"<rect width='{W}' height='{n(H)}' fill='{C['bg']}'/>"]
        for label, top, h in self.lanes:
            o.append(f"<rect x='{LANE_X}' y='{n(top)}' width='{LANE_W}' height='{n(h)}' rx='10' fill='{C['lane']}'/>")
            rows = wrap(label, TITLE_W)
            assert 20 + 14 * (len(rows) - 1) + 8 <= h, ("lane title too long", label)
            for i, r in enumerate(rows):
                o.append(f"<text x='{LANE_X + 12}' y='{n(top + 20 + 14 * i)}' font-size='13' font-weight='600' fill='{C['quiet']}'>{r}</text>")
        for pts, dashed in self.edges:
            d = "M" + "L".join(f"{n(x)} {n(y)}" for x, y in pts)
            da = " stroke-dasharray='4 4'" if dashed else ""
            o.append(f"<path d='{d}' fill='none' stroke='{C['edge']}' stroke-width='1.25' marker-end='url(#{mk})'{da}/>")
        for x0, x1, cy, h, lines in self.boxes:
            o.append(f"<rect x='{n(x0)}' y='{n(cy - h / 2)}' width='{n(x1 - x0)}' height='{n(h)}' rx='8' fill='{C['bg']}' stroke='{C['edge']}' stroke-width='1.25'/>")
            y = cy - (len(lines) - 1) * 15 / 2 + 4
            for i, (t, s) in enumerate(lines):
                st = f"font-size='14' font-weight='600' fill='{C['ink']}'" if s == "n" else f"font-size='12' fill='{C['quiet']}'"
                o.append(f"<text x='{n((x0 + x1) / 2)}' y='{n(y + i * 15)}' text-anchor='middle' {st}>{t}</text>")
        for t, x, y in self.labels:
            o.append(f"<text x='{n(x)}' y='{n(y)}' font-size='12' fill='{C['quiet']}'>{t}</text>")
        return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {n(H)}' width='{W}' height='{n(H)}' "
                f"font-family='-apple-system, Segoe UI, Helvetica, Arial, sans-serif' role='img' aria-label='{self.title}'>{''.join(o)}</svg>\n")


def line():
    """Ticket to merged PR, with the three points where a person steps in."""
    d = D("line", "From ticket to merged pull request")
    bw, c = cols(4, 28)
    h = 48
    y1 = d.lane("1. Trigger", h)
    t = d.box(c[0] - bw / 2, c[0] + bw / 2, y1, h, "Ticket", "bug or feature")
    y2 = d.lane("2. Factory", h)
    s = [d.box(x - bw / 2, x + bw / 2, y2, h, a, b) for x, a, b in zip(c,
         ("Triage", "Build", "Verify", "Pull request"),
         ("clear and needed?", "in a sandbox", "tests and review", "with evidence"))]
    y3 = d.lane("3. People", h)
    p = {i: d.box(c[i] - bw / 2, c[i] + bw / 2, y3, h, a, b) for i, a, b in (
         (0, "Clarify", "the ticket"), (2, "Unblock", "the run"), (3, "Decide", "merge or not"))}
    d.edge([(c[0], t["b"]), (c[0], s[0]["t"])], "starts a run")
    for a, b in zip(s, s[1:]):
        d.edge([(a["r"], a["cy"]), (b["l"], b["cy"])])
    d.edge([(c[0], s[0]["b"]), (c[0], p[0]["t"])], "too vague", dashed=True)
    d.edge([(c[2], s[2]["b"]), (c[2], p[2]["t"])], "3 failed tries", dashed=True)
    d.edge([(c[3], s[3]["b"]), (c[3], p[3]["t"])], "ready")
    return d


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for f in (line,):
        dg = f()
        open(os.path.join(out, f"{dg.slug}.svg"), "w").write(dg.svg())
        print(dg.slug, "ok")

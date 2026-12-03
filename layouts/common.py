"""Helpers and shared partials used by every layout.

Nothing here knows about colors or page structure. Layouts import these so
the same content renders the same way everywhere.
"""
import html
import re


def esc(text):
    """Escape text for an HTML text node."""
    return html.escape(str(text), quote=False)


def attr(text):
    """Escape text for an HTML attribute value."""
    return html.escape(str(text), quote=True)


_LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def inline(text, resolve=None):
    """Turn the light markup used in content/site.json into HTML.

    *italic*, **bold**, `code`, [text](https://url) and [text](@ref).
    `resolve` maps an @ref (without the @) to a URL for the current layout.
    """
    out = esc(text)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", out)

    def link(match):
        label, target = match.group(1), match.group(2)
        if target.startswith("@"):
            if resolve is None:
                return label
            target = resolve(target[1:])
            if target is None:
                return label
        return f'<a href="{target}">{label}</a>'

    return _LINK.sub(link, out)


def plain(text):
    """Content text with the light markup removed (for attributes and meta tags)."""
    out = re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", str(text))
    out = re.sub(r"[*`]", "", out)
    return out


def profile(data, label):
    """URL of one profile link, or None if it has not been supplied."""
    for item in data["profiles"]:
        if item["label"] == label:
            return item["url"]
    return None


def doi_url(doi):
    return f"https://doi.org/{doi}"


# --------------------------------------------------------------------------
# Shared partial: Pause Index schematic + formula
# --------------------------------------------------------------------------

def pause_index_figure(featured, font_family):
    """SVG schematic of the two Pause Index windows, plus the formula box.

    Colors come from the layout's stylesheet through the classes
    win-p, win-b, lab-p, lab-b, mut, formula and k.
    """
    return f"""<div class="fig-scroll"><svg viewBox="0 0 520 200" role="img" aria-label="{attr(featured['figure_alt'])}">
              <g font-family="{attr(font_family)}" font-size="14" fill="currentColor">
                <rect class="win-p" x="70" y="62" width="60" height="56" rx="4"/>
                <rect class="win-b" x="160" y="62" width="260" height="56" rx="4"/>
                <line x1="20" y1="90" x2="500" y2="90" stroke="currentColor" stroke-width="2"/>
                <path d="M100 90 V52 H128 M121 46 l8 6 l-8 6" fill="none" stroke="currentColor" stroke-width="1.6"/>
                <line x1="450" y1="80" x2="450" y2="100" stroke="currentColor" stroke-width="2"/>
                <text x="100" y="40" text-anchor="middle">TSS</text>
                <text x="450" y="70" text-anchor="middle">TES</text>
                <text class="lab-p" x="100" y="140" text-anchor="middle">promoter</text>
                <text class="mut" x="100" y="158" text-anchor="middle">TSS &#177; 250 bp</text>
                <text class="lab-b" x="290" y="140" text-anchor="middle">gene body</text>
                <text class="mut" x="290" y="158" text-anchor="middle">TSS + 500 bp &#8594; TES &#8722; 500 bp</text>
                <text class="mut" x="260" y="190" text-anchor="middle">signal normalized per base &#183; genes &#8805; 1,500 bp</text>
              </g>
            </svg></div>
            <div class="formula">
              <p><span class="k">index</span><sub>mark</sub> = promoter signal &divide; gene body signal</p>
              <p><span class="k">Pause Index</span> = log<sub>2</sub>(<span class="k">index</span><sub>Ser5-P</sub> tau / control) &minus; log<sub>2</sub>(<span class="k">index</span><sub>Ser2-P</sub> tau / control)</p>
            </div>"""


def versioned(path):
    """Add a short content hash to a local asset path, so browsers reload it after it changes."""
    import hashlib
    import pathlib
    file = pathlib.Path(__file__).resolve().parent.parent / path
    return f"{path}?v={hashlib.md5(file.read_bytes()).hexdigest()[:8]}"


def result_figure(featured, prefix=""):
    """Published result panel shown under the schematic; empty if none is set."""
    fig = featured.get("result_figure")
    if not fig:
        return ""
    return f"""<figure class="result-fig">
            <img src="{attr(prefix + versioned(fig['src']))}" alt="{attr(fig['alt'])}" width="{fig['width']}" height="{fig['height']}" loading="lazy">
            <figcaption>{inline(fig['caption'])} <span class="credit">{inline(fig['credit'])}</span></figcaption>
          </figure>"""


# --------------------------------------------------------------------------
# Shared partial: citations-per-year column chart
# --------------------------------------------------------------------------

PLOT_HEIGHT = 168  # px; must match `.plot { height }` in each stylesheet


def cite_plot(cit):
    """Column chart markup. Works without JavaScript; the tooltip is CSS only."""
    years = cit["years"]
    top = cit["axis_max"]
    ytd = cit.get("year_to_date")
    peak = max(v for _, v in years)
    grid = "\n".join(
        f'              <span class="gl" style="bottom:{round(t / top * PLOT_HEIGHT, 1)}px"><span>{t}</span></span>'
        for t in range(0, top + 1, cit["axis_step"])
    )
    cols = []
    for i, (year, value) in enumerate(years):
        partial = year == ytd
        height = round(value / top * PLOT_HEIGHT, 1)
        label = f'<span class="val">{value}</span>' if (value == peak or partial) else ""
        cols.append(
            f'                <li class="col{" partial" if partial else ""}" tabindex="0" '
            f'style="--h:{height}px;--d:{i * 70}ms" '
            f'aria-label="{year}{" (year to date)" if partial else ""}: {value} citations">\n'
            f'                  <span class="tip" aria-hidden="true">{year}{" to date" if partial else ""} &middot; {value} citations</span>'
            f'{label}<span class="bar"></span>\n'
            f'                  <span class="xl">{year}{"<small>to date</small>" if partial else ""}</span>\n'
            f"                </li>"
        )
    first, last = years[0][0], years[-1][0]
    return (
        f'<div class="plot" role="group" aria-label="Column chart of citations per year, {first} to {last}">\n'
        f"{grid}\n"
        f'              <ol class="cols">\n' + "\n".join(cols) + "\n              </ol>\n            </div>"
    )


def cite_table(cit):
    ytd = cit.get("year_to_date")
    rows = "\n".join(
        f"                  <tr><td>{y}{' (to date)' if y == ytd else ''}</td><td>{v}</td></tr>"
        for y, v in cit["years"]
    )
    return f"""<details class="cite-table">
              <summary>View as table</summary>
              <table>
                <thead><tr><th scope="col">Year</th><th scope="col">Citations</th></tr></thead>
                <tbody>
{rows}
                </tbody>
              </table>
            </details>"""


def cite_source(data):
    """Caption sentence under the chart; the yearly sum is computed, not typed."""
    cit = data["citations"]
    yearly = sum(v for _, v in cit["years"])
    scholar = profile(data, "Google Scholar")
    src = f'<a href="{attr(scholar)}">{esc(cit["source"])}</a>' if scholar else esc(cit["source"])
    text = f"Source: {src}, snapshot of {esc(cit['snapshot'])}."
    if yearly != cit["total"]:
        text += (
            f" {esc(cit['source'])} reported {cit['total']} citations in total; "
            f"the yearly counts shown here add up to {yearly}."
        )
    return text

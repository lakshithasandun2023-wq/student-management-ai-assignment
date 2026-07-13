import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

def render(txt_path, out_path, title):
    with open(txt_path) as f:
        text = f.read()
    lines = text.split("\n")
    # trim trailing empty lines
    while lines and lines[-1].strip() == "":
        lines.pop()
    n = len(lines)
    fig_h = 0.22 * n + 0.6
    fig_w = 9.5
    fig, ax = plt.subplots(figsize=(fig_w, fig_h), dpi=150)
    ax.set_facecolor("#1e1e1e")
    fig.patch.set_facecolor("#1e1e1e")
    ax.axis("off")
    # title bar
    ax.text(0.012, 1 - (0.35/fig_h), f"●  ●  ●   {title}", transform=ax.transAxes,
             fontsize=10, color="#dddddd", family="monospace", va="top")
    ax.axhline(1 - (0.55/fig_h), color="#3a3a3a", lw=1, xmin=0, xmax=1)
    y0 = 1 - (0.75/fig_h)
    line_h = 0.22/fig_h
    for i, line in enumerate(lines):
        ax.text(0.012, y0 - i*line_h, line, transform=ax.transAxes,
                fontsize=8.3, color="#d4d4d4", family="monospace", va="top")
    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)

if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3])

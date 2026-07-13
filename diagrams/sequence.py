import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

fig, ax = plt.subplots(figsize=(9, 6), dpi=150)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")

lifelines = [
    ("Administrator", 1),
    ("CLI Menu", 3.3),
    ("StudentManager", 5.8),
    ("Student", 7.6),
    ("students_data.json", 9.3),
]

top_y = 9.3
bottom_y = 0.6

for name, x in lifelines:
    ax.add_patch(mpatches.FancyBboxPatch((x-0.9, top_y-0.35), 1.8, 0.6,
                 boxstyle="round,pad=0.02", fc="#dbe9ff", ec="#333333"))
    ax.text(x, top_y-0.05, name, ha="center", va="center", fontsize=8.5, fontweight="bold")
    ax.plot([x, x], [top_y-0.4, bottom_y], color="#888888", linestyle="--", linewidth=1)

def msg(y, x1, x2, text, dashed=False, offset=0.08):
    style = "--" if dashed else "-"
    ax.annotate("", xy=(x2, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle="->", color="black", linestyle=style, linewidth=1.2))
    mid = (x1 + x2) / 2
    ax.text(mid, y + offset, text, ha="center", va="bottom", fontsize=7.3)

y = 8.3
msg(y, 1, 3.3, "1: enter choice 'Add Student'"); y -= 0.85
msg(y, 3.3, 5.8, "2: add_student(id, name, age, course, marks)"); y -= 0.85
msg(y, 5.8, 7.6, "3: create Student(...)"); y -= 0.85
msg(y, 7.6, 5.8, "4: raises InvalidStudentDataError\n(if validation fails)", dashed=True, offset=0.02); y -= 1.0
msg(y, 5.8, 9.3, "5: _save_data() -> json.dump()"); y -= 0.85
msg(y, 9.3, 5.8, "6: write confirmation", dashed=True); y -= 0.85
msg(y, 5.8, 3.3, "7: return Student object", dashed=True); y -= 0.85
msg(y, 3.3, 1, "8: display 'Student added successfully'", dashed=True); y -= 0.85

ax.set_title("Sequence Diagram: Add Student Flow", fontsize=11, fontweight="bold", pad=10)
plt.tight_layout()
fig.savefig("sequence_diagram.png", facecolor="white")

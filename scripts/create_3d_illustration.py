from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

OUT = Path(__file__).resolve().parents[1] / "assets" / "system_3d.png"


def cuboid(ax, origin, size, alpha=0.22, linewidth=0.8):
    x, y, z = origin
    dx, dy, dz = size
    xx = np.array([x, x+dx])
    yy = np.array([y, y+dy])
    zz = np.array([z, z+dz])
    corners = np.array([
        [xx[0],yy[0],zz[0]],[xx[1],yy[0],zz[0]],
        [xx[1],yy[1],zz[0]],[xx[0],yy[1],zz[0]],
        [xx[0],yy[0],zz[1]],[xx[1],yy[0],zz[1]],
        [xx[1],yy[1],zz[1]],[xx[0],yy[1],zz[1]],
    ])
    faces = [[0,1,2,3],[4,5,6,7],[0,1,5,4],
             [1,2,6,5],[2,3,7,6],[3,0,4,7]]
    ax.add_collection3d(
        Poly3DCollection(
            [corners[f] for f in faces], alpha=alpha,
            linewidths=linewidth, edgecolors="black"
        )
    )


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection="3d")

    # Enclosure / base
    cuboid(ax, (0, 0, 0), (10, 7, 0.7), alpha=0.12, linewidth=1.0)
    cuboid(ax, (0, 0, 0.7), (10, 0.35, 4.0), alpha=0.08)
    cuboid(ax, (0, 6.65, 0.7), (10, 0.35, 4.0), alpha=0.08)

    # Arduino-like board
    cuboid(ax, (3.0, 1.6, 0.8), (4.2, 2.5, 0.18), alpha=0.25)
    ax.scatter([3.45], [2.85], [1.05], s=120, marker="s")
    ax.text(3.1, 1.85, 1.15, "Arduino Uno", fontsize=9)

    # LCD
    cuboid(ax, (3.45, 4.7, 0.9), (3.2, 1.25, 0.22), alpha=0.20)
    ax.text(3.8, 5.0, 1.2, "LCD", fontsize=9)

    # Flame sensor module
    cuboid(ax, (0.7, 2.1, 1.2), (1.5, 1.3, 0.18), alpha=0.20)
    ax.scatter([1.45], [2.75], [1.5], s=80, marker="o")
    ax.text(0.5, 1.95, 1.55, "Flame sensor", fontsize=9)

    # Buzzer
    ax.scatter([8.5], [2.8], [1.7], s=260, marker="o")
    ax.text(8.0, 2.2, 1.3, "Buzzer", fontsize=9)

    # Signal paths
    ax.plot([2.2, 3.0], [2.75, 2.8], [1.5, 1.0], linewidth=2)
    ax.plot([7.2, 8.5], [2.8, 2.8], [1.0, 1.7], linewidth=2)
    ax.text(2.0, 2.9, 1.65, "sensor input", fontsize=8)
    ax.text(7.1, 3.0, 1.65, "alarm output", fontsize=8)

    # Fire source visual
    t = np.linspace(0, np.pi, 60)
    fx = 5 + 0.9*np.sin(t)
    fy = 3.25 + 0.2*np.sin(2*t)
    fz = 4.8 + 1.1*np.sin(t)**2
    ax.plot(fx, fy, fz, linewidth=3)
    ax.text(4.35, 3.5, 5.8, "Detected flame", fontsize=10)

    ax.set_title("Fire Detector & Alert System — 3D Concept Illustration")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.set_zlim(0, 7)
    ax.view_init(elev=24, azim=-58)
    fig.tight_layout()
    fig.savefig(OUT, dpi=220, bbox_inches="tight")
    plt.close(fig)
    print(OUT)


if __name__ == "__main__":
    main()

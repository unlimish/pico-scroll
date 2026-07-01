#!/tmp/stl-env/bin/python3
"""PicoW スクロールノブ 筐体 STL 生成"""

import trimesh
import numpy as np

# ── パラメータ ──
BOX_W  = 72.0    # 外寸 幅 (mm)
BOX_D  = 52.0    # 外寸 奥行
BOX_H  = 24.0    # 外寸 高さ
WALL   = 2.4     # 壁厚

USB_W  = 13.0    # USB切り欠き 幅
USB_H  = 7.0     # USB切り欠き 高さ
USB_Y  = 12.0    # USB切り欠き Y位置 (底面からの中心)

KNOB_R = 3.5     # ノブ軸穴半径 (7mmΦ)
KNOB_X = 36.0    # ノブ位置 X
KNOB_Y = 30.0    # ノブ位置 Y (USB側から)

LID_H  = 2.4     # 天板厚さ

# 内部寸法
inner_w = BOX_W - WALL * 2
inner_d = BOX_D - WALL * 2
inner_h = BOX_H - WALL

print("Generating bottom case...")

# ── ボトムケース ──
outer = trimesh.creation.box(
    extents=[BOX_W, BOX_D, BOX_H],
    transform=np.array([
        [1, 0, 0, BOX_W/2],
        [0, 1, 0, BOX_D/2],
        [0, 0, 1, BOX_H/2],
        [0, 0, 0, 1]
    ])
)

inner = trimesh.creation.box(
    extents=[inner_w, inner_d, inner_h + 0.1],
    transform=np.array([
        [1, 0, 0, WALL + inner_w/2],
        [0, 1, 0, WALL + inner_d/2],
        [0, 0, 1, WALL + (inner_h + 0.1)/2],
        [0, 0, 0, 1]
    ])
)

usb_cut = trimesh.creation.box(
    extents=[WALL + 0.2, USB_W, USB_H],
    transform=np.array([
        [1, 0, 0, (WALL + 0.2)/2 - 0.1],
        [0, 1, 0, WALL + USB_Y],
        [0, 0, 1, WALL + USB_H/2],
        [0, 0, 0, 1]
    ])
)

case = outer.difference(inner)
print(f"  After cavity cut: {len(case.vertices)} vertices")
case = case.difference(usb_cut)
print(f"  After USB cut: {len(case.vertices)} vertices")


def add_standoff(mesh, x, y, z, r=2.0, h=6.0):
    standoff = trimesh.creation.cylinder(
        radius=r, height=h, sections=16,
        transform=np.array([
            [1, 0, 0, x], [0, 1, 0, y],
            [0, 0, 1, z + h/2], [0, 0, 0, 1]
        ])
    )
    return mesh.union(standoff)


for sx, sy in [(8, 10), (8, 37), (55, 10), (55, 37)]:
    case = add_standoff(case, sx, sy, WALL + 1)

print(f"  After standoffs: {len(case.vertices)} vertices")
case.export("stl/case_bottom.stl")
print("Saved: stl/case_bottom.stl")

# ── リッド ──
print("Generating lid...")

lid_plate = trimesh.creation.box(
    extents=[BOX_W, BOX_D, LID_H],
    transform=np.array([
        [1, 0, 0, BOX_W/2], [0, 1, 0, BOX_D/2],
        [0, 0, 1, LID_H/2], [0, 0, 0, 1]
    ])
)

knob_hole = trimesh.creation.cylinder(
    radius=KNOB_R, height=LID_H + 0.2, sections=24,
    transform=np.array([
        [1, 0, 0, KNOB_X], [0, 1, 0, KNOB_Y],
        [0, 0, 1, LID_H/2], [0, 0, 0, 1]
    ])
)

lid = lid_plate.difference(knob_hole)
print(f"  After knob hole: {len(lid.vertices)} vertices")

for sx, sy in [(WALL + 4, WALL + 4),
                (BOX_W - WALL - 4, WALL + 4),
                (WALL + 4, BOX_D - WALL - 4),
                (BOX_W - WALL - 4, BOX_D - WALL - 4)]:
    screw = trimesh.creation.cylinder(
        radius=1.5, height=LID_H + 0.2, sections=12,
        transform=np.array([
            [1, 0, 0, sx], [0, 1, 0, sy],
            [0, 0, 1, LID_H/2], [0, 0, 0, 1]
        ])
    )
    lid = lid.difference(screw)

print(f"  After screw holes: {len(lid.vertices)} vertices")
lid.export("stl/case_lid.stl")
print("Saved: stl/case_lid.stl")
print("Done!")

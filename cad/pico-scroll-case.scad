// PicoW スクロールノブ 筐体
// OpenSCAD parametric design
//
// 生成:
//   openscad -o stl/case_bottom.stl -D part=0 cad/pico-scroll-case.scad
//   openscad -o stl/case_lid.stl   -D part=1 cad/pico-scroll-case.scad
// プレビュー:
//   openscad cad/pico-scroll-case.scad

// ── パラメータ ──
BOX_W    = 72;    // 外寸 幅 (mm)
BOX_D    = 52;    // 外寸 奥行
BOX_H    = 24;    // 外寸 高さ
WALL     = 2.4;   // 壁厚 (ノズル幅の倍数推奨)
USB_W    = 13;    // USB切り欠き 幅
USB_H    = 7;     // USB切り欠き 高さ
USB_Y    = 12;    // USB切り欠き 底面からの位置
KNOB_R   = 3.5;   // ノブ軸穴 半径 (7mmΦ)
KNOB_X   = 36;    // ノブ位置 X (中央)
KNOB_Y   = 30;    // ノブ位置 Y (USB側から)
LID_H    = 2.4;   // 天板厚さ
SCREW_R  = 1.5;   // ネジ穴半径 (M3用 1.5mm)

// ── パーツ選択 (0=bottom, 1=lid) ──
part = 0;

$fn = 48;  // 解像度

// ── 内部寸法 ──
inner_w = BOX_W - WALL * 2;
inner_d = BOX_D - WALL * 2;
inner_h = BOX_H - WALL;

// ── ボトムケース ──
module bottom_case() {
    difference() {
        // 外枠
        cube([BOX_W, BOX_D, BOX_H]);

        // 内部空洞
        translate([WALL, WALL, WALL])
            cube([inner_w, inner_d, inner_h + 0.1]);

        // USB切り欠き
        translate([-0.1, WALL + USB_Y, WALL + USB_H/2])
            cube([WALL + 0.2, USB_W, USB_H]);

        // ネジ穴
        for (x = [WALL + 4, BOX_W - WALL - 4]) {
            for (y = [WALL + 4, BOX_D - WALL - 4]) {
                translate([x, y, -0.1])
                    cylinder(h = BOX_H, r = SCREW_R);
            }
        }
    }

    // PicoW用スタンドオフ (PicoW: ~51x21mm)
    translate([8, 10, WALL]) {
        cylinder(h = 6, r = 2);
        translate([0, 27, 0]) cylinder(h = 6, r = 2);
    }
    translate([8 + 47, 10, WALL]) {
        cylinder(h = 6, r = 2);
        translate([0, 27, 0]) cylinder(h = 6, r = 2);
    }
}

// ── リッド（天板） ──
module lid() {
    difference() {
        // 天板
        cube([BOX_W, BOX_D, LID_H]);

        // ノブ軸穴
        translate([KNOB_X, KNOB_Y, -0.1])
            cylinder(h = LID_H + 0.2, r = KNOB_R);

        // ネジ穴
        for (x = [WALL + 4, BOX_W - WALL - 4]) {
            for (y = [WALL + 4, BOX_D - WALL - 4]) {
                translate([x, y, -0.1])
                    cylinder(h = LID_H + 0.2, r = SCREW_R);
            }
        }
    }

    // 位置決めリブ
    translate([WALL - 0.5, WALL - 0.5, 0])
        cube([0.5, inner_d + 1, 1]);
    translate([WALL - 0.5, WALL - 0.5, 0])
        cube([inner_w + 1, 0.5, 1]);
}

// ── レンダリング ──
if (part == 0) {
    bottom_case();
} else if (part == 1) {
    lid();
} else {
    // プレビュー: 両方表示
    bottom_case();
    translate([0, 0, BOX_H + 5])
        lid();
}

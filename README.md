# PicoW スクロールノブコントローラー

作品ビューア用のUSBスクロールノブ。PicoW + EC11エンコーダでHIDマウスホイールをエミュレーションする。

## 構成

```
Raspberry Pi Pico W
  + EC11 ロータリーエンコーダ (押し込みSW付き)
  + ブレッドボード or ユニバーサル基板
  + 3Dプリント筐体
  + micro USB → PC接続
```

## 配線

| EC11 | → | PicoW |
|------|---|-------|
| CLK (A) | → | GPIO15 |
| DT (B) | → | GPIO14 |
| SW | → | GPIO13 |
| VCC | → | 3.3V |
| GND | → | GND |

PicoW内蔵プルアップ使用、外付け抵抗不要。

## ファームウェア

- `code.py` — CircuitPython HIDマウスホイールエミュレータ
- 回転 → スクロール
- ノブ押し込み → 縦/横スクロール切替

## 筐体

- `cad/pico-scroll-case.scad` — OpenSCAD parametric source
- `stl/case_bottom.stl` — ボトムケース
- `stl/case_lid.stl` — 天板

印刷パラメータ: PLA / 壁厚2.4mm / サポートレス

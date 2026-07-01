# PicoW 作品スクロールノブコントローラー
# CircuitPython + HID マウスホイールエミュレーション
#
# 必要なライブラリ:
#   adafruit_hid/  (lib/ 以下に配置)
#
# インストール: CIRCUITPYドライブのルートに code.py をコピー

import board
import digitalio
import time
import usb_hid
from adafruit_hid.mouse import Mouse

# ── ピン設定 ──
PIN_CLK = board.GP15
PIN_DT  = board.GP14
PIN_SW  = board.GP13

# ── エンコーダ初期化 ──
clk = digitalio.DigitalInOut(PIN_CLK)
clk.direction = digitalio.Direction.INPUT
clk.pull = digitalio.Pull.UP

dt = digitalio.DigitalInOut(PIN_DT)
dt.direction = digitalio.Direction.INPUT
dt.pull = digitalio.Pull.UP

sw = digitalio.DigitalInOut(PIN_SW)
sw.direction = digitalio.Direction.INPUT
sw.pull = digitalio.Pull.UP

# ── HIDマウス ──
mouse = Mouse(usb_hid.devices)

# ── 設定 ──
SCROLL_SPEED = 1       # 1回転あたりのスクロール量倍率
SW_DEBOUNCE_MS = 50    # スイッチのチャタリング防止

# ── 状態 ──
last_clk = clk.value
last_sw_time = 0
sw_pressed = False
scroll_mode = "vertical"  # "vertical" or "horizontal"


def read_encoder():
    """EC11エンコーダの回転を検出。1=CW, -1=CCW, 0=変化なし"""
    global last_clk
    current_clk = clk.value

    if current_clk != last_clk:
        if dt.value != current_clk:
            last_clk = current_clk
            return 1   # CW (時計回り)
        else:
            last_clk = current_clk
            return -1  # CCW (反時計回り)

    return 0


def handle_rotation(direction):
    """回転方向に応じてスクロール"""
    if scroll_mode == "vertical":
        mouse.move(wheel=direction * SCROLL_SPEED)
    else:
        mouse.move(wheel_horizontal=direction * SCROLL_SPEED)
    print(f"Scrolled {'↓' if direction > 0 else '↑'} ({scroll_mode})")


def handle_switch():
    """ノブ押し込みでスクロール方向切替"""
    global scroll_mode
    if scroll_mode == "vertical":
        scroll_mode = "horizontal"
        print("→ 横スクロールモード")
    else:
        scroll_mode = "vertical"
        print("→ 縦スクロールモード")


# ── LED (optional) ──
try:
    led = digitalio.DigitalInOut(board.LED)
    led.direction = digitalio.Direction.OUTPUT
    led.value = True
    has_led = True
except Exception:
    has_led = False

print("PicoW スクロールノブ ready!")
print(f"モード: {scroll_mode}")


# ── メインループ ──
while True:
    # エンコーダ回転検出
    direction = read_encoder()
    if direction != 0:
        handle_rotation(direction)

    # スイッチ押し込み検出
    now = time.monotonic_ns() // 1_000_000  # ms
    if not sw.value and not sw_pressed:
        if now - last_sw_time > SW_DEBOUNCE_MS:
            sw_pressed = True
            last_sw_time = now
            handle_switch()
    elif sw.value and sw_pressed:
        sw_pressed = False

    # LED点滅（動作確認用）
    if has_led:
        led.value = False
        time.sleep(0.001)
        led.value = True

    time.sleep(0.001)  # 1ms待機（CPU負荷軽減）

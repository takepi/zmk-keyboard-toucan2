# ZMK config for beekeeb Toucan2 Keyboard

[The beekeeb Toucan2 Keyboard](https://beekeeb.com/introducing-toucan2/) is a wireless split 42-key (upstream) column‑stagger keyboard that a display and a trackpad, with an aggressive stagger on the pinky columns.

# Customizations

- **Keymap**: [config/toucan.keymap](config/toucan.keymap)
- **General configs**: [boards/shields/toucan/toucan_left.conf](boards/shields/toucan/toucan_left.conf) and [boards/shields/toucan/toucan_right.conf](boards/shields/toucan/toucan_right.conf)
- **Swipe shortcuts**: the `swipe_button_mapper` node in [boards/shields/toucan/toucan.dtsi](boards/shields/toucan/toucan.dtsi)
- **Invert scroll / trackpad settings**: the `tps43_trackpad` node in [boards/shields/toucan/toucan_right.overlay](boards/shields/toucan/toucan_right.overlay)

# License

The code in this repo is available under the MIT license.

The included shield nice_view_gem is modified from https://github.com/M165437/nice-view-gem licensed under the MIT License.

The linked trackpad module is based on https://github.com/geeksville/zmk_driver_azoteq

ZMK code snippets are taken from the ZMK documentation under the MIT license.

The embedded font QuinqueFive is designed by GGBotNet, licensed under under the SIL Open Font License, Version 1.1.

# Toucan2 36 JP v0.2 (experimental)

36-key beginner layout. Physical matrix assumes the outer column of each half is absent; verify hardware before flashing. US host layout recommended. No hold-tap or tap dance. NUM/SYM are immediate momentary layers. Both activate SYS. Four functional layers per OS (eight internal layers).

```
BASE
Q W E R T | Y U I O P
A S D F G | H J K L ;
Z X C V B | N M , . /
NUM Space Shift | Backspace Enter SYM
NUM
Esc Home Up End Del | / 7 8 9 *
Ctrl Left Down Right Tab | - 4 5 6 +
Undo Cut Copy Paste All | 0 1 2 3 .
SYM
! @ # $ % | ^ & * ( )
Ctrl Alt GUI English Japanese | - = [ ] backslash
Esc Tab ~ _ + | grave apostrophe { } pipe
SYS
F1 F2 F3 F4 F5 | F6 F7 F8 F9 F10
PC iPhone BT2 BT3 BT4 | F11 F12 VolDown Mute VolUp
Studio USB BLE Search Home | App Play Prev Next Del
```

SYS+A selects Bluetooth profile 0 and Windows base; SYS+S selects profile 1 and iOS base. Select again after reboot or when using USB with a different OS. SYS+X selects USB without changing OS mode. Profiles 2-4 keep the current mode. Windows Microsoft IME: configure non-convert (INT5) as IME off and convert (INT4) as IME on; iOS LANG2/LANG1 require compatible hardware keyboard/input source settings. Japanese IME must use romaji. iOS support is not verified. Copy/paste etc use Ctrl on PC and GUI on iOS. For missing shifted symbols use Shift+base punctuation (US layout). Trackpad does not activate a key layer or change movement on NUM/SYM. Existing tap/scroll/zoom/swipe driver settings retained. Zoom and swipe shortcuts use Windows mappings globally, including when iOS mode is selected; iOS gestures may not work as intended. Swipe reversal retained. No build or hardware test performed.

Run `python scripts/check_layout.py` for static checks. Build using GitHub Actions, download firmware artifact and flash matching left/right UF2 using manufacturer instructions. Do not flash settings_reset unless intentionally resetting pairing. Back up working firmware first.

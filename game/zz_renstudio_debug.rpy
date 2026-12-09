# 由 RenStudio 自动生成：调试模式（开发者菜单入口）。
# 关闭调试模式后本文件会被删除，不会影响正式游戏。

init 999 python:
    config.developer = True

init 999 python:
    if "_renstudio_dev_button" not in config.overlay_screens:
        config.overlay_screens.append("_renstudio_dev_button")

screen _renstudio_dev_button():
    zorder 200

    textbutton "DEV":
        xalign 1.0
        yalign 0.0
        xoffset -26
        yoffset 18
        text_size 20
        text_color "#7FD4FF"
        action Function(renpy.show_screen, "_developer")
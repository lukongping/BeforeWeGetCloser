define config.name = _("靠近之前")
define config.save_directory = "BeforeWeGetCloser"
define config.window_title = _("靠近之前")
define config.window_icon = "images/icon.png"
define config.window = (1280, 720)
define config.version = "0.3.0"
default _game_menu_screen = "quick_menu"
define config.has_music = True
define config.has_voice = False
define config.default_text_cps = 42
define config.rollback_length = 200
define config.save_on_mobile_background = True


init python:
    build.name = "BeforeWeGetCloser"
    build.directory_name = "BeforeWeGetCloser-0.3.0"
    build.executable_name = "BeforeWeGetCloser"
    build.classify("game/testcases.rpy*", None)
    build.classify("game/errors.txt", None)
    build.classify("game/traceback.txt", None)
    build.classify("game/log.txt", None)
    build.classify("release/**", None)

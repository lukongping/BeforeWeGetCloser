default persistent.audio_enabled = True
default current_ambience = ""
default current_background = "bg apartment"


init python:

    AMBIENCE_FILES = {
        "bg apartment": "audio/amb_apartment.wav",
        "bg cafe": "audio/amb_cafe.wav",
        "bg street": "audio/amb_rain.wav",
        "bg office": "audio/amb_office.wav",
        "bg bookstore": "audio/amb_bookstore.wav",
        "bg riverside": "audio/amb_riverside.wav",
    }

    def play_theme():
        if not persistent.audio_enabled:
            return
        renpy.music.play("audio/theme.wav", channel="music", loop=True, if_changed=True, fadein=1.2, relative_volume=0.42)

    def play_ambience(background):
        global current_ambience, current_background
        current_background = background
        filename = AMBIENCE_FILES.get(background, "")
        if not persistent.audio_enabled or not filename:
            if current_ambience:
                renpy.music.stop(channel="sound", fadeout=0.6)
                current_ambience = ""
            return
        if current_ambience == filename:
            return
        current_ambience = filename
        renpy.music.play(filename, channel="sound", loop=True, if_changed=True, fadein=0.8, relative_volume=0.55)

    def stop_ambience():
        global current_ambience
        if current_ambience:
            renpy.music.stop(channel="sound", fadeout=0.6)
            current_ambience = ""

    def start_game_audio():
        play_theme()
        play_ambience(current_background)

    def toggle_audio():
        persistent.audio_enabled = not persistent.audio_enabled
        if persistent.audio_enabled:
            start_game_audio()
        else:
            renpy.music.stop(channel="music", fadeout=0.4)
            stop_ambience()

    def get_audio_volume(mixer):
        return renpy.game.preferences.get_volume(mixer)

    def adjust_audio_volume(mixer, delta):
        volume = max(0.0, min(1.0, get_audio_volume(mixer) + delta))
        renpy.game.preferences.set_volume(mixer, volume)


screen audio_settings():
    modal True
    add "bg apartment"
    add Solid("#050911dd")
    frame:
        style "modal_panel"
        xsize 760
        vbox:
            spacing 16
            text "声音设置" style "modal_title"
            text "音乐与环境音均为本项目原创合成音频，可分别调节音量。" style "modal_body"
            hbox:
                spacing 12
                text "音乐" style "relation_name"
                textbutton "-" style "modal_button":
                    id "audio_music_down"
                    action Function(adjust_audio_volume, "music", -0.1)
                text '[int(get_audio_volume("music") * 100)]%' style "modal_body"
                textbutton "+" style "modal_button":
                    id "audio_music_up"
                    action Function(adjust_audio_volume, "music", 0.1)
                textbutton "试听" style "modal_button" action Function(play_theme)
            hbox:
                spacing 12
                text "环境音 / 音效" style "relation_name"
                textbutton "-" style "modal_button" action Function(adjust_audio_volume, "sound", -0.1)
                text '[int(get_audio_volume("sound") * 100)]%' style "modal_body"
                textbutton "+" style "modal_button" action Function(adjust_audio_volume, "sound", 0.1)
                textbutton "试听" style "modal_button" action Function(play_ambience, current_background)
            hbox:
                spacing 12
                text "语音" style "relation_name"
                textbutton "-" style "modal_button" action Function(adjust_audio_volume, "voice", -0.1)
                text '[int(get_audio_volume("voice") * 100)]%' style "modal_body"
                textbutton "+" style "modal_button" action Function(adjust_audio_volume, "voice", 0.1)
            textbutton ("关闭全部声音" if persistent.audio_enabled else "开启声音") style "modal_button":
                id "audio_toggle"
                action Function(toggle_audio)
            textbutton "返回" style "modal_button":
                id "audio_settings_close"
                action Hide("audio_settings")

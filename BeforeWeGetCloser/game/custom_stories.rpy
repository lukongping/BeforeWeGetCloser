default editor_story_id = ""
default editor_title = ""
default editor_location = "street"
default editor_speaker = "none"
default editor_min_day = 1
default editor_max_day = 7
default editor_body = ""
default editor_choice_a = ""
default editor_choice_b = ""
default editor_effect_a = "close_lin"
default editor_effect_b = "rest"
default editor_status = ""
default preview_story_id = ""


init python:

    import json
    import os
    import time

    CUSTOM_EVENTS = {}

    EDITOR_EFFECTS = [
        "rest", "work", "festival",
        "close_lin", "close_tang", "close_zhou", "close_xu",
        "clue",
    ]

    def editor_effect_label(effect):
        labels = {
            "rest": "休息：体力 +1，压力 -1",
            "work": "工作：工作准备 +1",
            "festival": "市集：市集筹备 +1",
            "close_lin": "林乔：好感 +1",
            "close_tang": "唐棠：好感 +1",
            "close_zhou": "周越：好感 +1",
            "close_xu": "许知夏：好感 +1",
            "clue": "线索：记录一条自定义线索",
        }
        return labels.get(effect, effect)

    def editor_effect_dict(effect):
        if effect == "rest":
            return {"energy": 1, "stress": -1}
        if effect == "work":
            return {"work": 1}
        if effect == "festival":
            return {"festival": 1}
        if effect == "close_lin":
            return {"close": {"lin": 1}}
        if effect == "close_tang":
            return {"close": {"tang": 1}}
        if effect == "close_zhou":
            return {"close": {"zhou": 1}}
        if effect == "close_xu":
            return {"close": {"xu": 1}}
        if effect == "clue":
            return {"clues": ["自定义故事线索"]}
        return {}

    def custom_stories_path():
        return os.path.join(renpy.config.savedir, "custom_stories.json")

    def write_custom_stories():
        if not renpy.config.savedir:
            return False
        with open(custom_stories_path(), "w", encoding="utf-8") as handle:
            json.dump(CUSTOM_EVENTS, handle, ensure_ascii=False, indent=2)
        return True

    def load_custom_stories():
        path = custom_stories_path()
        if not os.path.exists(path):
            return
        try:
            with open(path, "r", encoding="utf-8") as handle:
                data = json.load(handle)
        except Exception:
            return
        if not isinstance(data, dict):
            return
        for story_id, event in data.items():
            if not isinstance(event, dict):
                continue
            event["custom"] = True
            CUSTOM_EVENTS[story_id] = event
            RANDOM_EVENTS[story_id] = event

    def cycle_editor_location():
        global editor_location
        values = list(MAP_NODES.keys())
        editor_location = values[(values.index(editor_location) + 1) % len(values)]

    def cycle_editor_speaker():
        global editor_speaker
        values = ["none"] + list(CHARACTERS.keys())
        editor_speaker = values[(values.index(editor_speaker) + 1) % len(values)]

    def cycle_editor_min_day():
        global editor_min_day
        editor_min_day = editor_min_day % 7 + 1
        if editor_max_day < editor_min_day:
            editor_max_day = editor_min_day

    def cycle_editor_max_day():
        global editor_max_day
        editor_max_day = editor_max_day % 7 + 1
        if editor_min_day > editor_max_day:
            editor_min_day = editor_max_day

    def cycle_editor_effect_a():
        global editor_effect_a
        editor_effect_a = EDITOR_EFFECTS[(EDITOR_EFFECTS.index(editor_effect_a) + 1) % len(EDITOR_EFFECTS)]

    def cycle_editor_effect_b():
        global editor_effect_b
        editor_effect_b = EDITOR_EFFECTS[(EDITOR_EFFECTS.index(editor_effect_b) + 1) % len(EDITOR_EFFECTS)]

    def new_custom_story():
        global editor_story_id, editor_title, editor_location, editor_speaker
        global editor_min_day, editor_max_day, editor_body
        global editor_choice_a, editor_choice_b, editor_effect_a, editor_effect_b, editor_status

        editor_story_id = ""
        editor_title = ""
        editor_location = "street"
        editor_speaker = "none"
        editor_min_day = 1
        editor_max_day = 7
        editor_body = ""
        editor_choice_a = ""
        editor_choice_b = ""
        editor_effect_a = "close_lin"
        editor_effect_b = "rest"
        editor_status = ""

    def load_story_to_editor(story_id):
        global editor_story_id, editor_title, editor_location, editor_speaker
        global editor_min_day, editor_max_day, editor_body
        global editor_choice_a, editor_choice_b, editor_effect_a, editor_effect_b, editor_status

        event = CUSTOM_EVENTS[story_id]
        editor_story_id = story_id
        editor_title = event.get("title", "")
        editor_location = event.get("locations", ["street"])[0]
        editor_speaker = event.get("speaker") or "none"
        editor_min_day = event.get("min_day", 1)
        editor_max_day = event.get("max_day", 7)
        editor_body = event.get("body", "")
        editor_choice_a = event.get("choices", [{}, {}])[0].get("caption", "")
        editor_choice_b = event.get("choices", [{}, {}])[1].get("caption", "")
        editor_effect_a = event.get("editor_effect_a", "close_lin")
        editor_effect_b = event.get("editor_effect_b", "rest")
        editor_status = ""

    def save_story_from_editor():
        global editor_story_id, editor_status

        title = editor_title.strip()
        body = editor_body.strip()
        choice_a = editor_choice_a.strip()
        choice_b = editor_choice_b.strip()

        if not title:
            editor_status = "请先填写故事标题。"
            return
        if not body:
            editor_status = "请先填写故事正文。"
            return
        if not choice_a or not choice_b:
            editor_status = "两个选项都需要填写。"
            return
        if editor_min_day > editor_max_day:
            editor_status = "开始日期不能晚于结束日期。"
            return

        if not editor_story_id:
            editor_story_id = "custom_" + str(int(time.time() * 1000))

        node = MAP_NODES[editor_location]
        story_id = editor_story_id
        event = {
            "title": title,
            "districts": [node["district"]],
            "locations": [editor_location],
            "min_day": editor_min_day,
            "max_day": editor_max_day,
            "weight": 6,
            "once": True,
            "group": "custom_" + story_id,
            "speaker": None if editor_speaker == "none" else editor_speaker,
            "background": node["background"],
            "body": body,
            "editor_effect_a": editor_effect_a,
            "editor_effect_b": editor_effect_b,
            "choices": [
                {
                    "caption": choice_a,
                    "effects": editor_effect_dict(editor_effect_a),
                    "result": "你做出了选择。这条自定义故事已经结束，但城市还在继续。",
                },
                {
                    "caption": choice_b,
                    "effects": editor_effect_dict(editor_effect_b),
                    "result": "你做出了选择。这条自定义故事已经结束，但城市还在继续。",
                },
            ],
            "custom": True,
        }

        CUSTOM_EVENTS[story_id] = event
        RANDOM_EVENTS[story_id] = event
        write_custom_stories()
        editor_status = "已保存：故事会作为随机事件加入对应城区。"

    def delete_custom_story(story_id):
        CUSTOM_EVENTS.pop(story_id, None)
        RANDOM_EVENTS.pop(story_id, None)
        write_custom_stories()
        if editor_story_id == story_id:
            new_custom_story()


init 100 python:
    load_custom_stories()


style workshop_input:
    background "#101722"
    color "#f4f0e8"
    size 23
    padding (10, 8)

style workshop_label:
    color "#e8bd82"
    size 22
    xalign 0.0
    text_align 0.0

style workshop_hint:
    color "#bdc7d4"
    size 20
    xalign 0.0
    text_align 0.0
    line_spacing 6


screen story_workshop():
    modal True
    add "bg street"
    add Solid("#050911dd")
    frame:
        style "modal_panel"
        xysize (960, 590)
        vbox:
            spacing 16
            text "可视化故事工坊" style "modal_title"
            text "不写代码，也能创建一条会进入随机事件池的城市故事。" style "modal_body"
            text "填写标题、地点、日期、讲述者、正文和两个选项，再为选项选择关系或资源效果。保存后会写入本地 custom_stories.json，并可在章节体验中遇到。" style "workshop_hint"
            textbutton "新建故事" style "modal_button":
                id "workshop_new"
                action [Function(new_custom_story), Show("story_editor")]
            textbutton "我的故事" style "modal_button":
                id "workshop_list"
                action Show("custom_story_list")
            textbutton "返回" style "modal_button":
                id "workshop_close"
                action Hide("story_workshop")


screen custom_story_list():
    modal True
    add "bg street"
    add Solid("#050911ee")
    frame:
        style "modal_panel"
        xysize (1040, 650)
        vbox:
            spacing 12
            text "我的自定义故事" style "modal_title"
            viewport:
                xysize (940, 470)
                vbox:
                    spacing 10
                    if CUSTOM_EVENTS:
                        for story_id, event in CUSTOM_EVENTS.items():
                            frame:
                                background "#182130"
                                padding (14, 10)
                                vbox:
                                    spacing 6
                                    text event["title"] style "relation_name"
                                    text '地点：[MAP_NODES[event["locations"][0]]["name"]] · 第 [event["min_day"]]—[event["max_day"]] 天' style "workshop_hint"
                                    hbox:
                                        spacing 10
                                        textbutton "编辑" style "modal_button" action [Function(load_story_to_editor, story_id), Show("story_editor")]
                                        textbutton "试玩" style "modal_button" action [Hide("custom_story_list"), SetVariable("preview_story_id", story_id), Start("preview_custom_story") if main_menu else Call("preview_custom_story")]
                                        textbutton "删除" style "modal_button" action Show("confirm_delete_story", story_id=story_id)
                    else:
                        text "还没有自定义故事。点击“新建故事”创建第一条。" style "modal_body"
            hbox:
                spacing 12
                textbutton "新建故事" style "modal_button" action [Function(new_custom_story), Show("story_editor")]
                textbutton "返回" style "modal_button":
                    id "custom_story_list_close"
                    action Hide("custom_story_list")


screen story_editor():
    modal True
    add "bg street"
    add Solid("#050911ee")
    frame:
        style "modal_panel"
        xysize (1120, 650)
        vbox:
            spacing 10
            text "新建 / 编辑故事" style "modal_title"
            viewport:
                xysize (1020, 470)
                vbox:
                    spacing 10
                    text "标题" style "workshop_label"
                    input value VariableInputValue("editor_title") length 60 style "workshop_input":
                        xsize 960
                    hbox:
                        spacing 12
                        textbutton '地点：[MAP_NODES[editor_location]["name"]]' style "modal_button" action Function(cycle_editor_location)
                        textbutton ('讲述者：旁白' if editor_speaker == "none" else '讲述者：[CHARACTERS[editor_speaker]["name"]]') style "modal_button" action Function(cycle_editor_speaker)
                    hbox:
                        spacing 12
                        textbutton '开始日期：第 [editor_min_day] 天' style "modal_button" action Function(cycle_editor_min_day)
                        textbutton '结束日期：第 [editor_max_day] 天' style "modal_button" action Function(cycle_editor_max_day)
                    text "正文" style "workshop_label"
                    input value VariableInputValue("editor_body") length 500 multiline True style "workshop_input":
                        xsize 960
                        ysize 130
                    text "选项 A" style "workshop_label"
                    input value VariableInputValue("editor_choice_a") length 80 style "workshop_input":
                        xsize 960
                    textbutton '效果：[editor_effect_label(editor_effect_a)]' style "modal_button" action Function(cycle_editor_effect_a)
                    text "选项 B" style "workshop_label"
                    input value VariableInputValue("editor_choice_b") length 80 style "workshop_input":
                        xsize 960
                    textbutton '效果：[editor_effect_label(editor_effect_b)]' style "modal_button" action Function(cycle_editor_effect_b)
                    text editor_status style "workshop_hint"
            hbox:
                spacing 12
                textbutton "保存故事" style "modal_button":
                    id "story_save"
                    action Function(save_story_from_editor)
                textbutton "返回列表" style "modal_button":
                    id "story_editor_close"
                    action [Hide("story_editor"), Show("custom_story_list")]


screen confirm_delete_story(story_id):
    modal True
    add Solid("#050911ee")
    frame:
        style "modal_panel"
        xsize 620
        vbox:
            spacing 16
            text "删除这个故事？" style "modal_title"
            text "删除后无法恢复，但不会影响游戏主线和其他随机事件。" style "modal_body"
            hbox:
                spacing 12
                textbutton "确认删除" style "modal_button":
                    id "story_delete_confirm"
                    action [Function(delete_custom_story, story_id), Hide("confirm_delete_story")]
                textbutton "取消" style "modal_button":
                    id "story_delete_cancel"
                    action Hide("confirm_delete_story")


label preview_custom_story:
    if preview_story_id not in CUSTOM_EVENTS:
        return
    $ event = CUSTOM_EVENTS[preview_story_id]
    $ selected_event_choice = -1
    $ play_ambience(event["background"])
    call screen random_event_card(event)
    $ choice = event["choices"][selected_event_choice]
    $ apply_effects(choice["effects"])
    call screen event_result_card(event["title"], choice["result"])
    return

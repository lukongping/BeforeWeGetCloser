style default:
    font "fonts/NotoSansSC-Regular.ttf"

style say_window:
    xfill True
    yalign 1.0
    background "#101722ee"
    padding (42, 24, 42, 30)

style say_label:
    xalign 0.0
    text_align 0.0
    color "#e8bd82"
    size 31

style say_dialogue:
    xalign 0.0
    text_align 0.0
    color "#f4f0e8"
    size 29
    line_spacing 10

style choice_button:
    xfill True
    xsize gui.choice_button_width
    xalign 0.5
    padding (24, 12)
    background "#182130ee"
    hover_background "#2b384eee"
    color "#f4f0e8"

style modal_panel:
    background "#121a28f2"
    padding (40, 32, 40, 32)
    xalign 0.5
    yalign 0.5

style modal_title:
    color "#f4f0e8"
    size 38
    xalign 0.5
    text_align 0.5

style modal_body:
    color "#bdc7d4"
    size 24
    xalign 0.5
    text_align 0.5
    line_spacing 9

style modal_button:
    padding (20, 11)
    background "#243149"
    hover_background "#344761"
    color "#f4f0e8"

style age_number:
    color "#e8bd82"
    size 92
    xalign 0.5

style phone_sender:
    color "#e8bd82"
    size 25

style phone_message:
    color "#f4f0e8"
    size 29
    line_spacing 8

style stat_bar:
    xsize 600
    ysize 14
    left_bar Solid("#e8bd82")
    right_bar Solid("#263247")

style mini_bar:
    xsize 150
    ysize 10
    left_bar Solid("#7fc7d4")
    right_bar Solid("#263247")
style hud_day:
    color "#f4f0e8"
    size 21
    background "#101722bb"
    padding (12, 8)

style hud_label:
    color "#bdc7d4"
    size 18

style relation_name:
    color "#e8bd82"
    size 23
    text_align 0.0
    xalign 0.0

style title_text:
    color "#f4f0e8"
    size 78
    text_align 0.0
    xalign 0.0

style subtitle_text:
    color "#e8bd82"
    size 22
    text_align 0.0
    xalign 0.0

style main_menu_button:
    padding (18, 10)
    xminimum 300
    background "#182130dd"
    hover_background "#2b384eee"
    color "#f4f0e8"


screen choice(items):
    key "game_menu" action Show("quick_menu")
    vbox:
        xalign 0.5
        ypos 270
        yanchor 0.5
        spacing gui.choice_spacing
        for i in items:
            textbutton i.caption style "choice_button" action i.action


screen age_gate():
    modal True
    add "bg apartment"
    add Solid("#070c15cc")
    frame:
        style "modal_panel"
        vbox:
            spacing 16
            text "18+" style "age_number"
            text "本作品仅面向成年人" style "modal_title"
            text "包含成熟情感主题、工作压力、关系沟通与非露骨亲密场景。\n所有角色均为虚构成年人。" style "modal_body"
            textbutton "我已满 18 岁" style "modal_button":
                id "age_accept"
                action [SetVariable("age_gate_passed", True), Return()]
            textbutton "我未满 18 岁，返回" style "modal_button":
                id "age_decline"
                action Return()


screen content_notice():
    modal True
    add "bg apartment"
    add Solid("#070c15cc")
    frame:
        style "modal_panel"
        vbox:
            spacing 16
            text "开始之前" style "modal_title"
            text "这是一段为期七天的关系模拟。工作、市集、四位角色与你的有限精力会互相影响。\n每档游戏还会生成一张随机城市地图，隐藏地点与支线事件会随探索逐步揭示。\n\n亲密场景采用淡出处理，不展示露骨性行为。\n你可以随时从快捷菜单查看地图、关系、章节与创作入口。" style "modal_body"
            textbutton "我了解并继续" style "modal_button":
                id "notice_accept"
                action Return()
            textbutton "返回标题" style "modal_button":
                id "notice_decline"
                action MainMenu()


screen phone_message(sender, message):
    modal True
    add Solid("#050911bb")
    frame:
        style "modal_panel"
        xsize 720
        vbox:
            spacing 16
            text sender style "phone_sender"
            text message style "phone_message"
            textbutton "收起" style "modal_button":
                id "phone_close"
                action Return()


screen relationship_status():
    modal True
    add "bg bookstore"
    add Solid("#070c15dd")
    frame:
        style "modal_panel"
        xpos 0.5
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        xysize (900, 650)
        vbox:
            spacing 7
            text "关系状态" style "modal_title"
            text "体力" style "phone_sender"
            bar value max(0, min(6, energy)) range 6 style "stat_bar"
            text "压力" style "phone_sender"
            bar value max(0, min(6, stress)) range 6 style "stat_bar"
            text "工作准备" style "phone_sender"
            bar value max(0, min(6, work_score)) range 6 style "stat_bar"
            text "市集筹备" style "phone_sender"
            bar value max(0, min(6, festival_prep)) range 6 style "stat_bar"
            for key, info in CHARACTERS.items():
                text '[info["name"]] · [relation_mood(key)]' style "relation_name"
                bar value closeness.get(key, 0) range 10 style "stat_bar"
            text "状态会随着选择变化，但关系没有唯一正确的数值。" style "modal_body"
            textbutton "返回" style "modal_button" action Return()


screen ending_card(title, body):
    modal True
    add Solid("#050911ee")
    frame:
        style "modal_panel"
        xsize 900
        vbox:
            spacing 20
            text title style "title_text"
            text body style "modal_body"
            textbutton "再玩一次" style "modal_button" action Jump("start")
            textbutton "返回标题" style "modal_button" action MainMenu(confirm=False)


screen hud():
    frame:
        xalign 0.0
        yalign 0.0
        background "#101722cc"
        padding (12, 8)
        vbox:
            spacing 5
            hbox:
                spacing 12
                text "第 [day] 天 · [period]" style "hud_day"
                text '[current_weather()["name"]]' style "hud_label"
                textbutton "日历" action Show("chapter_index")
                textbutton "地图" action Show("world_map")
                textbutton "关系状态" action Call("relationship_status")
                textbutton "菜单" action Show("quick_menu")
            hbox:
                spacing 14
                text "体力 [energy]/6" style "hud_label"
                bar value max(0, min(6, energy)) range 6 style "mini_bar"
                text "压力 [stress]/6" style "hud_label"
                bar value max(0, min(6, stress)) range 6 style "mini_bar"
            hbox:
                spacing 14
                text "工作 [work_score]/6" style "hud_label"
                bar value max(0, min(6, work_score)) range 6 style "mini_bar"
                text "市集 [festival_prep]/6" style "hud_label"
                bar value max(0, min(6, festival_prep)) range 6 style "mini_bar"

    if world_nodes:
        frame:
            xalign 1.0
            yalign 0.0
            background "#101722cc"
            padding (8, 6)
            vbox:
                spacing 4
                text "小地图" style "hud_label"
                frame:
                    xsize 176
                    ysize 92
                    background "#0d1420dd"
                    fixed:
                        xsize 168
                        ysize 84
                        for segment in world_edge_segments():
                            frame:
                                xpos segment["x"] * 0.16
                                ypos segment["y"] * 0.16
                                xsize max(1, segment["w"] * 0.16)
                                ysize max(1, segment["h"] * 0.16)
                                background ("#e8bd82aa" if segment["explored"] else "#3b4b67")
                        for node_id, node in world_nodes.items():
                            if node_id in visible_node_ids():
                                frame:
                                    xpos node["x"] * 0.16
                                    ypos node["y"] * 0.16
                                    xsize (8 if node_id == current_node else 5)
                                    ysize (8 if node_id == current_node else 5)
                                    background ("#f4f0e8" if node_id == current_node else ("#e8bd82" if node_id in discovered_nodes else "#65758c"))


screen quick_menu():
    key "game_menu" action Return()
    frame:
        xalign 1.0
        yalign 1.0
        background "#101722ee"
        padding (12, 10)
        vbox:
            spacing 4
            textbutton "保存" action ShowMenu("save")
            textbutton "读取" action ShowMenu("load")
            textbutton "设置" action ShowMenu("preferences")
            textbutton "声音设置" action Show("audio_settings")
            textbutton "回顾" action ShowMenu("history")
            textbutton "关系状态" action Call("relationship_status")
            textbutton "城市地图" action Show("world_map")
            textbutton "日历 / 章节体验" action Show("chapter_index")
            textbutton "角色图鉴" action Show("character_index")
            textbutton "故事工坊" action Show("story_workshop")
            textbutton "创作工具" action Show("creator_hub")
            textbutton "返回标题" action MainMenu(confirm=False):
                id "quick_title"
            textbutton "继续游戏" action Return()


screen main_menu():
    add "bg apartment"
    add Solid("#070c1588")
    frame:
        xalign 0.12
        yalign 0.52
        vbox:
            spacing 9
            text "靠近之前" style "title_text"
            text "BEFORE WE GET CLOSER" style "subtitle_text"
            textbutton "开始故事" style "main_menu_button" action Start()
            textbutton "读取存档" style "main_menu_button" action ShowMenu("load")
            textbutton "章节体验" style "main_menu_button" action Show("chapter_index")
            textbutton "角色图鉴" style "main_menu_button" action Show("character_index")
            textbutton "世界设定" style "main_menu_button" action Show("world_codex")
            textbutton "故事工坊" style "main_menu_button" action Show("story_workshop")
            textbutton "创作工具" style "main_menu_button" action Show("creator_hub")
            textbutton "结局收集" style "main_menu_button" action Show("ending_collection")
            textbutton "设置" style "main_menu_button" action ShowMenu("preferences")
            textbutton "声音设置" style "main_menu_button" action Show("audio_settings")
            textbutton "退出" style "main_menu_button" action Quit(confirm=True)
    text "v0.3.0 · 七日关系模拟 · 随机城市探索 · 18+" xalign 1.0 yalign 1.0:
        color "#b7c1cf"
        size 18

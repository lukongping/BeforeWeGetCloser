style profile_name:
    color "#f4f0e8"
    size 36
    text_align 0.0
    xalign 0.0


style profile_body:
    color "#bdc7d4"
    size 23
    text_align 0.0
    xalign 0.0
    line_spacing 7


style small_label:
    color "#e8bd82"
    size 21
    text_align 0.0
    xalign 0.0


screen creator_hub():
    modal True
    add "bg street"
    add Solid("#070c15dd")
    frame:
        style "modal_panel"
        xpos 0.5
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        xysize (900, 690)
        vbox:
            spacing 8
            text "创作与浏览入口" style "modal_title"
            text "角色、章节、结局与随机世界均集中在 game/story_data.rpy 和 game/world_data.rpy，可快速扩展。" style "modal_body"
            textbutton "世界设定 / 随机规则" style "modal_button" action Show("world_codex")
            textbutton "可视化故事工坊" style "modal_button" action Show("story_workshop")
            if main_menu:
                textbutton "多种子平衡模拟" style "modal_button":
                    id "balance_open"
                    action [Function(run_balance_simulation, 60), Show("balance_report")]
            textbutton "角色图鉴" style "modal_button" action Show("character_index")
            textbutton "章节体验" style "modal_button" action Show("chapter_index")
            textbutton "结局收集" style "modal_button" action Show("ending_collection")
            textbutton "如何新增角色与情节" style "modal_button" action Show("creator_help")
            textbutton "返回" style "modal_button":
                id "creator_close"
                action Hide("creator_hub")


screen creator_help():
    modal True
    add Solid("#050911ee")
    frame:
        style "modal_panel"
        xpos 0.5
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        xysize (940, 690)
        vbox:
            spacing 14
            text "快速增加角色与情节" style "modal_title"
            text "新增角色" style "phone_sender"
            text "在 game/story_data.rpy 的 CHARACTERS 中复制一个条目，修改 name、role、sprite、want、flaw、secret、arc，再把立绘放入 game/images。" style "profile_body"
            text "新增情节" style "phone_sender"
            text "在 CHAPTERS 中添加标题、日期、地点、摘要和 label；随后在 game/script.rpy 中编写同名 label。章节体验与日历会自动读取新条目。" style "profile_body"
            text "新增结局" style "phone_sender"
            text "在 ENDINGS 中添加 key、title、body；剧情末尾写入 persistent.unlocked_endings，即可出现在结局收集中。" style "profile_body"
            text "新增随机地点与事件" style "phone_sender"
            text "在 game/world_data.rpy 的 MAP_NODES 中添加地点，在 RANDOM_EVENTS 中添加标题、地区、日期、权重、互斥组与选项效果。地图生成与事件筛选会自动读取这些数据。" style "profile_body"
            text "可视化自定义故事" style "phone_sender"
            text "从主菜单或快捷菜单打开故事工坊，可以直接填写地点、日期、正文、选项与效果；保存后会写入本地 custom_stories.json，并自动加入随机事件池。" style "profile_body"
            textbutton "返回" style "modal_button":
                id "creator_help_close"
                action Hide("creator_help")


screen character_index():
    modal True
    add "bg bookstore"
    add Solid("#070c15dd")
    frame:
        style "modal_panel"
        xpos 0.5
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        xysize (860, 560)
        vbox:
            spacing 12
            text "角色图鉴" style "modal_title"
            viewport:
                xysize (760, 360)
                vbox:
                    spacing 10
                    for key, info in CHARACTERS.items():
                        textbutton '[info["name"]] · [info["role"]]' style "modal_button" action Show("character_profile", character_id=key)
            textbutton "返回" style "modal_button" action Return()


screen character_profile(character_id):
    modal True
    $ info = CHARACTERS[character_id]
    add "bg bookstore"
    add Solid("#070c15dd")
    frame:
        style "modal_panel"
        xpos 0.5
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        xysize (980, 620)
        hbox:
            spacing 34
            add info["sprite"] xsize 260 ysize 376
            vbox:
                spacing 10
                text info["name"] style "profile_name"
                text '[info["age"]] 岁 · [info["role"]]' style "small_label"
                text info["tagline"] style "profile_body"
                text "想要" style "small_label"
                text info["want"] style "profile_body"
                text "矛盾" style "small_label"
                text info["flaw"] style "profile_body"
                text "秘密" style "small_label"
                text info["secret"] style "profile_body"
                text "本周弧线" style "small_label"
                text info["arc"] style "profile_body"
                textbutton "返回" style "modal_button":
                    id "profile_close"
                    action Return()


screen chapter_index():
    modal True
    add "bg riverside"
    add Solid("#070c15dd")
    frame:
        style "modal_panel"
        xpos 0.5
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        xysize (1040, 630)
        vbox:
            spacing 12
            text "章节体验" style "modal_title"
            text "选择任意章节开始体验；角色状态会重新初始化，并生成一张新的随机城市地图。" style "modal_body"
            viewport:
                xysize (940, 410)
                vbox:
                    spacing 8
                    for chapter in CHAPTERS:
                        textbutton '第[chapter["day"]]天 · [chapter["title"]] · [chapter["location"]]' style "modal_button" action [Hide("chapter_index"), Hide("main_menu"), SetVariable("run_initialized", False), Start(chapter["label"]) if main_menu else Jump(chapter["label"])]
            textbutton "返回" style "modal_button" action Return()


screen ending_collection():
    modal True
    add "bg riverside"
    add Solid("#070c15ee")
    frame:
        style "modal_panel"
        xpos 0.5
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        xysize (980, 620)
        vbox:
            spacing 12
            text "结局收集" style "modal_title"
            text "已解锁 [len(persistent.unlocked_endings)] / [len(ENDINGS)]" style "modal_body"
            viewport:
                xysize (900, 400)
                vbox:
                    spacing 8
                    for key, info in ENDINGS.items():
                        if key in persistent.unlocked_endings:
                            text info["title"] style "profile_body"
                        else:
                            text "尚未解锁" style "profile_body"
            textbutton "返回" style "modal_button" action Return()

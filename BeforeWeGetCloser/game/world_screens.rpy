style map_node:
    padding (10, 7)
    xminimum 112
    background "#1b2740ee"
    hover_background "#344761"
    color "#f4f0e8"
    size 20

style map_node_unknown:
    padding (10, 7)
    xminimum 112
    background "#151d2bee"
    hover_background "#263247"
    color "#7f8b9d"
    size 20

style event_title:
    color "#e8bd82"
    size 36
    text_align 0.0
    xalign 0.0

style event_body:
    color "#f4f0e8"
    size 24
    text_align 0.0
    xalign 0.0
    line_spacing 8

style event_choice:
    xfill True
    padding (18, 10)
    background "#243149"
    hover_background "#344761"
    color "#f4f0e8"
    size 23

style codex_body:
    color "#bdc7d4"
    size 22
    text_align 0.0
    xalign 0.0
    line_spacing 7


screen world_map():
    modal True
    $ weather = current_weather()
    add "bg riverside"
    add Solid("#050911dd")
    if weather["id"] in ("rain", "drizzle"):
        add Solid("#16324f3d")
        for drop_index in range(30):
            frame:
                xpos (drop_index * 97 + run_seed) % 1240
                ypos (drop_index * 53 + day * 29) % 680
                xsize 2
                ysize 18
                background "#b9d8e84d"
    elif weather["id"] == "wind":
        for wind_index in range(12):
            frame:
                xpos (wind_index * 131 + run_seed) % 1180
                ypos (wind_index * 61 + day * 17) % 650
                xsize 90
                ysize 2
                background "#c7a0e833"
    elif weather["id"] == "clear":
        add Solid("#e8bd8214")
    else:
        add Solid("#bdc7d41a")
    frame:
        style "modal_panel"
        xysize (1160, 690)
        vbox:
            spacing 6
            text "临江 · 七日探索图" style "modal_title"
            text '种子 [run_seed] · 第 [day] 天 · [weather["name"]] · 行动 [explore_actions_left]/2 · 当前：[world_nodes[current_node]["name"]]' style "modal_body"
            frame:
                xsize 1060
                ysize 460
                background "#0d1420cc"
                fixed:
                    xsize 1040
                    ysize 450
                    for segment in world_edge_segments():
                        frame:
                            xpos segment["x"]
                            ypos segment["y"]
                            xsize segment["w"]
                            ysize segment["h"]
                            background ("#e8bd82bb" if segment["explored"] else ("#4d6488" if segment["visible"] else "#26324766"))
                    for node_id, node in world_nodes.items():
                        if node_id in visible_node_ids():
                            textbutton node_label(node_id) style ("map_node_unknown" if node_id not in discovered_nodes else "map_node"):
                                xpos node["x"]
                                ypos node["y"]
                                action [Hide("world_map"), Call("explore_node", node_id=node_id)]
                                sensitive can_explore_node(node_id)
            text '已发现 [len(discovered_nodes)]/[len(world_nodes)] · 走访 [len(visited_nodes)] 处 · 金色路线为已探索区域' style "modal_body"
            text '区域传闻 · [DISTRICTS[world_nodes[current_node]["district"]]["name"]]：[district_rumor(world_nodes[current_node]["district"])]' style "codex_body"
            hbox:
                spacing 12
                textbutton "回家休息" style "modal_button":
                    action [Hide("world_map"), Call("rest_at_home")]
                    sensitive explore_actions_left > 0
                textbutton "世界设定 / 线索" style "modal_button" action Show("world_codex")
                textbutton "返回" style "modal_button":
                    id "map_close"
                    action Hide("world_map")


screen random_event_card(event):
    modal True
    add event["background"]
    add Solid("#050911cc")
    frame:
        style "modal_panel"
        xysize (1020, 610)
        hbox:
            spacing 30
            if event.get("speaker"):
                add CHARACTERS[event["speaker"]]["sprite"]:
                    xsize 250
                    ysize 362
            vbox:
                xsize 650
                spacing 14
                if event.get("chain"):
                    text event_chain_label(event) style "codex_body"
                text event["title"] style "event_title"
                text event["body"] style "event_body"
                for choice_index, choice in enumerate(event["choices"]):
                    if choice_index == 0:
                        textbutton choice["caption"] style "event_choice":
                            id "random_event_choice_0"
                            action [SetVariable("selected_event_choice", choice_index), Return()]
                    else:
                        textbutton choice["caption"] style "event_choice":
                            id "random_event_choice_1"
                            action [SetVariable("selected_event_choice", choice_index), Return()]


screen event_result_card(title, result):
    modal True
    add Solid("#050911ee")
    frame:
        style "modal_panel"
        xsize 860
        vbox:
            spacing 18
            text title style "event_title"
            text result style "event_body"
            textbutton "继续" style "modal_button":
                id "event_result_close"
                action Return()


screen location_card(title, body, background):
    modal True
    add background
    add Solid("#050911cc")
    frame:
        style "modal_panel"
        xsize 860
        vbox:
            spacing 18
            text title style "event_title"
            text body style "event_body"
            textbutton "继续" style "modal_button":
                id "location_close"
                action Return()


screen world_codex():
    modal True
    add "bg riverside"
    add Solid("#050911ee")
    frame:
        style "modal_panel"
        xysize (1100, 660)
        vbox:
            spacing 12
            text WORLD["title"] style "modal_title"
            viewport:
                xysize (1000, 500)
                vbox:
                    spacing 12
                    text WORLD["premise"] style "codex_body"
                    text WORLD["theme"] style "phone_sender"
                    text "世界规则" style "phone_sender"
                    for rule in WORLD["rules"]:
                        text "· " + rule style "codex_body"
                    text "城区" style "phone_sender"
                    for key, info in DISTRICTS.items():
                        text '[info["name"]]：[info["description"]]' style "codex_body"
                    text "当前天气" style "phone_sender"
                    text '[current_weather()["name"]]：[current_weather()["note"]]' style "codex_body"
                    text "区域传闻" style "phone_sender"
                    for key, info in DISTRICTS.items():
                        text '[info["name"]]：[district_rumor(key)]' style "codex_body"
                    text "角色事件链" style "phone_sender"
                    for chain_id, chain in EVENT_CHAINS.items():
                        $ chain_counts = event_chain_progress(chain_id)
                        text '[chain["name"]]：[chain_counts[0]]/[chain_counts[1]]' style "codex_body"
                    text "本档线索" style "phone_sender"
                    if clues:
                        for clue in sorted(clues):
                            text "· " + clue style "codex_body"
                    else:
                        text "尚未发现支线线索。探索未知信号，可能会看到这座城市不同的脸。" style "codex_body"
            textbutton "返回" style "modal_button":
                id "codex_close"
                action Hide("world_codex")

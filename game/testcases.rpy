testsuite vertical_slice:
    testcase age_gate:
        $ persistent.age_confirmed = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "开始故事"
        advance until screen "age_gate"
        pause 0.1
        click id "age_accept" until not screen "age_gate"
        advance until screen "content_notice"
        pause 0.1
        click id "notice_accept" until not screen "content_notice"
        advance until screen "hud"
        advance until screen "phone_message"
        pause 0.1
        click id "phone_close" until not screen "phone_message"
        assert eval age_gate_passed
        assert eval persistent.age_confirmed
        keysym "game_menu"
        advance until screen "quick_menu"
        click "返回标题"
        advance until screen "main_menu"

    testcase ui_menus:
        $ _test.timeout = 20
        $ persistent.age_confirmed = True
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "开始故事"
        advance until screen "content_notice"
        pause 0.1
        click id "notice_accept" until not screen "content_notice"
        advance until screen "hud"
        click "关系状态"
        advance until screen "relationship_status"
        click "返回" until not screen "relationship_status"
        keysym "game_menu"
        advance until screen "quick_menu"
        click "创作工具"
        advance until screen "creator_hub"
        click "如何新增角色与情节"
        advance until screen "creator_help"
        click id "creator_help_close" until not screen "creator_help"
        click id "creator_close" until not screen "creator_hub"
        click "继续游戏" until not screen "quick_menu"
        advance until screen "phone_message"
        pause 0.1
        click id "phone_close" until not screen "phone_message"
        keysym "game_menu"
        advance until screen "quick_menu"
        click "返回标题"
        advance until screen "main_menu"

    testcase creator_chapter_jump:
        $ _test.timeout = 20
        $ persistent.age_confirmed = True
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "章节体验"
        advance until screen "chapter_index"
        pause 0.1
        click "第4天 · 糖与苦味 · 社区咖啡店" until not screen "chapter_index"
        advance until screen "hud"
        assert eval day == 4
        assert eval run_initialized
        assert eval closeness["lin"] >= 0
        advance until screen "choice"
        click "陪她整理摊位方案，把问题拆成能做的部分。"
        click "菜单"
        advance until screen "quick_menu"
        click id "quick_title"
        advance until screen "main_menu"

    testcase close_route:
        $ _test.timeout = 60
        $ persistent.age_confirmed = True
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "开始故事"
        advance until screen "content_notice"
        pause 0.1
        click id "notice_accept" until not screen "content_notice"
        advance until screen "phone_message"
        pause 0.1
        click id "phone_close" until not screen "phone_message"
        advance until screen "choice"
        click "关掉电脑，现在过去。"
        advance until screen "choice"
        click "先问林乔，她希望你怎么做。"
        advance until screen "choice"
        click "直接问他为什么总是让你让步。"
        advance until screen "choice"
        click "去书店找林乔。"
        advance until screen "choice"
        click "先听林乔说她的顾虑，不急着给方案。"
        advance until screen "choice"
        click "帮许知夏把作品挂起来，但不强迫她上台。"
        advance until screen "choice"
        click "坦白你也会犹豫，但愿意一起想办法。"
        advance until screen "choice"
        click "拒绝背锅，先完成周日演示。"
        advance until screen "choice"
        click "去书店帮林乔照看摊位。"
        advance until screen "choice"
        click "把问题摊开，让大家一起决定怎么补救。"
        advance until screen "choice"
        click "请周越一起上台，把分工讲清楚。"
        advance until screen "choice"
        click "认真开始一段关系，接受不完美但持续的沟通。"
        advance until screen "ending_card"
        assert eval ending_key == "close"
        assert eval "close" in persistent.unlocked_endings
        click "返回标题"
        advance until screen "main_menu"

    testcase friends_route:
        $ _test.timeout = 20
        $ persistent.age_confirmed = True
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "章节体验"
        advance until screen "chapter_index"
        click "第7天 · 靠近之前 · 办公室 / 河岸" until not screen "chapter_index"
        advance until screen "choice"
        click "独立完成演示，把团队方案讲清楚。"
        advance until screen "choice"
        click "和许知夏做朋友，也支持她走自己的路。"
        advance until screen "ending_card"
        assert eval ending_key == "friends"
        assert eval final_route == "xu"
        click "返回标题"
        advance until screen "main_menu"

    testcase solo_route:
        $ _test.timeout = 20
        $ persistent.age_confirmed = True
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "章节体验"
        advance until screen "chapter_index"
        click "第7天 · 靠近之前 · 办公室 / 河岸" until not screen "chapter_index"
        advance until screen "choice"
        click "请周越一起上台，把分工讲清楚。"
        advance until screen "choice"
        click "先回到自己的生活，不急着进入关系。"
        advance until screen "ending_card"
        assert eval ending_key == "solo"
        assert eval final_route == "solo"
        click "返回标题"
        advance until screen "main_menu"

    testcase world_map_generation:
        $ _test.timeout = 20
        $ reset_run_state(12345)
        $ layout_one = repr(sorted((key, node["x"], node["y"]) for key, node in world_nodes.items()))
        $ edges_one = repr(world_edges)
        assert eval len(world_nodes) == len(MAP_NODES)
        assert eval world_graph_connected()
        assert eval all(key in world_nodes for key in ("apartment", "office", "cafe", "bookstore", "riverside", "street"))
        assert eval len(discovered_nodes) == 1 and "apartment" in discovered_nodes
        $ reset_run_state(12345)
        assert eval repr(sorted((key, node["x"], node["y"]) for key, node in world_nodes.items())) == layout_one
        assert eval repr(world_edges) == edges_one
        $ reset_run_state(54321)
        assert eval repr(sorted((key, node["x"], node["y"]) for key, node in world_nodes.items())) != layout_one

    testcase random_event_rules:
        $ _test.timeout = 20
        $ reset_run_state(12345)
        $ day = 4
        assert eval event_eligible("rain_receipt", "cafe")
        $ completed_events.add("rain_receipt")
        $ used_event_groups.add("tang_money")
        assert eval not event_eligible("rain_receipt", "cafe")
        assert eval event_eligible("tang_recipe", "cafe")
        $ completed_events.add("tang_recipe")
        assert eval not event_eligible("tang_recipe", "cafe")
        $ energy = 3
        $ stress = 2
        $ apply_effects({"energy": -1, "stress": -1, "close": {"tang": 2}, "flags": ["test_effect"], "clues": ["test_clue"]})
        assert eval energy == 2
        assert eval stress == 1
        assert eval closeness["tang"] == 2
        assert eval "test_effect" in flags
        assert eval "test_clue" in clues

    testcase map_presentation_rules:
        $ _test.timeout = 20
        $ reset_run_state(24680)
        $ day = 2
        $ weather_one = current_weather()["id"]
        assert eval weather_one in [item["id"] for item in WEATHER]
        assert eval current_weather()["id"] == weather_one
        assert eval district_rumor("old_town") == district_rumor("old_town")
        $ visited_nodes = set(world_nodes)
        assert eval all(segment["explored"] for segment in world_edge_segments())

    testcase clue_narrative_linkage:
        $ _test.timeout = 20
        $ reset_run_state(12345)
        $ closeness["lin"] = 2
        $ clues.add("社区书架计划")
        assert eval relation_mood("lin") == "愿意与你分享真实计划"
        $ ending_key = "close"
        assert eval "社区书架计划" in clue_ending_echo()
        $ clues.clear()
        assert eval clue_ending_echo() == ""

    testcase event_chain_rules:
        $ _test.timeout = 20
        $ reset_run_state(12345)
        $ day = 3
        $ completed_events.add("qiao_note")
        $ closeness["lin"] = 2
        assert eval event_eligible("qiao_roof", "park")
        assert eval not event_eligible("qiao_bookstall", "riverside")
        $ completed_events.add("qiao_roof")
        $ closeness["lin"] = 3
        $ day = 5
        assert eval event_eligible("qiao_bookstall", "riverside")
        assert eval event_chain_progress("qiao_bookstall") == (2, 3)
        $ festival_prep = 0
        assert eval not event_eligible("festival_volunteers", "riverside")
        $ festival_prep = 1
        assert eval event_eligible("festival_volunteers", "riverside")
        $ completed_events.add("zhou_umbrella")
        $ flags.append("zhou_umbrella_talk")
        assert eval event_eligible("zhou_call", "office")

    testcase world_map_ui:
        $ _test.timeout = 20
        $ persistent.age_confirmed = True
        $ forced_seed = 13579
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "章节体验"
        advance until screen "chapter_index"
        click "第4天 · 糖与苦味 · 社区咖啡店" until not screen "chapter_index"
        advance until screen "hud"
        assert eval run_seed == 13579
        click "地图"
        advance until screen "world_map"
        assert eval len(world_nodes) == len(MAP_NODES)
        click "世界设定 / 线索"
        advance until screen "world_codex"
        click id "codex_close" until not screen "world_codex"
        click id "map_close" until not screen "world_map"
        click "菜单"
        advance until screen "quick_menu"
        click id "quick_title"
        advance until screen "main_menu"
        $ forced_seed = None

    testcase world_exploration_flow:
        $ _test.timeout = 20
        $ persistent.age_confirmed = True
        $ forced_seed = 97531
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "章节体验"
        advance until screen "chapter_index"
        click "第4天 · 糖与苦味 · 社区咖啡店" until not screen "chapter_index"
        advance until screen "hud"
        $ discovered_nodes = set(world_nodes)
        $ visited_nodes = {"apartment"}
        $ current_node = "apartment"
        click "地图"
        advance until screen "world_map"
        click "· 社区咖啡店"
        advance until screen "random_event_card"
        assert eval current_node == "cafe"
        assert eval "cafe" in visited_nodes
        assert eval explore_actions_left == 1
        click id "random_event_choice_0"
        advance until screen "event_result_card"
        click id "event_result_close"
        click "菜单"
        advance until screen "quick_menu"
        click id "quick_title"
        advance until screen "main_menu"
        $ forced_seed = None

    testcase balance_simulation:
        $ _test.timeout = 30
        $ first_result = simulate_seed(10000, "balanced")
        $ second_result = simulate_seed(10000, "balanced")
        assert eval first_result == second_result
        assert eval first_result["events"] > 0
        assert eval len(first_result["resource_curve"]) == 7
        $ run_balance_simulation(8)
        $ report = last_balance_report
        assert eval report["seed_count"] == 8
        assert eval sum(report["ending_distribution"].values()) == 8
        assert eval len(report["resource_curves"]["energy"]) == 7
        $ reset_run_state(10000)

    testcase balance_report_ui:
        $ _test.timeout = 30
        $ persistent.age_confirmed = True
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "创作工具"
        advance until screen "creator_hub"
        click id "balance_open" until screen "balance_report"
        assert eval last_balance_report["seed_count"] == 60
        click id "balance_export"
        assert eval os.path.exists(os.path.join(renpy.config.savedir, "balance_report.json"))
        click id "balance_close" until not screen "balance_report"
        click id "creator_close" until not screen "creator_hub"

    testcase audio_settings_flow:
        $ _test.timeout = 20
        $ persistent.age_confirmed = True
        $ persistent.audio_enabled = True
        $ original_music_volume = get_audio_volume("music")
        $ renpy.game.preferences.set_volume("music", 0.4)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "声音设置"
        advance until screen "audio_settings"
        click id "audio_music_up"
        assert eval get_audio_volume("music") > 0.4
        click id "audio_toggle"
        assert eval not persistent.audio_enabled
        click id "audio_toggle"
        assert eval persistent.audio_enabled
        click id "audio_settings_close" until not screen "audio_settings"
        $ renpy.game.preferences.set_volume("music", original_music_volume)

    testcase story_workshop_flow:
        $ _test.timeout = 20
        $ persistent.age_confirmed = True
        if not screen "main_menu":
            run MainMenu(confirm=False)
        advance until screen "main_menu"
        click "故事工坊"
        advance until screen "story_workshop"
        click "新建故事"
        advance until screen "story_editor"
        $ editor_title = "测试故事"
        $ editor_body = "这是一条用于验证可视化故事工坊的测试故事。"
        $ editor_choice_a = "选择帮助"
        $ editor_choice_b = "选择休息"
        click id "story_save"
        assert eval editor_story_id in CUSTOM_EVENTS
        assert eval editor_story_id in RANDOM_EVENTS
        click pos (320, 625)
        advance until screen "custom_story_list"
        click "编辑"
        advance until screen "story_editor"
        assert eval editor_title == "测试故事"
        click pos (320, 625)
        advance until screen "custom_story_list"
        click id "custom_story_list_close" until not screen "custom_story_list"
        click id "workshop_close" until not screen "story_workshop"
        $ delete_custom_story(editor_story_id)

default last_balance_report = None
default balance_export_status = ""


init python:

    import json
    import os
    import random

    BALANCE_POLICIES = ["balanced", "self_care", "work_heavy", "social_heavy"]

    MAIN_STORY_EFFECTS = {
        "balanced": {
            1: {"energy": -1, "stress": 1, "work": 1, "close": {"lin": 2}},
            2: {"energy": -1, "work": 1, "festival": 1, "close": {"tang": 2}},
            3: {"energy": -1, "festival": 2, "close": {"lin": 1, "xu": 1}},
            4: {"energy": -1, "stress": 1, "festival": 2, "close": {"tang": 2}},
            5: {"energy": -1, "stress": 1, "work": 2, "close": {"zhou": 2}},
            6: {"energy": -1, "festival": 2, "close": {"xu": 2}},
            7: {"energy": -1, "stress": 1, "work": 2},
        },
        "self_care": {
            1: {"energy": 1, "stress": -1},
            2: {"energy": 2, "stress": -1},
            3: {"stress": -1},
            4: {"energy": 1, "stress": -1},
            5: {"stress": -1},
            6: {"energy": 2, "stress": -1, "festival": -1},
            7: {"energy": 1, "stress": -1, "work": 1},
        },
        "work_heavy": {
            1: {"energy": -1, "stress": 1, "work": 2},
            2: {"energy": -1, "work": 2},
            3: {"energy": -1, "stress": 1, "work": 1, "festival": 1},
            4: {"energy": -1, "stress": 1, "work": 1},
            5: {"energy": -1, "stress": 1, "work": 2},
            6: {"energy": -1, "stress": 1, "festival": 1, "work": 1},
            7: {"energy": -1, "stress": 1, "work": 2},
        },
        "social_heavy": {
            1: {"energy": -1, "festival": 1, "close": {"lin": 2}},
            2: {"energy": -1, "festival": 1, "close": {"tang": 2}},
            3: {"energy": -1, "festival": 2, "close": {"lin": 1, "xu": 1}},
            4: {"energy": -1, "festival": 1, "close": {"tang": 2}},
            5: {"energy": -1, "close": {"zhou": 2}},
            6: {"energy": -1, "festival": 2, "close": {"lin": 1, "tang": 1, "xu": 1}},
            7: {"energy": -1, "close": {"lin": 1, "tang": 1, "zhou": 1, "xu": 1}},
        },
    }

    def simulation_choice_index(event_id, policy, seed, day):
        choices = RANDOM_EVENTS[event_id]["choices"]
        if policy == "self_care":
            scores = []
            for choice in choices:
                effects = choice["effects"]
                score = effects.get("energy", 0) * 3 - effects.get("stress", 0) * 2
                score -= effects.get("work", 0) + effects.get("festival", 0)
                scores.append(score)
            return scores.index(max(scores))
        if policy == "work_heavy":
            scores = [choice["effects"].get("work", 0) * 3 + choice["effects"].get("festival", 0) for choice in choices]
            return scores.index(max(scores))
        return (seed + day * 7 + stable_hash(event_id)) % len(choices)

    def simulation_final_route(policy, seed):
        if policy == "self_care":
            return "solo"
        if policy == "work_heavy":
            return "work"
        ranked = sorted(CHARACTERS.keys(), key=lambda key: (closeness.get(key, 0), -friction.get(key, 0)), reverse=True)
        return ranked[(seed + len(completed_events)) % len(ranked)]

    def simulate_seed(seed, policy):
        global day, energy, stress, work_score, festival_prep
        global current_node, explore_actions_left
        reset_run_state(seed)
        event_ids = []
        daily_counts = []
        resource_curve = []
        chain_completions = 0
        rng = random.Random(seed + 31337)

        for simulation_day in range(1, 8):
            day = simulation_day
            explore_actions_left = 2
            apply_effects(MAIN_STORY_EFFECTS[policy][simulation_day])
            events_today = 0

            for _ in range(2):
                candidates = [
                    node_id for node_id in visible_node_ids()
                    if node_id != current_node and explore_actions_left > 0 and not (node_id not in visited_nodes and energy <= 0)
                ]
                if not candidates:
                    explore_actions_left -= 1
                    energy = min(6, energy + 2)
                    stress = max(0, stress - 1)
                    current_node = "apartment"
                    continue

                unvisited = [node_id for node_id in candidates if node_id not in visited_nodes]
                node_id = rng.choice(unvisited if unvisited else candidates)
                if node_id not in visited_nodes:
                    energy = max(0, energy - 1)
                explore_actions_left -= 1
                current_node = node_id
                visited_nodes.add(node_id)
                discovered_nodes.add(node_id)
                discovered_nodes.update(node_neighbors(node_id))

                event_id = choose_random_event(node_id)
                if not event_id:
                    continue
                mark_event_started(event_id)
                event_ids.append(event_id)
                events_today += 1
                choice_index = simulation_choice_index(event_id, policy, seed, simulation_day)
                apply_effects(RANDOM_EVENTS[event_id]["choices"][choice_index]["effects"])

            daily_counts.append(events_today)
            resource_curve.append({
                "energy": energy,
                "stress": stress,
                "work": work_score,
                "festival": festival_prep,
            })

        for chain in EVENT_CHAINS.values():
            if all(event_id in completed_events for event_id in chain["stages"]):
                chain_completions += 1

        route = simulation_final_route(policy, seed)
        ending = select_ending_key(route)
        return {
            "seed": seed,
            "policy": policy,
            "events": len(event_ids),
            "unique_events": len(set(event_ids)),
            "daily_counts": daily_counts,
            "resource_curve": resource_curve,
            "chain_completions": chain_completions,
            "ending": ending,
            "final_stats": {
                "energy": energy,
                "stress": stress,
                "work": work_score,
                "festival": festival_prep,
            },
        }

    def run_balance_simulation(seed_count=60):
        global last_balance_report, balance_export_status
        seed_count = max(4, min(500, int(seed_count)))
        results = []
        for index in range(seed_count):
            seed = 10000 + index * 7919
            policy = BALANCE_POLICIES[index % len(BALANCE_POLICIES)]
            results.append(simulate_seed(seed, policy))

        ending_distribution = {key: 0 for key in ENDINGS}
        policy_distribution = {policy: 0 for policy in BALANCE_POLICIES}
        resource_curves = {key: [] for key in ("energy", "stress", "work", "festival")}
        for result in results:
            ending_distribution[result["ending"]] += 1
            policy_distribution[result["policy"]] += 1
            for day_index, values in enumerate(result["resource_curve"]):
                for key in resource_curves:
                    resource_curves[key].append(values[key])

        averaged_curves = {}
        for key, values in resource_curves.items():
            averaged_curves[key] = [
                round(sum(values[day_index::7]) / seed_count, 2)
                for day_index in range(7)
            ]

        average_events = sum(result["events"] for result in results) / seed_count
        average_unique = sum(result["unique_events"] for result in results) / seed_count
        average_chains = sum(result["chain_completions"] for result in results) / seed_count
        warnings = []
        if average_events < 6:
            warnings.append("事件密度偏低：可提高支线事件权重或每日行动数。")
        if average_events > 13:
            warnings.append("事件密度偏高：主线场景可能被支线挤压。")
        if averaged_curves["energy"][-1] < 1.5:
            warnings.append("周末平均体力偏低：需要检查连续消耗。")
        if averaged_curves["stress"][-1] > 4.5:
            warnings.append("周末平均压力偏高：需要增加恢复路径。")
        if average_chains < 0.2:
            warnings.append("角色事件链完成率偏低：可放宽前置条件或增加链事件权重。")

        last_balance_report = {
            "seed_count": seed_count,
            "average_events": round(average_events, 2),
            "average_unique_events": round(average_unique, 2),
            "average_chain_completions": round(average_chains, 2),
            "ending_distribution": ending_distribution,
            "policy_distribution": policy_distribution,
            "resource_curves": averaged_curves,
            "warnings": warnings,
        }
        balance_export_status = ""

    def export_balance_report():
        global balance_export_status
        if not last_balance_report:
            balance_export_status = "请先运行一次模拟。"
            return
        path = os.path.join(renpy.config.savedir, "balance_report.json")
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(last_balance_report, handle, ensure_ascii=False, indent=2)
        balance_export_status = "已导出：" + path


screen balance_report():
    modal True
    add "bg office"
    add Solid("#050911dd")
    frame:
        style "modal_panel"
        xysize (1040, 680)
        vbox:
            spacing 10
            text "多种子平衡模拟" style "modal_title"
            if last_balance_report:
                viewport:
                    xysize (920, 470)
                    vbox:
                        spacing 10
                        text '模拟种子：[last_balance_report["seed_count"]] · 平均事件：[last_balance_report["average_events"]] · 平均独立事件：[last_balance_report["average_unique_events"]]' style "profile_body"
                        text '平均完整角色事件链：[last_balance_report["average_chain_completions"]]' style "profile_body"
                        text "结局分布" style "phone_sender"
                        for key, count in last_balance_report["ending_distribution"].items():
                            if count:
                                text '[ENDINGS[key]["title"]]：[count]' style "profile_body"
                        text "每日平均资源曲线" style "phone_sender"
                        for day_index in range(7):
                            text '第 [day_index + 1] 天 · 体力 [last_balance_report["resource_curves"]["energy"][day_index]] · 压力 [last_balance_report["resource_curves"]["stress"][day_index]] · 工作 [last_balance_report["resource_curves"]["work"][day_index]] · 市集 [last_balance_report["resource_curves"]["festival"][day_index]]' style "profile_body"
                        text "平衡提示" style "phone_sender"
                        if last_balance_report["warnings"]:
                            for warning in last_balance_report["warnings"]:
                                text "· " + warning style "profile_body"
                        else:
                            text "当前种子样本未触发明显平衡警报。" style "profile_body"
                        if balance_export_status:
                            text balance_export_status style "small_label"
            else:
                text "尚未运行模拟。" style "modal_body"
            hbox:
                spacing 12
                textbutton "重新模拟 60 个种子" style "modal_button":
                    id "balance_rerun"
                    action Function(run_balance_simulation, 60)
                textbutton "导出 JSON" style "modal_button":
                    id "balance_export"
                    action Function(export_balance_report)
                textbutton "返回" style "modal_button":
                    id "balance_close"
                    action Hide("balance_report")

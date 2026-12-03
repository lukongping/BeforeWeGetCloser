default run_seed = 0
default forced_seed = None
default world_nodes = {}
default world_edges = []
default discovered_nodes = set()
default visited_nodes = set(["apartment"])
default current_node = "apartment"
default explore_actions_left = 2
default completed_events = set()
default used_event_groups = set()
default clues = set()
default inventory = {}
default random_event_id = ""
default selected_event_choice = -1


init python:

    import random

    def clamp_stat(value):
        return max(0, min(6, value))

    def stable_hash(text):
        value = 2166136261
        for char in text:
            value ^= ord(char)
            value = (value * 16777619) & 0xffffffff
        return value

    def current_weather():
        index = (run_seed + day * 17 + stable_hash(str(day))) % len(WEATHER)
        return WEATHER[index]

    def district_rumor(district):
        rumors = DISTRICT_RUMORS.get(district, ["这里暂时没有新的传闻。"])
        index = (run_seed + stable_hash(district)) % len(rumors)
        return rumors[index]

    def build_world_edges(rng):
        node_ids = list(world_nodes.keys())
        connected = {"apartment"}
        edges = set()

        while len(connected) < len(node_ids):
            candidates = []
            for source in connected:
                for target in node_ids:
                    if target in connected:
                        continue
                    dx = world_nodes[source]["x"] - world_nodes[target]["x"]
                    dy = world_nodes[source]["y"] - world_nodes[target]["y"]
                    distance = (dx * dx + dy * dy) ** 0.5
                    candidates.append((distance * rng.uniform(0.72, 1.32), source, target))
            _, source, target = min(candidates)
            edges.add(tuple(sorted((source, target))))
            connected.add(target)

        node_ids = list(world_nodes.keys())
        for index, source in enumerate(node_ids):
            for target in node_ids[index + 1:]:
                if tuple(sorted((source, target))) in edges:
                    continue
                dx = world_nodes[source]["x"] - world_nodes[target]["x"]
                dy = world_nodes[source]["y"] - world_nodes[target]["y"]
                distance = (dx * dx + dy * dy) ** 0.5
                if distance <= 250 and rng.random() < 0.42:
                    edges.add(tuple(sorted((source, target))))

        return sorted(edges)

    def reset_world_state(seed=None):
        global run_seed, world_nodes, world_edges
        global discovered_nodes, visited_nodes, current_node
        global explore_actions_left, completed_events, used_event_groups
        global clues, inventory, random_event_id, selected_event_choice

        if seed is None:
            if forced_seed is not None:
                seed = forced_seed
            else:
                seed = random.randint(1, 999999)

        run_seed = int(seed)
        rng = random.Random(run_seed)
        world_nodes = {}

        fixed_ids = [key for key, info in MAP_NODES.items() if info.get("anchor")]
        random_ids = [key for key, info in MAP_NODES.items() if not info.get("anchor")]
        rng.shuffle(random_ids)

        used_slots = {MAP_NODES[key]["slot"] for key in fixed_ids}
        available_slots = [slot for slot in range(len(MAP_SLOTS)) if slot not in used_slots]

        for key in fixed_ids:
            info = dict(MAP_NODES[key])
            info["x"], info["y"] = MAP_SLOTS[info["slot"]]
            world_nodes[key] = info

        for key, slot in zip(random_ids, available_slots):
            info = dict(MAP_NODES[key])
            info["slot"] = slot
            info["x"], info["y"] = MAP_SLOTS[slot]
            world_nodes[key] = info

        world_edges = build_world_edges(rng)
        discovered_nodes = {"apartment"}
        visited_nodes = {"apartment"}
        current_node = "apartment"
        explore_actions_left = 2
        completed_events = set()
        used_event_groups = set()
        clues = set()
        inventory = {}
        random_event_id = ""
        selected_event_choice = -1

    def world_graph_connected():
        if not world_nodes:
            return False
        seen = {"apartment"}
        changed = True
        while changed:
            changed = False
            for source, target in world_edges:
                if source in seen and target not in seen:
                    seen.add(target)
                    changed = True
                elif target in seen and source not in seen:
                    seen.add(source)
                    changed = True
        return seen == set(world_nodes.keys())

    def node_neighbors(node_id):
        neighbors = set()
        for source, target in world_edges:
            if source == node_id:
                neighbors.add(target)
            elif target == node_id:
                neighbors.add(source)
        return neighbors

    def visible_node_ids():
        visible = set(discovered_nodes)
        for node_id in visited_nodes:
            visible.update(node_neighbors(node_id))
        return visible

    def node_label(node_id):
        info = world_nodes[node_id]
        if node_id not in discovered_nodes:
            return "未知信号"
        if node_id == current_node:
            return "【当前】" + info["name"]
        if node_id in visited_nodes:
            return "✓ " + info["name"]
        return "· " + info["name"]

    def can_explore_node(node_id):
        if node_id not in visible_node_ids():
            return False
        if node_id == current_node:
            return False
        if explore_actions_left <= 0:
            return False
        if node_id not in visited_nodes and energy <= 0:
            return False
        return True

    def event_eligible(event_id, node_id):
        event = RANDOM_EVENTS[event_id]
        node = world_nodes[node_id]

        if event.get("once", True) and event_id in completed_events:
            return False
        if event.get("group") in used_event_groups:
            return False
        if day < event.get("min_day", 1) or day > event.get("max_day", 7):
            return False
        if node["district"] not in event.get("districts", []):
            if node_id not in event.get("locations", []):
                return False
        if not set(event.get("requires_flags", [])).issubset(set(flags)):
            return False
        if event.get("requires_any_flags") and not set(event["requires_any_flags"]).intersection(set(flags)):
            return False
        if not set(event.get("requires_events", [])).issubset(set(completed_events)):
            return False
        if not set(event.get("requires_clues", [])).issubset(set(clues)):
            return False
        if festival_prep < event.get("min_festival", 0):
            return False
        if set(event.get("excludes_flags", [])).intersection(set(flags)):
            return False
        for key, value in event.get("min_closeness", {}).items():
            if closeness.get(key, 0) < value:
                return False
        for key, value in event.get("max_friction", {}).items():
            if friction.get(key, 0) > value:
                return False
        return True

    def event_chain_progress(chain_id):
        chain = EVENT_CHAINS.get(chain_id)
        if not chain:
            return 0, 0
        stages = chain["stages"]
        completed = sum(1 for event_id in stages if event_id in completed_events)
        return completed, len(stages)

    def event_chain_label(event):
        chain_id = event.get("chain")
        if not chain_id:
            return ""
        chain = EVENT_CHAINS[chain_id]
        completed, total = event_chain_progress(chain_id)
        return "事件链 · %s · %d/%d" % (chain["name"], completed, total)

    def choose_random_event(node_id):
        eligible = [event_id for event_id in RANDOM_EVENTS if event_eligible(event_id, node_id)]
        if not eligible:
            return ""

        selection_seed = (
            run_seed
            + stable_hash(node_id) * 31
            + day * 997
            + len(completed_events) * 7919
            + len(used_event_groups) * 104729
        )
        rng = random.Random(selection_seed)
        weather_id = current_weather()["id"]
        weights = []
        for event_id in eligible:
            weight = RANDOM_EVENTS[event_id].get("weight", 1)
            if weather_id in ("rain", "drizzle") and event_id == "rain_receipt":
                weight += 2
            if weather_id in ("clear", "wind") and event_id in ("festival_lights", "festival_route", "festival_volunteers"):
                weight += 1
            weights.append(weight)
        return rng.choices(eligible, weights=weights, k=1)[0]

    def mark_event_started(event_id):
        event = RANDOM_EVENTS[event_id]
        if event.get("once", True):
            completed_events.add(event_id)
        if event.get("group"):
            used_event_groups.add(event["group"])

    def apply_effects(effects):
        global energy, stress, work_score, festival_prep

        energy = clamp_stat(energy + effects.get("energy", 0))
        stress = clamp_stat(stress + effects.get("stress", 0))
        work_score = clamp_stat(work_score + effects.get("work", 0))
        festival_prep = clamp_stat(festival_prep + effects.get("festival", 0))

        for key, value in effects.get("close", {}).items():
            change_relation(key, value)
        for key, value in effects.get("friction", {}).items():
            change_relation(key, friction_change=value)
        for flag in effects.get("flags", []):
            add_flag(flag)
        clues.update(effects.get("clues", []))
        for item, count in effects.get("items", {}).items():
            inventory[item] = inventory.get(item, 0) + count

    def world_edge_segments():
        segments = []
        visible = visible_node_ids()
        for source, target in world_edges:
            x1 = world_nodes[source]["x"] + 55
            y1 = world_nodes[source]["y"] + 22
            x2 = world_nodes[target]["x"] + 55
            y2 = world_nodes[target]["y"] + 22
            explored = source in visited_nodes and target in visited_nodes
            route_visible = source in visible and target in visible
            if x1 != x2:
                segments.append({
                    "x": min(x1, x2), "y": y1,
                    "w": abs(x2 - x1), "h": 2,
                    "explored": explored, "visible": route_visible,
                })
            if y1 != y2:
                segments.append({
                    "x": x2, "y": min(y1, y2),
                    "w": 2, "h": abs(y2 - y1),
                    "explored": explored, "visible": route_visible,
                })
        return segments


label explore_node(node_id):
    if not can_explore_node(node_id):
        return

    $ first_visit = node_id not in visited_nodes
    $ explore_actions_left -= 1
    if first_visit:
        $ energy = max(0, energy - 1)

    $ current_node = node_id
    $ discovered_nodes.add(node_id)
    $ visited_nodes.add(node_id)
    $ discovered_nodes.update(node_neighbors(node_id))

    $ event_id = choose_random_event(node_id)
    if event_id:
        $ random_event_id = event_id
        $ mark_event_started(event_id)
        $ event = RANDOM_EVENTS[event_id]
        $ play_ambience(event["background"])
        call screen random_event_card(event)
        $ choice = event["choices"][selected_event_choice]
        $ apply_effects(choice["effects"])
        call screen event_result_card(event["title"], choice["result"])
        $ random_event_id = ""
        return

    $ info = world_nodes[node_id]
    $ play_ambience(info["background"])
    call screen location_card(info["name"], info["description"], info["background"])
    return


label random_event:
    $ event = RANDOM_EVENTS[random_event_id]
    $ play_ambience(event["background"])
    call screen random_event_card(event)
    $ choice = event["choices"][selected_event_choice]
    $ apply_effects(choice["effects"])
    call screen event_result_card(event["title"], choice["result"])
    return


label rest_at_home:
    if explore_actions_left <= 0:
        return
    $ explore_actions_left -= 1
    $ energy = min(6, energy + 2)
    $ stress = max(0, stress - 1)
    $ current_node = "apartment"
    $ visited_nodes.add("apartment")
    $ discovered_nodes.update(node_neighbors("apartment"))
    $ play_ambience("bg apartment")
    call screen location_card("回家休息", "你洗了热水澡，把湿衣服挂起来。世界没有等你，但今晚你终于可以先照顾好自己。", "bg apartment")
    return

init python:

    WORLD = {
        "title": "临江市 · 河岸七日",
        "premise": "临江市的老城、商务区与河岸被一条旧有轨电车线路串在一起。每年雨季前的旧书市集，是居民重新拿出闲置物品、修补关系和交换消息的地方。你在这里工作、生活，也在一周里重新学习如何把有限的时间分给自己和他人。",
        "theme": "地图会变化，但人的选择必须有后果。未知意味着可能性，不意味着可以逃避责任。",
        "rules": [
            "公寓、办公室、咖啡店、书店、河岸与雨巷是固定主线锚点，永远不会随机消失。",
            "其他地点每档随机改变位置与连接，但保证全图连通、所有主线锚点可达。",
            "未访问的地点只显示为相邻的未知信号；走访后会揭示名称、连接与本地事件。",
            "随机事件受日期、地点、角色关系、旗帜与互斥组约束，同一档不会强行重复同一事件。",
            "每天最多两次探索行动；移动、调查与回家休息都会消耗行动，调查还会消耗一点体力。",
            "随机事件只改变支线信息、关系与资源，不替代七日主线，也不锁死任何结局。",
        ],
    }

    WEATHER = [
        {"id": "rain", "name": "持续小雨", "note": "雨声盖住脚步，屋檐下却更容易听见真话。", "color": "#7fc7d4"},
        {"id": "drizzle", "name": "细雨将歇", "note": "路面刚亮起来，城市像暂时松了一口气。", "color": "#9fc7d4"},
        {"id": "cloudy", "name": "厚云低压", "note": "天光很平，人的情绪也变得难以隐藏。", "color": "#bdc7d4"},
        {"id": "clear", "name": "雨后初晴", "note": "旧城屋檐滴水，河面把光分成很多片。", "color": "#e8bd82"},
        {"id": "wind", "name": "河风渐强", "note": "帐篷和海报都在动，未说出口的话也是。", "color": "#c7a0e8"},
    ]

    DISTRICT_RUMORS = {
        "old_town": [
            "花店老板说，今年市集有人偷偷把凋谢的花做成了书签。",
            "修理铺的老师傅最近总提到一把修不好的旧伞。",
            "老电影院的售票员开始收集旧票根，说要办一次只有熟客的放映。",
        ],
        "work": [
            "办公楼里流传，周日演示最后会留一页给真正帮忙的人。",
            "有人看见周越把客户延误记录从头重写了一遍。",
            "天台门锁换了新的，物业说“那里应该让人喘口气”。",
        ],
        "residential": [
            "公告栏上的社区书架计划，已经有人开始捐第一批书。",
            "洗衣店老板说，最近有人留下一枚硬币和一张谢谢便签。",
            "公园长椅对面多了一盏小灯，住在附近的人说是为了晚归的人。",
        ],
        "riverside": [
            "摆渡老人说，今年的市集灯串会比去年亮，但别只看灯。",
            "桥洞夜市摊主准备把赊帐本换成电子表，被熟客集体反对。",
            "有人在旧渡口看到一张新地图，东侧通道被仔细标了出来。",
        ],
    }

    DISTRICTS = {
        "old_town": {
            "name": "老城",
            "color": "#e8bd82",
            "description": "狭窄街道、旧店面和互相认识的邻居。消息传得快，秘密留得短。",
        },
        "work": {
            "name": "商务区",
            "color": "#7fc7d4",
            "description": "玻璃办公楼与加班灯光。大家擅长解决问题，却常把休息留到最后。",
        },
        "residential": {
            "name": "居住区",
            "color": "#c7a0e8",
            "description": "公寓、洗衣店、小公园与公告栏。普通生活在这里继续发生。",
        },
        "riverside": {
            "name": "河岸",
            "color": "#d98c9a",
            "description": "渡口、夜市与市集摊位。水面会放大灯光，也会放大没说出口的话。",
        },
    }

    MAP_SLOTS = [
        (50, 40), (260, 40), (470, 40), (680, 40), (890, 40),
        (50, 160), (260, 160), (470, 160), (680, 160), (890, 160),
        (50, 280), (260, 280), (470, 280), (680, 280), (890, 280),
        (50, 400), (260, 400), (470, 400), (680, 400), (890, 400),
    ]

    MAP_NODES = {
        "apartment": {
            "name": "你的公寓", "district": "residential", "background": "bg apartment",
            "slot": 15, "anchor": True,
            "description": "一间能放下疲惫、也不得不面对自己选择的小公寓。",
        },
        "office": {
            "name": "办公楼", "district": "work", "background": "bg office",
            "slot": 4, "anchor": True,
            "description": "周越、项目主管，以及周日必须完成的演示。",
        },
        "cafe": {
            "name": "社区咖啡店", "district": "old_town", "background": "bg cafe",
            "slot": 12, "anchor": True,
            "description": "唐棠的店。吧台灯亮着时，通常还能找到一杯热水和一句真话。",
        },
        "bookstore": {
            "name": "独立书店", "district": "old_town", "background": "bg bookstore",
            "slot": 6, "anchor": True,
            "description": "林乔的书店，也是老城少数还愿意让人慢慢挑书的地方。",
        },
        "riverside": {
            "name": "河岸市集", "district": "riverside", "background": "bg riverside",
            "slot": 19, "anchor": True,
            "description": "周六开场的旧书市集。灯串、帐篷和还没解决的问题都在这里。",
        },
        "street": {
            "name": "雨巷", "district": "old_town", "background": "bg street",
            "slot": 17, "anchor": True,
            "description": "连接老城与河岸的窄巷。雨声会盖住脚步，却盖不住停顿。",
        },
        "flower_shop": {
            "name": "午夜花店", "district": "old_town", "background": "bg street",
            "description": "打烊很晚，店主允许客人自己剪下一小束花。",
        },
        "laundromat": {
            "name": "自助洗衣店", "district": "residential", "background": "bg apartment",
            "description": "滚筒机整夜转动，适合等待，也适合不想被打断地说话。",
        },
        "rooftop": {
            "name": "办公楼天台", "district": "work", "background": "bg office",
            "description": "不属于任何会议室的十分钟。风很大，城市显得很小。",
        },
        "old_cinema": {
            "name": "老电影院", "district": "old_town", "background": "bg street",
            "description": "排片栏还贴着十年前的电影，售票员却记得每一个常客。",
        },
        "ferry": {
            "name": "旧渡口", "district": "riverside", "background": "bg riverside",
            "description": "客运渡轮停运后，仍有人来这里等一班不会来的船。",
        },
        "repair_shop": {
            "name": "修理铺", "district": "old_town", "background": "bg street",
            "description": "老师傅修伞、修钟、修收音机，也不太介意客人只坐一会儿。",
        },
        "night_market": {
            "name": "桥洞夜市", "district": "old_town", "background": "bg cafe",
            "description": "下雨就缩小，晴天就膨胀。摊主们对熟客有自己的记帐方式。",
        },
        "notice_board": {
            "name": "社区公告栏", "district": "residential", "background": "bg street",
            "description": "失物、招租、比赛和告别，都被图钉留在这里。",
        },
        "alley": {
            "name": "晒不到太阳的暗巷", "district": "old_town", "background": "bg street",
            "description": "地图上没有名字，但住在这里的人替它取了一个。",
        },
        "park": {
            "name": "河堤小公园", "district": "residential", "background": "bg riverside",
            "description": "长椅正对水面。傍晚有很多人坐很久，却只是看灯。",
        },
    }

    EVENT_CHAINS = {
        "qiao_bookstall": {"name": "林乔的书摊", "stages": ["qiao_note", "qiao_roof", "qiao_bookstall"]},
        "tang_stall": {"name": "唐棠的咖啡摊", "stages": ["rain_receipt", "tang_recipe", "festival_ledger"]},
        "zhou_demo": {"name": "周越的演示分工", "stages": ["zhou_umbrella", "zhou_call", "zhou_rehearsal"]},
        "xu_exhibition": {"name": "许知夏的小展览", "stages": ["xu_sketch", "xu_poster", "xu_gallery_walk"]},
    }

    RANDOM_EVENTS = {
        "rain_receipt": {
            "title": "雨里的收据",
            "districts": ["old_town"], "locations": ["street", "cafe", "night_market"],
            "min_day": 1, "max_day": 7, "weight": 4, "once": True, "group": "tang_receipt",
            "chain": "tang_stall", "stage": 1,
            "speaker": "tang", "background": "bg street",
            "body": "一张被雨水泡软的收据卡在雨巷排水口。唐棠蹲下去捡，手指在数字上停了很久。\n“赞助商说下周补，其实我知道不会。”她抬头看你，像在等一个不会教育她的人。",
            "choices": [
                {"caption": "陪她把收据摊平，问她还缺哪些数字。", "effects": {"energy": -1, "festival": 1, "close": {"tang": 2}, "flags": ["tang_receipt"]}, "result": "你们没有解决所有账目，但唐棠第一次把完整账本摊在了你面前。"},
                {"caption": "告诉她现在先回去，钱的问题明天再算。", "effects": {"stress": -1, "close": {"tang": 1}, "flags": ["tang_rest_boundary"]}, "result": "她嘴上说你再念就要收费，还是把收据叠好放进了口袋。"},
            ],
        },
        "qiao_note": {
            "title": "书页里的便签",
            "districts": ["old_town"], "locations": ["bookstore", "old_cinema"],
            "min_day": 1, "max_day": 7, "weight": 4, "once": True, "group": "qiao_note",
            "chain": "qiao_bookstall", "stage": 1,
            "speaker": "lin", "background": "bg bookstore",
            "body": "你在书店帮林乔整理旧书，一张便签从书页里滑出来。上面写着：“如果市集失败，就关店。”\n林乔站在梯子上，没有看见。你手里捏着一张不属于你的答案。",
            "choices": [
                {"caption": "把便签放回原处，不替她决定何时坦白。", "effects": {"close": {"lin": 1}, "flags": ["respected_qiao_privacy"]}, "result": "你意识到信任有时不是知道全部，而是不利用自己知道的那一点。"},
                {"caption": "把便签递给她，直接问是不是真的想关店。", "effects": {"stress": 1, "close": {"lin": 1}, "friction": {"lin": 1}, "flags": ["qiao_closing_note"]}, "result": "她沉默了很久，最后说：“谢谢你没有假装没看见。”"},
            ],
        },
        "xu_sketch": {
            "title": "没有签名的速写",
            "districts": ["old_town", "residential"], "locations": ["street", "notice_board", "park"],
            "min_day": 1, "max_day": 7, "weight": 4, "once": True, "group": "xu_sketch",
            "chain": "xu_exhibition", "stage": 1,
            "speaker": "xu", "background": "bg street",
            "body": "公告栏上贴着一张没有签名的速写：雨巷、咖啡店、河岸，还有四个看不清脸的人。\n许知夏从对面跑来，第一反应不是道谢，而是：“是不是很幼稚？”",
            "choices": [
                {"caption": "说你喜欢她把普通街道画得像有记忆。", "effects": {"close": {"xu": 2}, "flags": ["xu_sketch_seen"]}, "result": "她低下头，把速写边缘抚平了一次又一次。"},
                {"caption": "先问她愿不愿意把这张挂到市集。", "effects": {"festival": 1, "close": {"xu": 1}, "friction": {"xu": 1}, "flags": ["xu_pushed_poster"]}, "result": "她犹豫后拒绝了。你点点头，把决定权还给她。"},
            ],
        },
        "zhou_umbrella": {
            "title": "多出来的一把伞",
            "districts": ["work"], "locations": ["office", "rooftop"],
            "min_day": 1, "max_day": 7, "weight": 4, "once": True, "group": "zhou_umbrella",
            "chain": "zhou_demo", "stage": 1,
            "speaker": "zhou", "background": "bg office",
            "body": "周越的桌下多了一把没拆封的伞。他说是客户落下的，却记得伞柄上那道划痕。\n“我小时候也觉得，别人有困难就应该帮忙。后来发现，有些困难是别人自己选的。”",
            "choices": [
                {"caption": "问他这次为什么还是选择帮忙。", "effects": {"close": {"zhou": 2}, "flags": ["zhou_umbrella_talk"]}, "result": "他没有立刻回答，但把伞留在了自己桌下，没有再推给你。"},
                {"caption": "不追问，提醒他早点下班。", "effects": {"stress": -1, "friction": {"zhou": 1}, "flags": ["zhou_space_given"]}, "result": "他说了句“好”，却仍在办公室里坐了很久。"},
            ],
        },
        "office_coffee": {
            "title": "冷掉的咖啡",
            "districts": ["work"], "locations": ["office"],
            "min_day": 2, "max_day": 7, "weight": 3, "once": True, "group": "office_coffee",
            "chain": "zhou_demo", "stage": 2, "requires_events": ["zhou_umbrella"],
            "speaker": "zhou", "background": "bg office",
            "body": "你在会议室找到一杯冷掉的咖啡和周越。他把客户延误记录反扣在桌上，像在等你先问。\n“如果我说不是我的错，你会不会觉得我在推责任？”",
            "choices": [
                {"caption": "说责任要按时间线说清楚，不由你一个人判。", "effects": {"work": 1, "close": {"zhou": 1}, "flags": ["zhou_timeline"]}, "result": "他把记录翻回来，第一次主动写下了每个节点的时间。"},
                {"caption": "让他先休息，别在疲惫时做决定。", "effects": {"stress": -1, "close": {"zhou": 1}, "flags": ["zhou_rest_first"]}, "result": "他靠着椅背闭眼了一会儿。那杯咖啡最后被倒掉了。"},
            ],
        },
        "rooftop_wind": {
            "title": "天台的风",
            "districts": ["work"], "locations": ["rooftop"],
            "min_day": 2, "max_day": 7, "weight": 3, "once": True,
            "speaker": None, "background": "bg office",
            "body": "你推开天台门，风把未关好的方案页吹得哗哗响。城市在脚下亮起，每一扇窗里都有人没回家。\n你突然不确定，自己是想赢，还是只是想被看见。",
            "choices": [
                {"caption": "坐十分钟，不把这段时间变成任务。", "effects": {"energy": 1, "stress": -1, "flags": ["rooftop_rest"]}, "result": "你没有想出答案，但呼吸慢慢和风保持了同一个节奏。"},
                {"caption": "把城市灯光记下来，作为演示的视觉参考。", "effects": {"work": 1, "stress": 1, "flags": ["rooftop_reference"]}, "result": "你拍下灯光，也把“不能被浪费”的焦虑一起带了回去。"},
            ],
        },
        "laundry_change": {
            "title": "洗衣店里的零钱",
            "districts": ["residential"], "locations": ["laundromat"],
            "min_day": 1, "max_day": 7, "weight": 3, "once": True,
            "speaker": None, "background": "bg apartment",
            "body": "一台滚筒机卡在最后一分钟。旁边座位上有几枚硬币和一张写着“谢谢”的便签。\n你自己的零钱只够再洗一次，或者买一顿像样的晚饭。",
            "choices": [
                {"caption": "留下硬币，帮下一位陌生人。", "effects": {"stress": -1, "flags": ["laundry_kindness"]}, "result": "便签背面多了一行小字：“今天也有人替我省了一个麻烦。”"},
                {"caption": "拿回硬币，把自己的衣服烘干。", "effects": {"energy": 1, "flags": ["laundry_self_care"]}, "result": "你抱着干净衣服回家，觉得照顾自己也不一定需要理由。"},
            ],
        },
        "flower_card": {
            "title": "没有收件人的花束",
            "districts": ["old_town"], "locations": ["flower_shop"],
            "min_day": 1, "max_day": 7, "weight": 3, "once": True,
            "speaker": None, "background": "bg street",
            "body": "花店门口放着一小束用旧报纸包好的花，卡片只写了“给今天还愿意出门的人”。\n你可以拿走，也可以留下。店主的灯在雨里像一小块不会熄灭的窗。",
            "choices": [
                {"caption": "带走花，晚上放在自己桌上。", "effects": {"stress": -1, "flags": ["flower_for_self"]}, "result": "你没有把花送给任何人。那一刻你只想先对自己好一点。"},
                {"caption": "留下钱，把花继续留给下一个人。", "effects": {"festival": 1, "flags": ["flower_passed_on"]}, "result": "十分钟后，一个浑身湿透的快递员停在了花店门口。"},
            ],
        },
        "old_cinema": {
            "title": "十年前的放映机",
            "districts": ["old_town"], "locations": ["old_cinema"],
            "min_day": 2, "max_day": 7, "weight": 3, "once": True,
            "speaker": None, "background": "bg street",
            "body": "老电影院正在试放一部修复片。售票员说不用买票，只要帮忙把门口的旧海报扶正。\n海报上的主角已经过气，影院里的灯却让你想起很久以前的暑假。",
            "choices": [
                {"caption": "留下看电影，允许自己浪费两小时。", "effects": {"energy": 1, "stress": -1, "flags": ["cinema_rest"]}, "result": "你在黑暗里笑出声。那两个小时没有提高任何数值，却真实地属于你。"},
                {"caption": "扶好海报后离开，把时间留给工作。", "effects": {"work": 1, "stress": 1, "flags": ["cinema_work"]}, "result": "你走出影院时，里面正好响起笑声。你犹豫了一秒，还是没有回头。"},
            ],
        },
        "ferry_signal": {
            "title": "不会靠岸的灯",
            "districts": ["riverside"], "locations": ["ferry", "riverside"],
            "min_day": 3, "max_day": 7, "weight": 3, "once": True,
            "speaker": None, "background": "bg riverside",
            "body": "旧渡口的信号灯每隔十秒闪一次。客运停运后，仍有人来这里等船。\n一个老人说：“不是为了过去，是想给想念找个地方坐。”",
            "choices": [
                {"caption": "在长椅上坐一会儿，不急着离开。", "effects": {"stress": -1, "flags": ["ferry_sat"]}, "result": "水声把你的思绪冲得很慢。你没有想起具体的人，只觉得想念本身并不丢脸。"},
                {"caption": "问老人市集最初是谁办起来的。", "effects": {"festival": 1, "clues": ["市集最初由渡口工人发起"], "flags": ["ferry_history"]}, "result": "老人讲了很久。你记下一条可以讲给大家听的市集旧事。"},
            ],
        },
        "night_market": {
            "title": "夜市摊主的记帐本",
            "districts": ["old_town"], "locations": ["night_market"],
            "min_day": 2, "max_day": 7, "weight": 3, "once": True,
            "speaker": None, "background": "bg cafe",
            "body": "夜市摊主记得每个熟客的口味，却把赊帐写在一张油腻的纸上。有人吃完想跑，被他淡淡叫住。\n“我不是缺这点钱，我是想让愿意回来的人还有地方回来。”",
            "choices": [
                {"caption": "帮他重新整理一份清楚的记帐表。", "effects": {"festival": 1, "stress": 1, "flags": ["night_ledger"]}, "result": "摊主请你吃了一碗热汤。你把公式写在他那张纸上，像给混乱找到了边框。"},
                {"caption": "买一份吃的，让他赶紧收工。", "effects": {"energy": 1, "stress": -1, "flags": ["night_rest"]}, "result": "他笑着说今天终于有人不把他当成永动机。"},
            ],
        },
        "notice_board": {
            "title": "公告栏上的告别",
            "districts": ["residential"], "locations": ["notice_board"],
            "min_day": 1, "max_day": 7, "weight": 3, "once": True,
            "speaker": None, "background": "bg street",
            "body": "公告栏上有一张手写告别：“我要搬走了，书架送给楼下喜欢读书的人。”\n下面已经有人回复：“书别淋雨，我会来拿。”你忽然觉得，告别也可以有回声。",
            "choices": [
                {"caption": "留下自己的联系方式，表示可以帮忙搬书。", "effects": {"energy": -1, "stress": -1, "clues": ["社区书架计划"], "flags": ["community_shelf"]}, "result": "你替一个从未谋面的人留了下午。城市因此小了一点。"},
                {"caption": "拍下公告，提醒自己别让重要的事拖太久。", "effects": {"flags": ["no_delay_note"]}, "result": "你把手机收起来，决定今晚就给一个该回的人回消息。"},
            ],
        },
        "alley_cat": {
            "title": "暗巷里的猫",
            "districts": ["old_town"], "locations": ["alley", "street"],
            "min_day": 1, "max_day": 7, "weight": 3, "once": True,
            "speaker": None, "background": "bg street",
            "body": "一只猫从暗巷里跟了你半条街。它不怕人，也不让人靠近，只在每个路口等你。\n你手里有一包没拆封的饼干，配料表上写着“不宜喂食”。",
            "choices": [
                {"caption": "蹲下来陪它一会儿，但不喂不该喂的东西。", "effects": {"stress": -1, "flags": ["cat_respect"]}, "result": "猫在距离你三步远的地方坐下。你们共享了一段不需要负责到底的安静。"},
                {"caption": "去旁边便利店买一份真正适合猫的吃的。", "effects": {"energy": -1, "stress": -1, "flags": ["cat_fed"]}, "result": "猫吃完就走了。你没有追，觉得被陪伴过已经足够。"},
            ],
        },
        "park_bench": {
            "title": "长椅上的两个人",
            "districts": ["residential", "riverside"], "locations": ["park", "riverside"],
            "min_day": 2, "max_day": 7, "weight": 3, "once": True,
            "speaker": None, "background": "bg riverside",
            "body": "长椅上坐着两个刚下班的年轻人。他们没说话，只是把一袋炸鸡分着吃。\n你突然怀疑，自己是不是把“好好相处”想得过于复杂。",
            "choices": [
                {"caption": "在附近坐下，听一会儿水声。", "effects": {"stress": -1, "flags": ["park_pause"]}, "result": "那两个人分了你一块炸鸡。你们谁也没问对方的名字。"},
                {"caption": "记下这种不刻意的相处方式。", "effects": {"close": {"lin": 1}, "clues": ["关系不需要每时每刻都说话"], "flags": ["park_insight"]}, "result": "你想起林乔。也许下次见面，不必急着填满所有沉默。"},
            ],
        },
        "repair_shop": {
            "title": "修不好的旧伞",
            "districts": ["old_town"], "locations": ["repair_shop"],
            "min_day": 1, "max_day": 7, "weight": 3, "once": True,
            "speaker": None, "background": "bg street",
            "body": "你的伞骨架歪了。老师傅检查后说能修，但至少明天才能取。\n“有时不是东西坏了，是你一直拖着没让它休息。”他指了指门口那排等人来取的旧物。",
            "choices": [
                {"caption": "先把伞留下，问附近有没有能借的伞。", "effects": {"energy": -1, "flags": ["umbrella_repair"]}, "result": "老师傅借你一把旧伞。伞面上有一块补丁，却比新的更不漏雨。"},
                {"caption": "不修了，买把新的，和旧习惯一起换掉。", "effects": {"stress": -1, "flags": ["umbrella_new"]}, "result": "你走出店门时，雨还是很大，但手里是一把属于自己的新伞。"},
            ],
        },
        "qiao_roof": {
            "title": "她没想到你会来",
            "districts": ["work", "residential"], "locations": ["rooftop", "park"],
            "min_day": 3, "max_day": 7, "weight": 3, "once": True, "group": "qiao_roof",
            "chain": "qiao_bookstall", "stage": 2, "requires_events": ["qiao_note"],
            "min_closeness": {"lin": 2},
            "speaker": "lin", "background": "bg riverside",
            "body": "林乔坐在河堤公园的长椅上，身边放着一袋没来得及拆的书。她看见你，先是笑，随后又低下头。\n“我今天不想当书店老板，也不想当任何人的麻烦。”",
            "choices": [
                {"caption": "坐下来，说今天你也可以不当靠谱的人。", "effects": {"close": {"lin": 2}, "stress": -1, "flags": ["qiao_roof_promise"]}, "result": "她靠过来一点，没有靠在你肩上。你们只是并肩看灯，已经足够。"},
                {"caption": "问她需不需要帮忙，但尊重她答案。", "effects": {"close": {"lin": 1}, "flags": ["qiao_asked_needs"]}, "result": "她说想先一个人坐十分钟。你真的给了她十分钟。"},
            ],
        },
        "tang_recipe": {
            "title": "一张旧配方",
            "districts": ["old_town"], "locations": ["cafe", "night_market"],
            "min_day": 2, "max_day": 7, "weight": 3, "once": True, "group": "tang_recipe",
            "chain": "tang_stall", "stage": 2, "requires_events": ["rain_receipt"],
            "speaker": "tang", "background": "bg cafe",
            "body": "唐棠在整理母亲留下的配方本，里面夹着咖啡店第一年的账目。\n“我妈当年也不赚钱。她总觉得，只要灯还亮着，就有人会进来。”",
            "choices": [
                {"caption": "说你想帮她把这周撑过去，不替她决定未来。", "effects": {"festival": 1, "close": {"tang": 2}, "flags": ["tang_recipe_support"]}, "result": "她把配方本推给你，像交出一张还不需要兑现的信任。"},
                {"caption": "提醒她也要给咖啡店留一条退路。", "effects": {"work": 1, "friction": {"tang": 1}, "flags": ["tang_exit_plan"]}, "result": "她说你总在关键时刻扫兴，却还是把那条退路记进了账本。"},
            ],
        },
        "zhou_call": {
            "title": "没有接到的电话",
            "districts": ["work"], "locations": ["office"],
            "min_day": 3, "max_day": 7, "weight": 3, "once": True, "group": "zhou_call",
            "chain": "zhou_demo", "stage": 2, "requires_any_flags": ["zhou_umbrella_talk", "zhou_space_given"],
            "speaker": "zhou", "background": "bg office",
            "body": "周越的手机在桌上震动。屏幕上是“妈”。他看了一眼，按掉，继续改方案。\n“每次都说下次。其实我知道，她不是要解决方案，她只是想听我说两句。”",
            "choices": [
                {"caption": "让他去打给电话，工作这边先帮他盯十分钟。", "effects": {"energy": -1, "close": {"zhou": 2}, "flags": ["zhou_called_mom"]}, "result": "他回来的时候眼睛有点红，只说了一句：“谢谢。不是替我今天的工作，是替那十分钟。”"},
                {"caption": "不插手，把手机往他那边推了推。", "effects": {"friction": {"zhou": 1}, "flags": ["zhou_call_space"]}, "result": "他还是没接。电话安静下去，像一块终于没人再看的石头。"},
            ],
        },
        "xu_poster": {
            "title": "海报上的空白",
            "districts": ["old_town", "riverside"], "locations": ["bookstore", "riverside", "notice_board"],
            "min_day": 4, "max_day": 7, "weight": 4, "once": True, "group": "xu_poster",
            "chain": "xu_exhibition", "stage": 2, "requires_events": ["xu_sketch"],
            "speaker": "xu", "background": "bg riverside",
            "body": "市集海报的签名栏空着。许知夏把笔递给你，像这样就能把她的犹豫也递出去。\n“如果我现在写，会不会显得太想被看见？”",
            "choices": [
                {"caption": "说想被看见不是错，她可以决定写到什么程度。", "effects": {"close": {"xu": 2}, "festival": 1, "flags": ["xu_signed_poster"]}, "result": "她写下名字，笔尖停了一下，然后又把最后一笔拉长。"},
                {"caption": "把空白留给她，告诉她不来也可以。", "effects": {"stress": -1, "close": {"xu": 1}, "flags": ["xu_poster_space"]}, "result": "她没有签名字，却第一次主动问：“挂在这里，会不会挡路？”"},
            ],
        },
        "festival_ledger": {
            "title": "河岸的最后一笔账",
            "districts": ["riverside"], "locations": ["riverside", "ferry"],
            "min_day": 6, "max_day": 7, "weight": 4, "once": True, "group": "festival_ledger",
            "chain": "tang_stall", "stage": 3, "requires_any_flags": ["tang_receipt", "tang_rest_boundary"],
            "min_festival": 1,
            "speaker": "tang", "background": "bg riverside",
            "body": "唐棠把最后一箱硬币搬上摊位，发现账面和现金对不上。她蹲在灯箱后面算了三遍，手开始抖。\n“我不是怕少钱。我是怕大家觉得，我连这点事都做不好。”",
            "choices": [
                {"caption": "陪她把每一笔重新核一遍，不催她。", "effects": {"energy": -1, "festival": 2, "close": {"tang": 2}, "flags": ["festival_ledger_fixed"]}, "result": "误差来自一笔重复记录。唐棠笑出声，笑着笑着又红了眼。"},
                {"caption": "让她先吃点东西，账目由你来收尾。", "effects": {"energy": -1, "stress": -1, "festival": 1, "close": {"tang": 1}, "flags": ["festival_ledger_shared"]}, "result": "你们把工作分成两半。她终于承认，一个人算的不是账，是所有人的期待。"},
            ],
        },
        "qiao_bookstall": {
            "title": "她把书店搬到了河边",
            "districts": ["riverside", "old_town"], "locations": ["riverside", "bookstore"],
            "min_day": 5, "max_day": 7, "weight": 5, "once": True, "group": "qiao_bookstall",
            "chain": "qiao_bookstall", "stage": 3, "requires_events": ["qiao_roof"],
            "min_closeness": {"lin": 3},
            "speaker": "lin", "background": "bg riverside",
            "body": "林乔真的把书店最里面的桌子搬到了市集摊位旁。她没有挂招牌，只摆了一盏台灯和一块“随便坐”的纸板。\n“我以前觉得，把店照顾好就不能出错。现在我想试试，把门打开，让不知道会发生什么的人进来。”",
            "choices": [
                {"caption": "帮她把灯串挂好，但让她自己决定写什么介绍。", "effects": {"festival": 2, "close": {"lin": 2}, "clues": ["林乔愿意让书店成为流动的公共空间"], "flags": ["qiao_open_bookstall"]}, "result": "她写下：“这里卖书，也借地方给人躲雨。”你突然觉得，这句话比任何广告都像她。"},
                {"caption": "问她需不需要一起盘点，或者只是来坐一会儿。", "effects": {"stress": -1, "close": {"lin": 1}, "flags": ["qiao_bookstall_needs"]}, "result": "她说今晚只想坐一会儿。你在她旁边拆开一盒新书，谁也没有急着把沉默填满。"},
            ],
        },
        "zhou_rehearsal": {
            "title": "没有观众的彩排",
            "districts": ["work", "riverside"], "locations": ["office", "rooftop", "riverside"],
            "min_day": 5, "max_day": 7, "weight": 5, "once": True, "group": "zhou_rehearsal",
            "chain": "zhou_demo", "stage": 3,
            "requires_any_flags": ["zhou_called_mom", "zhou_call_space", "zhou_timeline", "zhou_rest_first"],
            "speaker": "zhou", "background": "bg office",
            "body": "周越把演示稿投在空会议室里，第一页只有一句话：“这是我们一起完成的。”\n他站在屏幕前，忽然不敢翻下一页。“我以前总觉得，承认别人帮忙就像承认我不够强。”",
            "choices": [
                {"caption": "坐在第一排，只在他卡住时递上时间线。", "effects": {"work": 2, "close": {"zhou": 2}, "flags": ["zhou_shared_credit"]}, "result": "他把你的名字写在合作栏，又把唐棠的咖啡摊、林乔的书摊和许知夏的海报都放进了案例。"},
                {"caption": "让他把同样的话对团队再说一遍，不替他排练。", "effects": {"energy": -1, "close": {"zhou": 1}, "flags": ["zhou_team_voice"]}, "result": "他有点紧张，却还是说完了。你意识到，信任不是替别人勇敢，而是不抢走他们勇敢的机会。"},
            ],
        },
        "xu_gallery_walk": {
            "title": "只挂今晚的画",
            "districts": ["riverside", "old_town"], "locations": ["riverside", "bookstore", "street"],
            "min_day": 5, "max_day": 7, "weight": 5, "once": True, "group": "xu_gallery_walk",
            "chain": "xu_exhibition", "stage": 3, "requires_events": ["xu_poster"],
            "requires_any_flags": ["xu_signed_poster", "xu_poster_space"],
            "speaker": "xu", "background": "bg riverside",
            "body": "许知夏用绳子、夹子和两盏临时灯，在河岸围出了一条只存在今晚的小画廊。她没有剪彩，也没有邀请名单。\n“我可以让他们看，但我不用把自己整个人也交出去。”",
            "choices": [
                {"caption": "第一个走到画前，认真看她想让你看的部分。", "effects": {"stress": -1, "close": {"xu": 2}, "festival": 1, "flags": ["xu_gallery_seen"]}, "result": "她站在你身后，小声讲每一张画的故事。你发现，被看见不等于被解剖。"},
                {"caption": "帮她维持距离，不让围观的人挤得太近。", "effects": {"energy": -1, "close": {"xu": 1}, "flags": ["xu_gallery_boundary"]}, "result": "有人想让她讲讲创作过程，她摇了摇头。你替她把“今晚不想说”说了出来。"},
            ],
        },
        "festival_lights": {
            "title": "先亮起来的灯",
            "districts": ["riverside"], "locations": ["riverside", "ferry"],
            "min_day": 4, "max_day": 7, "weight": 4, "once": True, "group": "festival_lights",
            "speaker": None, "background": "bg riverside",
            "body": "市集的主电路还没接好，摊主们把各自的灯串先挂了起来。河岸一段一段亮起来，像有人慢慢把夜晚缝好。\n你手里有一卷绝缘胶带，也知道哪里还缺一只插座。",
            "choices": [
                {"caption": "帮大家把灯串固定好，留下一条安全的走线。", "effects": {"energy": -1, "festival": 2, "clues": ["市集灯串需要独立回路"], "flags": ["festival_lights_fixed"]}, "result": "第一盏灯亮时，几个摊主同时鼓掌。你假装只是在找下一卷胶带。"},
                {"caption": "先记下缺口，交给负责电路的人，不冒险动手。", "effects": {"festival": 1, "clues": ["市集电路负责人是老秦"], "flags": ["festival_lights_reported"]}, "result": "你找到老秦，他夸你懂规矩。专业不是逞强，是知道什么时候该交给谁。"},
            ],
        },
        "festival_route": {
            "title": "摊位之间的一条路",
            "districts": ["old_town", "riverside"], "locations": ["street", "riverside", "notice_board"],
            "min_day": 5, "max_day": 7, "weight": 4, "once": True, "group": "festival_route",
            "speaker": None, "background": "bg street",
            "body": "两排摊位把路挤得太窄，轮椅、婴儿车和挑着书箱的人都过不去。摊主们各退半步，问题还在。\n公告栏上还留着市集旧地图，上面的箭头已经褪色。",
            "choices": [
                {"caption": "重新标一条无障碍路线，并挨个和摊主确认。", "effects": {"energy": -1, "festival": 2, "clues": ["市集东侧通道可直达河岸"], "flags": ["festival_route_clear"]}, "result": "你走了三遍，直到一个坐轮椅的孩子能顺利从入口走到河边。"},
                {"caption": "把旧地图和问题一起贴到公告栏，请大家一起调整。", "effects": {"festival": 1, "stress": 1, "flags": ["festival_route_shared"]}, "result": "争吵比你想的多，但最后每个人都知道自己该往哪里挪一步。"},
            ],
        },
        "festival_volunteers": {
            "title": "谁来搬第一箱书",
            "districts": ["riverside", "residential"], "locations": ["riverside", "notice_board", "park"],
            "min_day": 5, "max_day": 7, "weight": 4, "once": True, "group": "festival_volunteers",
            "min_festival": 1,
            "speaker": None, "background": "bg riverside",
            "body": "第一箱旧书放在路边，没人确定该由谁搬到摊位上。有人怕弄坏别人的书，有人觉得自己力气不够，有人只是站得很远。\n市集开始前四十分钟，钟声响了。",
            "choices": [
                {"caption": "把任务拆成搬箱、编号、登记三份，让大家自己选。", "effects": {"energy": -1, "festival": 2, "close": {"lin": 1, "tang": 1}, "flags": ["festival_team_formed"]}, "result": "箱子很快搬完。你发现很多人不是不愿意帮忙，只是不知道怎样帮才不算越界。"},
                {"caption": "自己先搬第一箱，用行动邀请而不是催促。", "effects": {"energy": -1, "festival": 1, "stress": 1, "flags": ["festival_first_box"]}, "result": "第二个人在你经过时接过箱子，然后是第三个。你没有喊口号，队伍却慢慢接了起来。"},
            ],
        },
        "city_rain": {
            "title": "雨突然大了起来",
            "districts": ["old_town", "work", "residential", "riverside"],
            "min_day": 1, "max_day": 7, "weight": 1, "once": False,
            "speaker": None, "background": "bg street",
            "body": "雨突然大了起来。路人跑向屋檐，店铺把门口的招牌收回去。你站在一段不属于任何人的雨里，等它小一点。",
            "choices": [
                {"caption": "找个屋檐避雨，顺便让自己缓一缓。", "effects": {"stress": -1}, "result": "雨没有马上停，但你已经不再急着跟它较劲。"},
                {"caption": "冒雨继续走，把湿透当成今天的代价。", "effects": {"work": 1, "stress": 1}, "result": "你到了想去的地方，也把一部分疲惫带给了明天的自己。"},
            ],
        },
        "city_light": {
            "title": "还亮着的窗",
            "districts": ["old_town", "work", "residential", "riverside"],
            "min_day": 1, "max_day": 7, "weight": 1, "once": False,
            "speaker": None, "background": "bg apartment",
            "body": "你经过一栋楼，很多窗已经黑了，只有几盏灯还亮着。你不知道里面的人为什么没睡，却觉得这座城市没有那么孤单。",
            "choices": [
                {"caption": "拍下灯光，留作今天的纪念。", "effects": {"stress": -1, "clues": ["雨夜里还亮着的灯"]}, "result": "照片很普通，你却决定不删。"},
                {"caption": "加快脚步，回屋里继续做事。", "effects": {"work": 1}, "result": "你把那张照片留在了手机最底层，像留着一个暂时不打开的抽屉。"},
            ],
        },
        "city_sound": {
            "title": "街角的声音",
            "districts": ["old_town", "work", "residential", "riverside"],
            "min_day": 1, "max_day": 7, "weight": 1, "once": False,
            "speaker": None, "background": "bg street",
            "body": "街角有人练琴，隔壁店在放锅，远处还有收摊的小推车。这些声音没有排练，却组成了今晚的背景。",
            "choices": [
                {"caption": "停下来听完这一小段。", "effects": {"stress": -1}, "result": "琴声结束了。没有人鼓掌，你也没有。你们只是共同完成了一件事。"},
                {"caption": "戴着耳机走过。", "effects": {"energy": 1}, "result": "你把世界调成了静音，也把一部分安静带回了家。"},
            ],
        },
        "city_rest": {
            "title": "可以坐一会儿的地方",
            "districts": ["old_town", "work", "residential", "riverside"],
            "min_day": 1, "max_day": 7, "weight": 1, "once": False,
            "speaker": None, "background": "bg riverside",
            "body": "你找到一个能坐的地方。膝盖、肩膀和心里某个地方同时松下来。休息不是奖励，是身体发出的普通通知。",
            "choices": [
                {"caption": "坐五分钟，什么也不做。", "effects": {"energy": 1, "stress": -1}, "result": "五分钟比想象中长，也比想象中短。你站起来时，世界没有塌。"},
                {"caption": "趁现在把待办事项想完。", "effects": {"work": 1, "stress": 1}, "result": "待办事项没有变少，但你的脑子终于不再同时转十个圈。"},
            ],
        },
    }

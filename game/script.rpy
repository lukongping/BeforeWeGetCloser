default age_gate_passed = False

default day = 1
default period = "傍晚"
default energy = 3
default stress = 1
default work_score = 1
default festival_prep = 0
default closeness = {}
default friction = {}
default flags = []
default promises = {}
default final_route = ""
default ending_key = ""
default ending_title = ""
default ending_body = ""
default run_initialized = False

default persistent.age_confirmed = False
default persistent.unlocked_endings = set()
default persistent.unlocked_scenes = set()


init python:

    def reset_run_state(seed=None):
        global day, period, energy, stress, work_score, festival_prep
        global closeness, friction, flags, promises, final_route
        global ending_key, ending_title, ending_body, run_initialized

        day = 1
        period = "傍晚"
        energy = 3
        stress = 1
        work_score = 1
        festival_prep = 0
        closeness = {key: 0 for key in CHARACTERS}
        friction = {key: 0 for key in CHARACTERS}
        flags = []
        promises = {}
        final_route = ""
        ending_key = ""
        ending_title = ""
        ending_body = ""
        run_initialized = False
        reset_world_state(seed)

    def change_relation(key, close=0, friction_change=0):
        closeness[key] = max(0, min(10, closeness.get(key, 0) + close))
        friction[key] = max(0, min(10, friction.get(key, 0) + friction_change))

    def add_flag(flag):
        if flag not in flags:
            flags.append(flag)

    def relation_mood(key):
        close_value = closeness.get(key, 0)
        friction_value = friction.get(key, 0)
        if friction_value >= 5:
            return "有未说开的冲突"
        clue_moods = {
            "lin": ["社区书架计划", "林乔愿意让书店成为流动的公共空间"],
            "tang": ["市集最初由渡口工人发起"],
            "zhou": ["市集东侧通道可直达河岸"],
            "xu": ["关系不需要每时每刻都说话"],
        }
        if close_value >= 1 and any(clue in clues for clue in clue_moods.get(key, [])):
            return "愿意与你分享真实计划"
        if close_value >= 7:
            return "彼此信任"
        if close_value >= 4:
            return "逐渐熟悉"
        if close_value >= 1:
            return "愿意继续了解"
        return "还在观察"

    def select_ending_key(route):
        if route == "solo":
            return "solo"
        if route == "work":
            return "festival" if festival_prep >= 4 else "work"
        if route == "friends":
            return "festival" if festival_prep >= 5 else "friends"
        if route == "lin":
            if closeness["lin"] >= 5 and friction["lin"] <= 4:
                return "close"
            if closeness["lin"] >= 3:
                return "slow"
            if friction["lin"] >= 5:
                return "space"
            return "apart"
        if route == "tang":
            return "tang" if closeness["tang"] >= 4 else "apart"
        if route == "zhou":
            return "zhou" if closeness["zhou"] >= 4 and friction["zhou"] <= 4 else "apart"
        if route == "xu":
            return "xu" if closeness["xu"] >= 3 else "friends"
        return "solo"

    def clue_ending_echo():
        paragraphs = []
        if ending_key in ("close", "slow", "space", "apart") and "社区书架计划" in clues:
            paragraphs.append("后来，你们一起把公告栏上的社区书架计划落在了实地。林乔说，她最喜欢的不是书店多了一张桌子，而是你记得她曾经随口提过想要一个能流动的角落。")
        if ending_key in ("festival", "work", "friends") and "市集最初由渡口工人发起" in clues:
            paragraphs.append("下一次市集，你在入口加了一块旧照片墙。渡口老人来讲故事时，唐棠给每个人倒了一杯热饮。城市的历史不再只是背景，而成了大家愿意继续讲下去的事。")
        if ending_key == "tang" and "tang_receipt" in flags:
            paragraphs.append("唐棠把那张被雨泡软的收据装进了新账本。她说它不再是一笔难堪的缺口，而是你们第一次没有假装一切正常的证据。")
        if ending_key == "zhou" and "zhou_shared_credit" in flags:
            paragraphs.append("演示最后一页保留着团队名单。周越没有再把自己的部分藏在“临时帮忙”后面，你也没有再用一句“我应该的”抹掉自己的付出。")
        if ending_key == "xu" and "xu_gallery_seen" in flags:
            paragraphs.append("许知夏的小画廊只办了一晚，却收到了三份正式展览邀请。她第一次没有先问“会不会太麻烦”，而是说：“我想先看看他们准备得有多认真。”")
        if ending_key == "solo" and clues:
            paragraphs.append("你把这些天发现的线索整理成一本小册子：市集的旧事、社区的书架、河岸的灯。你没有立刻给任何人答案，但终于知道，自己的生活也可以从这些真实的连接开始。")
        return "\n\n".join(paragraphs)


define q = Character("林乔", color="#e8bd82", image="q")
define tt = Character("唐棠", color="#d98c9a", image="tt")
define zy = Character("周越", color="#7fc7d4", image="zy")
define xzx = Character("许知夏", color="#c7a0e8", image="xzx")
define me = Character("你", color="#f4f0e8")
define n = Character("", color="#c2ccd8")

image bg apartment = "images/bg_apartment.png"
image bg cafe = "images/bg_cafe.png"
image bg street = "images/bg_street.png"
image bg office = "images/bg_office.png"
image bg bookstore = "images/bg_bookstore.png"
image bg riverside = "images/bg_riverside.png"

image q neutral = "images/lin_qiao.png"
image tt neutral = "images/tang_tang.png"
image zy neutral = "images/zhou_yue.png"
image xzx neutral = "images/xu_zhixia.png"

transform right_sprite:
    xalign 1.0
    yalign 1.0
    zoom 0.62

transform left_sprite:
    xalign 0.0
    yalign 1.0
    zoom 0.62


label start:
    $ start_game_audio()
    if not persistent.age_confirmed:
        $ age_gate_passed = False
        call screen age_gate
        if not age_gate_passed:
            return
        $ persistent.age_confirmed = True

    call screen content_notice
    $ reset_run_state()
    $ run_initialized = True
    show screen hud
    jump chapter_one


label relationship_status:
    call screen relationship_status
    return


label chapter_one:
    if not run_initialized:
        $ reset_run_state()
        show screen hud
    $ run_initialized = True
    $ explore_actions_left = 2
    $ day = 1
    $ period = "傍晚"
    scene bg street with fade
    $ play_ambience("bg street")
    $ persistent.unlocked_scenes.add("street")
    "周一，19:24。雨从傍晚一直下到现在。"
    "写字楼的灯一层层熄灭，只有你还坐在工位上，盯着屏幕上那份周日就要交的方案。"
    "手机在桌角震了一下。"
    call screen phone_message("林乔", "今晚七点，还是老地方？我留了靠窗的位置。")
    "林乔。二十八岁，街角独立书店的主理人，也是你最近越来越在意的人。"
    "你们约好今天吃晚饭。现在只剩三十六分钟。"
    "与此同时，工作群里弹出一条消息：河岸旧书市集周六开场，团队需要有人负责视觉方案。"

    menu:
        "关掉电脑，现在过去。":
            $ energy -= 1
            $ stress += 1
            $ work_score += 1
            $ change_relation("lin", 2)
            $ add_flag("kept_dinner")
            "你把电脑合上，第一次没有因为“再改一点”推迟私人约定。"
            jump day_one_evening

        "告诉她今天太累，改天再约。":
            $ energy += 1
            $ stress -= 1
            $ change_relation("lin", friction_change=1)
            $ add_flag("missed_dinner")
            me "对不起，今天状态不太好。我们改天，我会提前告诉你。"
            call screen phone_message("林乔", "好。那你先休息，我们改天。")
            "你盯着那个“好”字看了很久。它没有责怪你，却让你更难受。"
            jump day_one_end

        "假装没看见，先回家休息。":
            $ energy += 1
            $ change_relation("lin", friction_change=2)
            $ add_flag("ignored_dinner")
            "你没有回复。回到家，手机屏幕亮了又暗下去。"
            call screen phone_message("林乔", "你到家了吗？")
            "你打出“到了”，又删掉。最后只回了一个字。"
            me "到。"
            jump day_one_end

    label day_one_evening:
        scene bg cafe with fade
        $ play_ambience("bg cafe")
        $ persistent.unlocked_scenes.add("cafe")
        show q neutral at right_sprite with dissolve
        show tt neutral at left_sprite with dissolve
        "你推开咖啡店的门时，林乔正把第二杯热茶推到你面前。唐棠在吧台后面擦杯子，抬头冲你晃了晃手。"
        q "你看起来像刚刚从水里捞出来。"
        me "方案差一点就完了。"
        tt "在你们这里，“差一点”是不是一种固定计量单位？"
        "唐棠把一盘饼干放在桌上。你们聊了工作、糟糕的房东、上周那只总来偷面包的猫。"
        q "周六的市集，我本来想找唐棠一起摆摊。但她今天收到了赞助商退出的消息。"
        tt "只是少了一笔钱，天还没塌。"
        "她说得轻快，手指却一直摩挲着杯沿。"

        menu:
            "答应周六来帮忙，但先说清自己的时间。":
                $ change_relation("tang", 1)
                $ festival_prep += 1
                $ add_flag("promised_festival")
                $ promises["festival"] = "周六下午到晚上"
                me "我可以周六下午到晚上来。但我不能保证整周都在，我们先分清楚。"
                tt "可以。你愿意把边界说在前面，我反而放心。"
                q "那我也一样。我们说好的事，就不要临时消失。"
                jump day_one_end

            "先问林乔，她希望你怎么做。":
                $ change_relation("lin", 1)
                me "你希望我站在你这边，还是先别替你做决定？"
                q "先听我说完。书店最近也不好过，我不想把焦虑变成你的任务。"
                "你点点头。你们没有急着给彼此派角色。"
                jump day_one_end

            "承认这周已经很满，不轻易承诺。":
                $ energy += 1
                $ stress -= 1
                $ change_relation("tang", 1)
                me "我这周已经很满了。我不想随口答应，又让你们失望。"
                tt "诚实比热心更重要。你先活过这周。"
                jump day_one_end

    label day_one_end:
        scene bg apartment with dissolve
        $ play_ambience("bg apartment")
        "回到家，你把湿外套挂在门后。窗外的雨没有停，但屋里终于安静下来。"
        "手机上，四个人的对话框并排亮着。每一段关系都像一扇门，而你不可能整周都把每扇门推开。"
        "明天还有一天。你需要决定，有限的精力要花在哪里。"
        jump chapter_two


label chapter_two:
    if not run_initialized:
        $ reset_run_state()
        show screen hud
    $ run_initialized = True
    $ explore_actions_left = 2
    $ day = 2
    $ period = "下午"
    scene bg office with fade
    $ play_ambience("bg office")
    $ persistent.unlocked_scenes.add("office")
    show zy neutral at right_sprite with dissolve
    "周二，15:10。周越把一份客户拜访记录放在你桌上，神色不太自然。"
    zy "下午那场拜访，你能不能替我去？我只需要两个小时。"
    me "你自己的方案呢？"
    zy "我会补完。但客户那边临时改了时间，我走不开。"
    "你知道他不是不会拒绝的人。至少，以前不是。"

    menu:
        "帮他顶上，但要求晚上准时交接。":
            $ energy -= 1
            $ stress += 1
            $ work_score += 2
            $ change_relation("zhou", 2)
            $ add_flag("covered_zhou")
            me "我去。但晚上七点前，你要把你的部分交接给我。"
            zy "七点。谢谢。"
            jump tuesday_evening

        "先完成自己的部分，不接额外任务。":
            $ energy -= 1
            $ work_score += 1
            $ change_relation("zhou", friction_change=1)
            me "我今天必须先把自己的方案收尾。拜访你另找人吧。"
            zy "……好。"
            "他拿走记录，没有再解释。"
            jump tuesday_evening

        "直接问他为什么总是让你让步。":
            $ change_relation("zhou", 1, 1)
            $ add_flag("asked_zhou")
            me "为什么每次临时出问题，你都先来找我？"
            zy "因为你靠谱。"
            me "靠谱不等于没有边界。"
            "他沉默了几秒，第一次没有立刻把话题转回工作。"
            jump tuesday_evening

    label tuesday_evening:
        $ period = "夜晚"
        "傍晚，你只剩一段可以自由安排的时间。身体比日程表更诚实。"

        menu:
            "去咖啡店找唐棠。":
                $ energy -= 1
                $ change_relation("tang", 2)
                $ festival_prep += 1
                $ add_flag("cafe_talk")
                scene bg cafe with dissolve
                $ play_ambience("bg cafe")
                show tt neutral at right_sprite with dissolve
                tt "你看起来比我还像需要咖啡因。"
                me "你才是咖啡店老板。"
                tt "所以我现在只喝水。再喝下去，今晚可以睁眼到天亮。"
                "她笑着把市集账本推给你。你不是来替她做决定的，只是陪她把混乱的数字重新排了一遍。"
                tt "有时候我不是缺办法，是缺一个不用逞强的房间。"
                jump chapter_three

            "去书店找林乔。":
                $ energy -= 1
                $ change_relation("lin", 2)
                $ add_flag("bookstore_talk")
                scene bg bookstore with dissolve
                $ play_ambience("bg bookstore")
                $ persistent.unlocked_scenes.add("bookstore")
                show q neutral at right_sprite with dissolve
                q "你怎么来了？"
                me "想来看看你。不是因为今天没有别的地方可去。"
                q "那句话比花好听。"
                "你帮她把新到的书拆箱。她没有再提租金，只在递书时偶尔碰到你的手。"
                q "周六如果你来，不用带方案。带一双不怕泥的鞋就行。"
                jump chapter_three

            "回家睡觉，把休息也当成计划。":
                $ energy += 2
                $ stress -= 1
                $ add_flag("rested_tuesday")
                scene bg apartment with dissolve
                $ play_ambience("bg apartment")
                "你关掉手机，认真睡了八个小时。醒来时，窗外的天刚亮。"
                "你没有得到所有人的理解，但至少没有把自己耗空。"
                jump chapter_three


label chapter_three:
    if not run_initialized:
        $ reset_run_state()
        show screen hud
    $ run_initialized = True
    $ explore_actions_left = 2
    $ day = 3
    $ period = "傍晚"
    scene bg bookstore with dissolve
    $ play_ambience("bg bookstore")
    show q neutral at right_sprite with dissolve
    show xzx neutral at left_sprite with dissolve
    "周三，18:40。书店里堆着还没来得及拆的纸箱。许知夏蹲在地上，对着一叠插画发愁。"
    xzx "我画了十二张，还是觉得像给儿童绘本画的。"
    q "我觉得很好。只是你每次给别人看之前，都要先否定一遍。"
    "林乔把一杯热水放到你手边。你注意到书架旁多了一只搬家用的纸箱。"
    q "房东下个月要涨租。市集如果做得好，也许能补上一点。"
    "她说得像在讨论天气，手指却把箱角捏得很紧。"

    if "社区书架计划" in clues:
        q "你看到公告栏上那个社区书架计划了？"
        me "看到了。我想，书店不一定非要守在同一面墙后面。"
        q "你居然记得。我昨天才把想法写下来，本来没准备告诉任何人。"
        "她把纸箱往旁边挪了挪，给你留出一个可以坐下的位置。那个动作比回答更诚实。"

    if "市集最初由渡口工人发起" in clues:
        me "渡口边的老人说，市集最早是工人互相交换旧书和工具办的。"
        q "这件事我也只是听说过。若明年还办，我想把旧照片找出来。"
        xzx "那我画一张新的。画你们把东西递给彼此的样子。"
        "箱子还在，租金也还在。但你们聊起明年时，语气第一次没有只剩下发愁。"

    menu:
        "留下帮忙布置，先把眼前的事做完。":
            $ energy -= 1
            $ festival_prep += 2
            $ change_relation("lin", 1)
            $ change_relation("xu", 1)
            $ add_flag("helped_bookstore")
            "你卷起袖子，把箱子、胶带和灯串分了工。问题没有消失，但不再堆在一个人身上。"
            q "谢谢。不是替我解决，是留下来。"
            jump wednesday_choice

        "先听林乔说她的顾虑，不急着给方案。":
            $ change_relation("lin", 2)
            $ add_flag("heard_qiao")
            me "你不用马上告诉我怎么解决。我只是想听你说，最近到底有多难。"
            q "我怕说了，你会觉得和我在一起很累。"
            me "累是真的。但我更不想只参与你轻松的那一部分。"
            "她看了你很久，终于把纸箱里的东西一件件拿了出来。"
            jump wednesday_choice

        "说明你这周很累，只能周末再来。":
                $ stress -= 1
                $ change_relation("lin", friction_change=1)
                $ add_flag("honest_tired")
                me "我今晚已经没有力气再扛一件事。我周末会来，但今天想先回去。"
                q "好。你回去休息。记得别又用工作骗自己。"
                "她没有生气，却也没有说没关系。你尊重那点不高兴。"
                jump wednesday_choice

    label wednesday_choice:
        xzx "那个……市集需要人把插画挂起来。我可以在旁边递夹子，但不想上台介绍。"
        q "你可以只画画，不用变成另一个人。"

        menu:
            "提议把咖啡店也拉进来，分摊压力。":
                $ festival_prep += 1
                $ change_relation("tang", 1)
                $ change_relation("xu", 1)
                $ add_flag("invited_tang")
                me "唐棠的店有桌子，我们有画和书。把大家擅长的事放在一起。"
                q "那我去跟她说。你负责别让她一个人算账。"
                jump chapter_four

            "帮许知夏把作品挂起来，但不强迫她上台。":
                $ change_relation("xu", 2)
                $ festival_prep += 1
                $ add_flag("supported_xu")
                me "你负责画。挂画、介绍、和别人说话，都可以交给别人。"
                xzx "你真的不觉得我很麻烦？"
                me "我只觉得，你刚才蹲在这里的样子很认真。"
                jump chapter_four

            "不接额外任务，把这周剩余精力留给工作。":
                $ work_score += 1
                $ stress -= 1
                me "我今晚不能再加任务了。市集我会按承诺来，但策划我接不了。"
                q "明白。你来，就已经是帮忙。"
                jump chapter_four


label chapter_four:
    if not run_initialized:
        $ reset_run_state()
        show screen hud
    $ run_initialized = True
    $ explore_actions_left = 2
    $ day = 4
    $ period = "夜晚"
    scene bg cafe with dissolve
    $ play_ambience("bg cafe")
    show tt neutral at right_sprite with dissolve
    "周四，21:30。咖啡店已经打烊，唐棠还坐在吧台后面核对账本。"
    tt "你来了。别用那种眼神看我，我还没哭。"
    me "那你先告诉我，账本上到底是什么。"
    tt "赞助商退出，押金退不回来，下个月店租还在。市集是我能想到的最后一次翻盘机会。"
    "她终于把玩笑收了起来。吧台灯照在她疲惫的脸上，像一个拆掉盔甲的人。"

    if "promised_festival" in flags:
        tt "你之前说周六下午到晚上。我现在仍然按这个时间算，不会把你整周都预支出去。"
        me "我记得。"
    else:
        tt "你不用因为我今晚说了实话，就立刻答应所有事情。"
        me "我知道。"

    if "tang_receipt" in flags:
        tt "你把那张收据记住了？我后来去排水口找过，没找到。"
        me "记住了。还有你当时没说完的那部分。"
        tt "那你今晚别再让我说第二遍。"
        "她把账本往你那边推了推。不是交给你负责，而是让你看见她正在负责。"

    menu:
        "陪她整理摊位方案，把问题拆成能做的部分。":
            $ energy -= 1
            $ stress += 1
            $ festival_prep += 2
            $ change_relation("tang", 2)
            $ add_flag("helped_tang")
            "你们把账本、预算和摊位清单摊开。唐棠负责数字，你负责把混乱的想法写成顺序。"
            tt "我以前总觉得，求助就等于承认自己不行。"
            me "那你现在算不算不行？"
            tt "算你今晚很会挑时间。"
            "她笑了，肩膀也终于松下来。"
            jump chapter_five

        "提醒她也要吃饭，不要靠咖啡因硬撑。":
            $ change_relation("tang", 1)
            $ stress -= 1
            $ add_flag("boundary_tang")
            me "方案可以明早再改。你先吃饭。照顾自己不是偷懒。"
            tt "你比我妈还会念。"
            "你把热饭推到她面前。她没有再争，安静吃了两口。"
            jump chapter_five

        "坦白你也会犹豫，但愿意一起想办法。":
            $ change_relation("tang", 2)
            $ add_flag("honest_tang")
            me "我也会怕答应太多。但我不想假装没看见你今晚的样子。"
            tt "你不需要救我。只要别骗我。"
            me "不骗你。"
            jump chapter_five


label chapter_five:
    if not run_initialized:
        $ reset_run_state()
        show screen hud
    $ run_initialized = True
    $ explore_actions_left = 2
    $ day = 5
    $ period = "傍晚"
    scene bg office with dissolve
    $ play_ambience("bg office")
    show zy neutral at right_sprite with dissolve
    "周五，17:50。周越在会议室门口拦住你。项目主管刚走，他的脸色比昨天更差。"
    zy "客户延误那份记录，主管认为是我漏确认。你能不能说是你转达时漏了一句？"
    "你没有立刻回答。玻璃门里，还亮着周日演示要用的投屏。"

    if "covered_zhou" in flags:
        zy "昨天我替过你一次。算我欠你。"
    elif "asked_zhou" in flags:
        zy "你上次问我为什么总找你。我现在有答案，但不太好听。"

    if "zhou_umbrella_talk" in flags:
        zy "那把伞，我后来还给客户了。走之前他说了声谢谢。"
        me "你听起来像完成了一件小事。"
        zy "对我来说不是。我终于没有把每一次帮忙都变成债务。"
    elif "zhou_timeline" in flags:
        zy "你上次教我把时间线写清楚。这次我想自己写完，再给你看。"
        me "好。我只在你叫我名字的时候过去。"
        "他把记录翻到新的一页。这一次，他没有等你替他把第一句写好。"

    menu:
        "和他一起向主管说明真实情况。":
            $ energy -= 1
            $ stress += 1
            $ work_score += 2
            $ change_relation("zhou", 2)
            $ add_flag("told_truth")
            me "我可以说明我参与了什么，但不能替你承担没发生的部分。我们一起把时间线写清楚。"
            zy "……好。"
            "你们在会议室写了四十分钟。主管没有夸奖谁，但至少没有人被一句谎言吞掉。"
            jump chapter_six

        "替他承担这一次，但要求他以后说实话。":
            $ work_score += 1
            $ stress += 2
            $ change_relation("zhou", 2, 1)
            $ add_flag("took_blame")
            me "这次我背。但下不为例。你欠我的不是工作量，是一次坦白。"
            zy "我记得。"
            "他低头的样子让你心里发沉。帮忙和替人消失，有时只隔着一句话。"
            jump chapter_six

        "拒绝背锅，先完成周日演示。":
            $ work_score += 1
            $ change_relation("zhou", friction_change=2)
            $ add_flag("refused_blame")
            me "这件事我不接。演示我会完成，但责任不能乱改。"
            zy "你比我想的更绝情。"
            me "我只是不再用靠谱替别人遮住问题。"
            jump chapter_six


label chapter_six:
    if not run_initialized:
        $ reset_run_state()
        show screen hud
    $ run_initialized = True
    $ explore_actions_left = 2
    $ day = 6
    $ period = "下午"
    scene bg riverside with dissolve
    $ play_ambience("bg riverside")
    $ persistent.unlocked_scenes.add("riverside")
    "周六，14:20。河岸的风很大，临时帐篷歪了一角。许知夏抱着画筒站在入口，唐棠正和供应商打电话。"
    "林乔从书店方向赶来，手里提着灯串。你还有精力做一件重要的事。"

    if "festival_route_clear" in flags:
        "你白天重新标过的东侧通道派上了用场。坐轮椅的孩子、挑书箱的人和推婴儿车的摊主都能顺利到达河岸，没有人再被挤在两排摊位之间。"
        q "你走出来的那条路，比这张旧地图准。"
    elif "festival_lights_fixed" in flags:
        '你固定好的灯串比计划中更稳。老秦检查完回路，拍了拍你的肩：“懂规矩的人做事，我放心。”'
    elif "festival_lights_reported" in flags:
        "老秦按时接好了独立回路。你没有逞强去碰不该碰的线，却也因此让整排灯比去年更安全。"

    menu:
        "帮许知夏搭棚、挂画。":
            $ energy -= 1
            $ festival_prep += 2
            $ change_relation("xu", 2)
            $ add_flag("helped_xu_festival")
            show xzx neutral at right_sprite with dissolve
            xzx "我可以在旁边递夹子，但不想上台。"
            me "那就别上台。你画的东西不需要靠热闹证明自己。"
            "你们把画一张张挂好。许知夏站远了一点，第一次没有说“好难看”。"
            jump festival_group

        "去咖啡摊帮唐棠补货、收钱。":
            $ energy -= 1
            $ festival_prep += 2
            $ change_relation("tang", 2)
            $ add_flag("helped_tang_festival")
            show tt neutral at right_sprite with dissolve
            tt "你负责收钱，我负责做。别相信任何人说的“下次一起给”。"
            me "包括你？"
            tt "尤其是我。"
            "你们配合得意外默契。摊位前的队伍很长，但每一杯都算得清楚。"
            jump festival_group

        "去书店帮林乔照看摊位。":
            $ energy -= 1
            $ festival_prep += 1
            $ change_relation("lin", 2)
            $ add_flag("helped_lin_festival")
            show q neutral at right_sprite with dissolve
            q "你不用一直替我守着。去看看其他人吧。"
            me "我想在这里。不是因为你弱，是因为这里也是我在意的地方。"
            "她替你拂去肩上的纸屑，没有再多说。"
            jump festival_group

        "留在家里休息，把明天留给工作。":
            $ energy += 2
            $ stress -= 1
            $ work_score += 1
            $ festival_prep -= 1
            $ add_flag("rested_saturday")
            scene bg apartment with dissolve
            $ play_ambience("bg apartment")
            "你在家睡了一个很长的午觉。手机群里不断弹出消息，你没有马上回复。"
            "休息不是逃跑。至少这一次，你知道自己在恢复什么。"
            jump festival_group

    label festival_group:
        scene bg riverside with dissolve
        $ play_ambience("bg riverside")
        show q neutral at right_sprite with dissolve
        show tt neutral at left_sprite with dissolve
        "傍晚，河岸的灯串亮了。市集比计划中吵，也比计划中热闹。"
        tt "赞助没了，但我们还有十二张桌子、两箱书和一群不肯散场的人。"
        xzx "画还没挂完。门口那张最大的，我够不到。"
        zy "我带了梯子。别问我为什么，办公室上周刚换。"

        if festival_prep >= 4:
            "准备得比想象中顺利。你知道这不是因为你一个人做对了所有事，而是因为大家都留了一手。"
            $ festival_prep = min(6, festival_prep + 1)
        else:
            "现场乱成一团。有人找不到零钱，有人搬错桌子，许知夏的画只挂了一半。"
            "你意识到，承诺很重要，但承诺之后有没有留出余地，同样重要。"
            $ stress += 1

        menu:
            "把问题摊开，让大家一起决定怎么补救。":
                $ festival_prep += 1
                $ change_relation("lin", 1)
                $ change_relation("tang", 1)
                $ change_relation("zhou", 1)
                $ change_relation("xu", 1)
                $ add_flag("group_solution")
                me "我们不用假装一切顺利。现在还缺什么，谁来做，谁先休息？"
                "你们开了这辈子最短的一次会议。问题被分下去，没有人再假装自己不需要别人。"
                jump chapter_seven

            "自己补上所有缺口，先把市集撑过去。":
                $ energy -= 2
                $ stress += 2
                $ festival_prep += 2
                $ add_flag("carried_everything")
                "你搬桌子、找零钱、挂最后一张画。市集看起来完整了，你却在打烊后坐在台阶上站不起来。"
                tt "下次别一个人扛。我们不会感谢你，只会担心你。"
                jump chapter_seven

            "承认精力不够，提前收掉一部分摊位。":
                $ energy += 1
                $ stress -= 1
                $ festival_prep -= 1
                $ add_flag("cut_scope")
                me "我们做不完所有事。把两个摊位关掉，把人和东西都照顾好。"
                q "有时候，少做一点才是真的负责。"
                jump chapter_seven


label chapter_seven:
    if not run_initialized:
        $ reset_run_state()
        show screen hud
    $ run_initialized = True
    $ explore_actions_left = 2
    $ day = 7
    $ period = "傍晚"
    scene bg office with fade
    $ play_ambience("bg office")
    show zy neutral at right_sprite with dissolve
    "周日，16:40。项目演示还有二十分钟开始。河岸市集将在日落时开场。"
    "你看着电脑上的方案，也看着手机里不断跳出的群消息。"

    menu:
        "独立完成演示，把团队方案讲清楚。":
            $ energy -= 1
            $ stress += 1
            $ work_score += 2
            $ add_flag("solo_presentation")
            "你讲完了所有准备过的内容。没有炫技，也没有把别人的工作说成自己的。"
            jump sunday_riverside

        "请周越一起上台，把分工讲清楚。":
            $ energy -= 1
            $ work_score += 1
            $ change_relation("zhou", 1)
            $ add_flag("joint_presentation")
            zy "我只讲数据部分。"
            me "那就够了。"
            "你们第一次没有把合作变成谁替谁擦屁股。"
            jump sunday_riverside

        "坦白项目遇到的困难，请求团队一起补位。":
            $ stress -= 1
            $ work_score += 1
            $ change_relation("zhou", 1)
            $ add_flag("honest_presentation")
            "主管没有说你不够好，只问还需要什么。你发现，承认困难不等于失败。"
            jump sunday_riverside

    label sunday_riverside:
        $ period = "夜晚"
        scene bg riverside with dissolve
        $ play_ambience("bg riverside")
        show q neutral at right_sprite with dissolve
        show tt neutral at left_sprite with dissolve
        "日落时，河岸的灯一盏盏亮起来。唐棠在收最后一笔账，林乔把书摆回箱子，许知夏终于站到了自己的画旁边。"
        zy "演示怎么样？"
        if work_score >= 5:
            me "比我想象的顺利。"
        else:
            me "有点乱，但讲完了。"
        q "那现在，你打算把剩下的认真留给谁？"
        "你知道这个问题没有标准答案。靠近不是把所有人留在身边，而是清楚地选择，也清楚地承担。"

        if "qiao_open_bookstall" in flags:
            q "书店那张桌子，我打算每周日都摆出来。不是非要等你，但希望你有空就来坐。"
            me "我会来。但也会提前告诉你什么时候不能来。"
            q "这就够了。"
        if "xu_gallery_seen" in flags:
            xzx "今天有人问我，这些画卖不卖。我第一次没有立刻拒绝。"
            me "你不需要现在回答。"
            xzx "嗯。我想先为自己留着，再看别人是不是真的喜欢。"
        if "zhou_shared_credit" in flags:
            zy "最后一页的团队名单，我检查了三遍。这次没有漏掉任何人。"
            me "包括你自己？"
            zy "尤其是我自己。"

        menu:
            "认真开始一段关系，接受不完美但持续的沟通。":
                $ final_route = "lin"
                $ change_relation("lin", 1)
                me "林乔，我想认真和你在一起。不是保证每天都懂你，而是愿意每次都认真听。"
                q "也包括听见我说不？"
                me "尤其是那时候。"
                jump ending_select

            "对唐棠说，你愿意一起面对咖啡店的难题。":
                $ final_route = "tang"
                $ change_relation("tang", 1)
                me "唐棠，我不想只在你轻松的时候出现。下一次算账、补货、害怕，你都可以叫我。"
                tt "那我也会告诉你，我什么时候不需要你。"
                me "成交。"
                jump ending_select

            "对周越说，合作不该以牺牲边界为代价。":
                $ final_route = "zhou"
                $ change_relation("zhou", 1)
                me "周越，我想和你并肩，但不想再靠一个人背锅维持关系。以后我们都把话说清楚。"
                zy "这听起来比约会浪漫。"
                me "你可以当成邀请。"
                jump ending_select

            "和许知夏做朋友，也支持她走自己的路。":
                $ final_route = "xu"
                $ change_relation("xu", 1)
                me "知夏，你不需要变成更外向的人。你的画值得被看见，你本人也值得被喜欢。"
                xzx "那我可以先请你吃一顿饭，作为普通朋友的感谢吗？"
                me "可以。"
                jump ending_select

            "把大家当朋友，让关系保持开放。":
                $ final_route = "friends"
                me "我还没想好要把谁放在第一位。但我想认真保留我们之间的每一段关系。"
                q "那就先从不再失约开始。"
                tt "也包括市集。"
                jump ending_select

            "先回到自己的生活，不急着进入关系。":
                $ final_route = "solo"
                me "我想先回到自己的生活。休息、工作、见朋友，不再把每一条消息都当成一道考题。"
                q "这不是失败。知道自己现在需要什么，也是一种诚实。"
                jump ending_select

            "把这周的认真主要留给作品与市集。":
                $ final_route = "work"
                me "我想先把作品完成，也让市集继续办下去。关系可以慢一点，但我不想再假装自己可以同时做好所有事。"
                tt "听起来终于像一个靠谱的成年人了。"
                jump ending_select


label ending_select:
    $ ending_key = select_ending_key(final_route)
    $ ending_info = ENDINGS[ending_key]
    $ ending_title = ending_info["title"]
    $ ending_body = ending_info["body"]
    $ clue_echo = clue_ending_echo()
    if clue_echo:
        $ ending_body += (chr(10) * 2) + clue_echo
    $ persistent.unlocked_endings.add(ending_key)
    $ persistent.unlocked_scenes.add("week_complete")
    $ stop_ambience()
    hide screen hud
    scene black with fade
    call screen ending_card(ending_title, ending_body)
    return

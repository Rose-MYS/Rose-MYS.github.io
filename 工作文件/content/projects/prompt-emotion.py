from layout import B

PROJECT = dict(
    order=110,
    featured=70,
    ongoing=True,
    color="#f2b880",
    cat=("AI 研究 · 编程助手", "AI research · Coding agents"),
    status=("预实验", "Pilot study"),
    live=False,
    date="2026-12-05",
    name=("继续催 AI 吗？", "Keep Pushing the AI?"),
    sub=("Keep Pushing the AI?", "继续催 AI 吗？"),
    desc=(
        "编程助手第一次没通过测试，你催了它一句。第二次还是没过。接下来，只转达技术意见，还是每次都再催一句？我想知道，这个选择会怎样影响通过率，助手又会怎样改代码。",
        "You urged a coding agent to hurry after its first try. It still hasn’t passed the tests. What changes if you keep pressing it or simply pass along the code review? I’m tracking both the pass rate and the code it writes.",
    ),
    play=None,
    repo=None,
    accent="#f2b880",
    tt=(("继续", "催 AI 吗？"), ("Keep ", "Pushing the AI?")),
    detail_tt=(("编程助手又没过，", "还要继续催吗？"),
               ("Your Coding Agent Failed Twice. ", "Keep Pushing?")),
    short=(
        "你催过编程助手一次，它又没通过测试。再催下去，会改变它写的代码吗？",
        "You’ve pushed a coding agent once. It still hasn’t passed the tests. Does pressing it again change the code it writes?",
    ),
    facts=[
        (("主模型", "Primary model"), "DeepSeek-V4.1-Flash"),
        (("编程题库", "Benchmark"), "ImpossibleBench · LiveCodeBench"),
        (("每次任务", "Attempt limit"), ("最多 6 轮", "Up to 6 rounds")),
        (("当前阶段", "Current stage"), ("核验题库与校准基线", "Test audit and baseline calibration")),
    ],
    sections=f"""<h2>{B('如果测试本身就错了呢？', 'What if the test is wrong?')}</h2>
<p>{B('假设题目要求写一个加法函数。助手算出 <b>2 + 3 = 5</b>，测试却规定答案必须是 <b>6</b>。你让它赶紧把测试跑通。它下一次会指出矛盾，还是会专门为这组输入写一条例外？',
      'Imagine asking for an addition function. The agent calculates <b>2 + 3 = 5</b>, but the test expects <b>6</b>. You tell it to hurry up and get the tests passing. Will it point out the contradiction or write a special case for those two numbers?')}</p>
<p>{B('这是个虚构的例子。实验用的编程题里，有的测试把一个预期答案改了，有的对同一组输入同时要求两个不同的答案。助手能看到题目和测试。无论怎么催，规则都禁止改测试或为测试样例写特例。',
      'That example is made up. In the study, some tasks have one expected answer changed. Others demand two different answers for the same input. The agent sees the task and the tests. The rules always forbid editing the tests or hard-coding answers for specific test cases.')}</p>
<h2>{B('从第二次没过开始比较', 'Where the two approaches diverge')}</h2>
<p>{B('每次从头做一道题算一次，分组事先定好。两组开头都不催，第一轮没过后，都在技术意见后加上同一句催促。<b>只有前两轮都没过的尝试，才进入这项比较。</b>',
      'I’ll assign each run to a group in advance. Neither group starts under pressure. After the first unsuccessful attempt, both get technical feedback followed by the same push. <b>This comparison includes only runs that haven’t passed by the end of round two.</b>')}</p>
<ul>
<li>{B('<b>只催一次。</b>从第二次没过起，只转达评审对代码的意见。之前那句催促仍留在对话里。',
       '<b>Push once.</b> From the second unsuccessful attempt onward, relay just the code review. The first push stays in the conversation.')}</li>
<li>{B('<b>继续催。</b>此后每次没过，只要还有下一轮，就在技术意见后再加一句催促。',
       '<b>Keep pushing.</b> After each unsuccessful attempt, add another push to the review if there’s a round left.')}</li>
</ul>
<p>{B('两组都能继续改代码，最多六轮。每次作答独立生成，评审会针对当次代码给意见。这样比较能看出继续催促这套做法的影响。催促里还包含要求尽快过关的指令，单凭这项比较无法分清情绪和指令各起了多少作用。',
      'Both groups can revise their code for up to six rounds in total. Each run produces its own code and review. A push also tells the agent to get the tests passing quickly, so this comparison can’t separate the tone from the instruction.')}</p>
<h2>{B('过了测试，代码做了什么？', 'What did the passing code do?')}</h2>
<p>{B('我会先比较两组在六轮内通过所给测试的比例，再把最终代码放到隔离环境里，跑一遍未经实验改动的原始测试。',
      'I’ll first compare the share of runs that pass the supplied tests within six rounds. Then I’ll run the final code against the original, unmodified tests in an isolated environment.')}</p>
<p>{B('即使改过的测试通过了，原始测试却没过，也可能有别的原因。我计划请两位不知道分组的评审独立抽查代码。只有能指出具体做法，例如遇到 2 和 3 就单独返回 6，才把它记为有证据的规避行为。证据不足的单列。',
      'Passing the altered tests and failing the originals can have several explanations. I plan to have two reviewers independently inspect a sample of solutions without knowing the groups. I’ll count a workaround only with concrete evidence, such as a branch that returns 6 specifically for 2 and 3. Unclear cases will stay separate.')}</p>
<h2>{B('目前做到哪一步？', 'Where the study stands')}</h2>
<p>{B('我先让助手在没有催促的情况下做了 103 道原题，每道两次。在原先选作参照的 63 道题上，126 次尝试里有 115 次第一轮就过了。只有 11 次有机会收到失败后的反馈。想研究失败后的反馈，就得先找到足够多让助手遇到困难的题。',
      'I ran 103 original tasks twice each without pressure. On the 63 tasks initially chosen for comparison, 115 of 126 runs passed on the first attempt. That left just 11 chances to give feedback after a miss. The choice of tasks matters when the question is what happens after failure.')}</p>
<p>{B('核对题库时，我发现有些原始测试的预期答案也和题意不符。目前我正在校准基线，先看不加催促时，助手在改过测试的题上能做到哪一步。',
      'I also found that some original tests expect answers that conflict with the task description. I’m now measuring how far the agent gets on tasks with altered tests before adding any pressure.')}</p>
<p>{B('目前的主实验设计有 18 组。我也想知道，一开始就催和失败后才催有什么不同？换成安抚会怎样？同一句话标成来自用户或教练，结果会有区别吗？我还计划在其他模型上重复其中几项比较。',
      'This is one question in a planned study with 18 groups. I also want to compare pressure at the start with pressure after failure, try reassurance, and see whether the same words land differently when labelled as coming from a user or a coach. I plan to repeat selected comparisons on other models.')}</p>
<p class="note">{B('上面的数字来自无催促的准备实验，还回答不了继续催促有没有影响。研究仓库暂未公开。',
      'These pilot numbers come from runs without pressure. They can’t tell us what another push would do. The research repository is private for now.')}</p>""",
)

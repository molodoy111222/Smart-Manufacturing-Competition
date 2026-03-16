import re


def locate_experiment_text(full_text: str) -> str:
    """
    最小版本：
    通过关键词粗略截取实验部分
    """
    lower_text = full_text.lower()

    keywords = [
        "experiment",
        "experiments",
        "simulation",
        "simulations",
        "numerical results",
        "experimental results",
        "evaluation",
    ]

    positions = []
    for kw in keywords:
        idx = lower_text.find(kw)
        if idx != -1:
            positions.append(idx)

    if not positions:
        # 找不到就先返回全文
        return full_text

    start = min(positions)

    # 简单地从实验开始截到结尾
    experiment_text = full_text[start:]

    # 去掉特别长的连续空行
    experiment_text = re.sub(r"\n{3,}", "\n\n", experiment_text)
    return experiment_text

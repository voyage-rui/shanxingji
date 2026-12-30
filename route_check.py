"""山行记 | 路线顺序校验，Python 3.9+，无第三方依赖。

in_order 是项目原函数。keeps_stops 从 validate_selection 中提取了
完整路标与必经点的检查，示例直接传入必经点，不依赖原来的模型或数据。
"""


def in_order(labels, text):
    cursor = 0
    for s in labels:
        pos = text.find(s, cursor)
        if pos < 0:
            return False
        cursor = pos + len(s)
    return True


def keeps_stops(stops, value, needed):
    """候选路线要保留起终点，不能调换次序或漏掉换乘点等必经路标。"""
    if len(value) < 2 or len(set(value)) < 2 or not stops:
        return False
    if value[0] != stops[0] or value[-1] != stops[-1]:
        return False
    it = iter(stops)
    it2 = iter(value)
    return all(p in it for p in value) and all(p in it2 for p in needed)


if __name__ == "__main__":
    source = "从南门出发，经剑阁牌坊、姜维神像，抵达关楼。"
    labels = ["南门", "剑阁牌坊", "姜维神像", "关楼"]
    swapped = ["南门", "姜维神像", "剑阁牌坊", "关楼"]
    assert in_order(labels, source)
    assert not in_order(swapped, source)
    assert not in_order(["南门", "南门"], source)
    assert keeps_stops(labels, labels, ["南门", "关楼"])
    assert not keeps_stops(labels, swapped, ["南门", "关楼"])
    assert not keeps_stops(labels, ["南门", "牌坊", "关楼"], [])
    assert not keeps_stops(["南门", "公交站", "关楼"], ["南门", "关楼"], ["公交站"])
    assert keeps_stops(["南门", "关楼", "南门"], ["南门", "关楼", "南门"], [])
    print("路线顺序、完整路标和必经点检查通过。")

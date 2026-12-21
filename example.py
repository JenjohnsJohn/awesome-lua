def lookup(local, defaults, key):
    value = local.get(key)
    return defaults.get(key) if value is None else value


if __name__ == "__main__":
    assert lookup({"on": False}, {"on": True}, "on") is False
    assert lookup({}, {"n": 0}, "n") == 0
    assert lookup({}, {}, "missing") is None
    print("All examples passed")

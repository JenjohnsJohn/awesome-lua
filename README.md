# Awesome Lua metatables

Preserve false when inheriting table defaults.

## Decision

With setmetatable(options, {__index = defaults}), a missing key can fall back to another table. Compare that with options.enabled or true, which also replaces an intentional false. Try rawget to inspect only the local value. Read the older tutorial alongside the 5.4 manual.

## Reading path

1. [Look up rawget and metatables](https://www.lua.org/manual/5.4/)
2. [Trace the index metamethod](https://www.lua.org/pil/13.4.1.html)
3. [Compare object construction patterns](https://www.lua.org/pil/16.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def lookup(local, defaults, key):
    value = local.get(key)
    return defaults.get(key) if value is None else value

assert lookup({"on": False}, {"on": True}, "on") is False
assert lookup({}, {"n": 0}, "n") == 0
assert lookup({}, {}, "missing") is None
```

## Limitations

None represents nil here. The example covers one fallback table and excludes functions or cyclic metatables. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

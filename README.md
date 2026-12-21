# python-testing-lab

Test retry timing with a fake clock and no sleeping.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Call `retry(fetch, delays=[1, 2], wait=record.append)` with an empty list named record. Two timeouts followed by success should leave `[1, 2]` in record.

## Limitations

Only synchronous TimeoutError is retried. The callback must be safe to repeat and must enforce its own deadline.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

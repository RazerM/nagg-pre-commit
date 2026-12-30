# nagg-pre-commit

[prek](https://github.com/j178/prek) and pre-commit hooks for
[Nagg](https://github.com/RazerM/nagg), a linter and formatter for GDScript.
They install Nagg from [PyPI](https://pypi.org/project/nagg/), so they don't need
a Rust toolchain.

```yaml
- repo: https://github.com/RazerM/nagg-pre-commit
  rev: 0.1.0
  hooks:
    - id: nagg-check
      args: [--fix]
    - id: nagg-format
```

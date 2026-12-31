# Python fundamentals — quick notes

- Variables refer to objects; choose meaningful snake_case names.
- Strings are immutable; lists and dictionaries are mutable.
- Use `==` to compare values and `is` to test object identity.
- Use `in` to test membership.
- Prefer `for item in collection` to manually indexing when possible.
- A function should do one clear job and return a value when appropriate.
- Handle expected failures with targeted `try`/`except` blocks; do not silently swallow every exception.
- Use `with open(path, encoding="utf-8") as file:` to manage file resources safely.

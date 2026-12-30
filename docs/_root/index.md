<!-- === DO_NOT_EDIT: pkg-ext header === -->
# __ROOT__

<!-- === OK_EDIT: pkg-ext header === -->

<!-- === DO_NOT_EDIT: pkg-ext symbols === -->
- [`parse_duration`](#parse_duration_def)
- [`short_hash`](#short_hash_def)
<!-- === OK_EDIT: pkg-ext symbols === -->

<!-- === DO_NOT_EDIT: pkg-ext symbol_details_header === -->
## Symbol Details
<!-- === OK_EDIT: pkg-ext symbol_details_header === -->

<!-- === DO_NOT_EDIT: pkg-ext parse_duration_def === -->
<a id="parse_duration_def"></a>

### function: `parse_duration`
- [source](../../zero_3rdparty/timeparse.py#L161)
> **Since:** unreleased

```python
def parse_duration(value: str) -> timedelta: ...
```

Parse a shorthand duration — weeks (`w`), days (`d`), or hours (`h`) — into a `timedelta`.

>>> parse_duration("26w")
datetime.timedelta(days=182)
>>> parse_duration("30d")
datetime.timedelta(days=30)
>>> parse_duration("24h")
datetime.timedelta(days=1)
>>> parse_duration(" 1w ")
datetime.timedelta(days=7)
>>> parse_duration("every week")
Traceback (most recent call last):
    ...
ValueError: invalid duration 'every week'; use a duration like 4w, 7d, or 24h

### Changes

| Version | Change |
|---------|--------|
| unreleased | Made public |
<!-- === OK_EDIT: pkg-ext parse_duration_def === -->
<!-- === DO_NOT_EDIT: pkg-ext short_hash_def === -->
<a id="short_hash_def"></a>

### function: `short_hash`
- [source](../../zero_3rdparty/hash_utils.py#L8)
> **Since:** unreleased

```python
def short_hash(text: str, length: int = 12) -> str: ...
```

A stable, short id: the sha256 hexdigest prefix of `text`.

>>> short_hash("hello")
'2cf24dba5fb0'
>>> short_hash("hello", length=8)
'2cf24dba'
>>> short_hash("hello") == short_hash("hello")
True
>>> short_hash("") != short_hash("x")
True

### Changes

| Version | Change |
|---------|--------|
| unreleased | Made public |
<!-- === OK_EDIT: pkg-ext short_hash_def === -->
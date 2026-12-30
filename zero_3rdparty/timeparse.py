"""
https://github.com/wroberts/pytimeparse/blob/master/pytimeparse/timeparse.py
timeparse.py
(c) Will Roberts <wildwilhelm@gmail.com>  1 February, 2014

Implements a single function, `timeparse`, which can parse various
kinds of time expressions.
"""

import re
from datetime import timedelta

SIGN = r"(?P<sign>[+|-])?"
# YEARS      = r'(?P<years>\d+)\s*(?:ys?|yrs?.?|years?)'
# MONTHS     = r'(?P<months>\d+)\s*(?:mos?.?|mths?.?|months?)'
WEEKS = r"(?P<weeks>[\d.]+)\s*(?:w|wks?|weeks?)"
DAYS = r"(?P<days>[\d.]+)\s*(?:d|dys?|days?)"
HOURS = r"(?P<hours>[\d.]+)\s*(?:h|hrs?|hours?)"
MINS = r"(?P<mins>[\d.]+)\s*(?:m|(mins?)|(minutes?))"
SECS = r"(?P<secs>[\d.]+)\s*(?:s|secs?|seconds?)"
SEPARATORS = r"[,/]"
SECCLOCK = r":(?P<secs>\d{2}(?:\.\d+)?)"
MINCLOCK = r"(?P<mins>\d{1,2}):(?P<secs>\d{2}(?:\.\d+)?)"
HOURCLOCK = r"(?P<hours>\d+):(?P<mins>\d{2}):(?P<secs>\d{2}(?:\.\d+)?)"
DAYCLOCK = r"(?P<days>\d+):(?P<hours>\d{2}):" r"(?P<mins>\d{2}):(?P<secs>\d{2}(?:\.\d+)?)"


def OPT(x):
    return f"(?:{x})?"


def OPTSEP(x):
    return f"(?:{x}\\s*(?:{SEPARATORS}\\s*)?)?"


TIMEFORMATS = [
    r"{WEEKS}\s*{DAYS}\s*{HOURS}\s*{MINS}\s*{SECS}".format(  # noqa: UP032
        # YEARS=OPTSEP(YEARS),
        # MONTHS=OPTSEP(MONTHS),
        WEEKS=OPTSEP(WEEKS),
        DAYS=OPTSEP(DAYS),
        HOURS=OPTSEP(HOURS),
        MINS=OPTSEP(MINS),
        SECS=OPT(SECS),
    ),
    MINCLOCK,
    rf"{OPTSEP(WEEKS)}\s*{OPTSEP(DAYS)}\s*{HOURCLOCK}",
    DAYCLOCK,
    SECCLOCK,
    # r'{YEARS}'.format(
    # YEARS=YEARS),
    # r'{MONTHS}'.format(
    # MONTHS=MONTHS),
]

COMPILED_SIGN = re.compile(r"\s*" + SIGN + r"\s*(?P<unsigned>.*)$")
COMPILED_TIMEFORMATS = [re.compile(r"\s*" + timefmt + r"\s*$", re.IGNORECASE) for timefmt in TIMEFORMATS]

MULTIPLIERS: dict[str, int] = {
    # 'years':  60 * 60 * 24 * 365,
    # 'months': 60 * 60 * 24 * 30,
    "weeks": 60 * 60 * 24 * 7,
    "days": 60 * 60 * 24,
    "hours": 60 * 60,
    "mins": 60,
    "secs": 1,
}


def _interpret_as_minutes(sval, mdict):
    """
    Times like "1:22" are ambiguous; do they represent minutes and seconds
    or hours and minutes?  By default, timeparse assumes the latter.  Call
    this function after parsing out a dictionary to change that assumption.

    >>> import pprint
    >>> pprint.pprint(_interpret_as_minutes('1:24', {'secs': '24', 'mins': '1'}))
    {'hours': '1', 'mins': '24'}
    """
    if (
        sval.count(":") == 1
        and "." not in sval
        and (("hours" not in mdict) or (mdict["hours"] is None))
        and (("days" not in mdict) or (mdict["days"] is None))
        and (("weeks" not in mdict) or (mdict["weeks"] is None))
        # and (('months' not in mdict) or (mdict['months'] is None))
        # and (('years' not in mdict) or (mdict['years'] is None))
    ):
        mdict["hours"] = mdict["mins"]
        mdict["mins"] = mdict["secs"]
        mdict.pop("secs")
    return mdict


def timeparse(sval, granularity="seconds"):
    """
    Parse a time expression, returning it as a number of seconds.  If
    possible, the return value will be an `int`; if this is not
    possible, the return will be a `float`.  Returns `None` if a time
    expression cannot be parsed from the given string.

    Arguments:
    - `sval`: the string value to parse

    >>> timeparse('1:24')
    84
    >>> timeparse(':22')
    22
    >>> timeparse('1 minute, 24 secs')
    84
    >>> timeparse('1m24s')
    84
    >>> timeparse('1.2 minutes')
    72
    >>> timeparse('1.2 seconds')
    1.2

    Time expressions can be signed.

    >>> timeparse('- 1 minute')
    -60
    >>> timeparse('+ 1 minute')
    60

    If granularity is specified as ``minutes``, then ambiguous digits following
    a colon will be interpreted as minutes; otherwise they are considered seconds.

    >>> timeparse('1:30')
    90
    >>> timeparse('1:30', granularity='minutes')
    5400
    """
    if not (match := COMPILED_SIGN.match(sval)):
        return None
    sign = -1 if match.groupdict()["sign"] == "-" else 1
    sval = match.groupdict()["unsigned"]
    for timefmt in COMPILED_TIMEFORMATS:
        match = timefmt.match(sval)
        if match and match.group(0).strip():
            mdict = match.groupdict()
            if granularity == "minutes":
                mdict = _interpret_as_minutes(sval, mdict)
            # if all of the fields are integer numbers
            if all(v.isdigit() for v in list(mdict.values()) if v):
                return sign * sum([MULTIPLIERS[k] * int(v, 10) for (k, v) in list(mdict.items()) if v is not None])
            # if SECS is an integer number
            elif "secs" not in mdict or mdict["secs"] is None or mdict["secs"].isdigit():
                # we will return an integer
                return sign * int(
                    sum([MULTIPLIERS[k] * float(v) for (k, v) in list(mdict.items()) if k != "secs" and v is not None])
                ) + (int(mdict["secs"], 10) if mdict["secs"] else 0)
            else:
                # SECS is a float, we will return a float
                return sign * sum([MULTIPLIERS[k] * float(v) for (k, v) in list(mdict.items()) if v is not None])


_DURATION_RE = re.compile(r"^(?P<count>\d+)(?P<unit>[wdh])$")
_DURATION_UNIT_SECONDS = {"h": 3600, "d": 86400, "w": 604800}


def parse_duration(value: str) -> timedelta:
    """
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
    """
    match = _DURATION_RE.match(value.strip())
    if not match:
        raise ValueError(f"invalid duration {value!r}; use a duration like 4w, 7d, or 24h")
    count = int(match.group("count"))
    return timedelta(seconds=count * _DURATION_UNIT_SECONDS[match.group("unit")])

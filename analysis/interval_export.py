#!/usr/bin/env python3
"""The placeholder final day of a Green Button 15-minute export: ONE rule,
shared by every script that reads a raw export (issue #325).

WHAT IT IS. A Green Button export can end on a day the utility had not posted
when the file was pulled. The file still carries that day's full set of
intervals, every one of them zero in every channel. Such a day measures
nothing, and a later export holds its real readings.

THE RULE. A day is a placeholder only when ALL of these hold:
  1. it is the LAST day of the export;
  2. it carries exactly the intervals that calendar day has (96; 92 on the
     spring-forward Sunday, 100 on the fall-back Sunday -- rates.
     expected_day_hours is the one authority on that);
  3. every channel of every one of those intervals is zero.
Nothing else is ever a placeholder. A day in the middle of an export whose
intervals are all zero stays in the data and is left to each script's own
checks. A final day with a real reading in any interval stays. A final day
that is zero but incomplete stays: a short day is a truncated export, which
the coverage checks must see, not a posted-later day.

WHO USES IT. analysis/tou_audit.py (coverage), analysis/nbc_bill_reconciliation.py
(before the exports are compared) and analysis/service_headroom.py (before the
envelope is built). Each records the day it dropped in its own artifact.

A library: it reads no file and has no side effects.
"""
import rates as R

RULE = ("a day is dropped as a placeholder only when it is the export's last "
        "day, carries that calendar day's full set of 15-minute intervals, and "
        "every channel of every one of them is zero")


def placeholder_final_day(records):
    """The export's placeholder final day, or None.

    `records` is an iterable of (day, hour_frac, channels): one entry per
    15-minute interval occurrence, `channels` an iterable of that interval's
    numeric channel values (consumption, generation, and net where the caller
    reads it). Exactly the rule in the module docstring."""
    last, hours, all_zero = None, [], True
    for day, hour, channels in records:
        if last is None or day > last:
            last, hours, all_zero = day, [], True
        if day == last:
            hours.append(float(hour))
            if any(v != 0 for v in channels):
                all_zero = False
    if last is None or not all_zero:
        return None
    if sorted(hours) != [float(h) for h in R.expected_day_hours(last)]:
        return None
    return last

"""Reproduce the counts in The missing middle. Python 3.10+, standard library.
Input is UCI dataset 498 (Amaral, Fantinato & Peres, DOI 10.24432/C57S4H).
Read only. No downloads. Prints aggregate counts and no incident identifiers.
"""
import csv
import hashlib
import io
import itertools
import json
import sys
import zipfile
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

SOURCE = '6294e29a311647306bfdfc85783f7df66517c197b9cd49aa5ee36ba9c525d1d6'
COLUMNS = ('incident_state', 'assignment_group', 'reassignment_count',
           'reopen_count', 'priority')
QUESTIONS = ('assignment', 'urgent', 'counters', 'field_pair')
PAIRS = list(itertools.combinations(range(5), 2))


def pair_for(number):
    # Recreate the fixed choice of two fields in the fourth question.
    key = hashlib.sha256(('rc23#' + number).encode()).hexdigest()[:24]
    digest = hashlib.sha256(('rc24?' + key).encode()).digest()
    return PAIRS[int.from_bytes(digest, 'big') % len(PAIRS)]


def answers(values, pair):
    state, team, reassign, reopen, priority = values
    active = state not in ('Closed', 'Canceled', 'Resolved')
    return (team if active else 'CLOSED',
            active and priority[0] in '12',
            (reassign, reopen),
            (values[pair[0]], values[pair[1]]))


def observations(history):
    for _, (_, tied) in sorted(history.items()):
        if len(tied) != 1:
            raise ValueError('Unresolved tie in the pinned dataset')
        state, team, a, b, priority = next(iter(tied))
        if (state in ('', '?') or team in ('', '?') or not priority
                or not priority[0].isdigit() or not a.isdigit() or not b.isdigit()):
            return
        yield state, team, int(a), int(b), priority


def matches_illustration(history, records, series):
    # Selected after analysis. Only report the number of matching histories.
    times = [m.strftime('%Y-%m-%d %H:%M') for m in sorted(history)[2:6]]
    return (times == ['2016-03-07 ' + t for t in ('14:14', '16:18', '16:23', '16:46')]
            and len({row[:4] for row in records[2:6]}) == 1
            and [row[4] for row in records[2:6]] == [
                '3 - Moderate', '1 - Critical', '1 - Critical', '3 - Moderate']
            and [a[1] for a in series[:4]] == [False, True, True, False]
            and records[-1][0] == 'Closed' and not series[-1][1])


def recount(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SOURCE:
        raise ValueError('Expected the original UCI ZIP. See the field note for its digest.')
    histories = defaultdict(dict)
    counts = Counter()
    with zipfile.ZipFile(path) as archive, archive.open('incident_event_log.csv') as raw:
        for row in csv.DictReader(io.TextIOWrapper(raw, encoding='utf-8-sig')):
            history = histories[row['number']]
            minute = datetime.strptime(row['sys_updated_at'], '%d/%m/%Y %H:%M')
            revision = int(row['sys_mod_count'])
            fields = tuple(row[c] for c in COLUMNS)
            if minute not in history or revision > history[minute][0]:
                history[minute] = revision, {fields}
            elif revision == history[minute][0]:
                history[minute][1].add(fields)
            counts['events'] += 1
    counts['tickets'] = len(histories)
    returned = Counter(dict.fromkeys(QUESTIONS, 0))
    illustrated = 0
    for number, history in histories.items():
        if len(history) < 6:
            counts['short'] += 1
            continue
        records = list(observations(history))
        if len(records) != len(history):
            counts['incomplete'] += 1
            continue
        counts['included'] += 1
        pair = pair_for(number)
        series = [answers(record, pair) for record in records[2:]]
        illustrated += int(matches_illustration(history, records, series))
        any_return = False
        for name, values in zip(QUESTIONS, zip(*series), strict=True):
            counts['answers'] += 1
            if values[0] != values[-1]:
                counts['different_at_end'] += 1
            elif any(value != values[0] for value in values[1:-1]):
                counts['changed_and_returned'] += 1
                returned[name] += 1
                any_return = True
            else:
                counts['no_recorded_change'] += 1
        counts['tickets_with_return'] += int(any_return)
    return dict(counts=counts, returns_by_question=returned,
                illustrated_priority_returns=illustrated)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python3 recount.py /path/to/uci-download.zip')
    print(json.dumps(recount(Path(sys.argv[1])), indent=2, sort_keys=True))

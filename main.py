"""Create deterministic stratified train and test assignments for fictional labeled datasets using hash-based ordering."""
import argparse
import json
import re
import hashlib
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from collections import Counter, defaultdict
import random


def schema(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError('unexpected fields')


def integer(value, low=0, high=10**12):
    if type(value) is not int or not low <= value <= high:
        raise ValueError('integer out of range')
    return value


def items(value, limit=10000):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError('expected bounded list')
    return value


def label(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}', value):
        raise ValueError('invalid label')
    return value


def day(value):
    if not isinstance(value,str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}',value):
        raise ValueError('invalid ISO date')
    return date.fromisoformat(value)

def run(p):
    schema(p,['seed','test_percent','records']); seed=label(p['seed']); percent=integer(p['test_percent'],0,100)
    groups=defaultdict(list); ids=set()
    for row in items(p['records']):
        schema(row,['id','label']); k=label(row['id']); category=label(row['label'])
        if not re.fullmatch(r'case-[0-9]+',k) or k in ids: raise ValueError('invalid or duplicate synthetic id')
        ids.add(k); groups[category].append(k)
    train=[]; test=[]; counts={}
    for category, rows in sorted(groups.items()):
        ranked=sorted(rows,key=lambda k:(hashlib.sha256((seed+'|'+k).encode()).hexdigest(),k))
        n=(len(rows)*percent)//100
        test.extend(ranked[:n]); train.extend(ranked[n:]); counts[category]={'train':len(rows)-n,'test':n}
    return {'train':sorted(train),'test':sorted(test),'by_label':counts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular file required')
        with args.input.open('rb') as handle:
            data = handle.read(2_000_001)
        if len(data) > 2_000_000:
            raise ValueError('input too large')
        print(json.dumps(run(json.loads(data)), indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2, f'Invalid input: {type(exc).__name__}\n')


if __name__ == '__main__':
    main()

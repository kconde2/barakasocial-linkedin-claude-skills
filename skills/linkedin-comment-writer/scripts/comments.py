"""Offline handoff decision. Only pass evidence flags, not the author's private material."""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = 'linkedin-comment-writer'
MODES = {'own': ('first', 'routed', 'second', 'manage'), 'external': ('external',), 'reply': ('reply',)}


# Optional narrow request syntax. Never search arbitrary post/comment prose for numbers.
LABELED = re.compile(
    r'(?:post\s*#|id\s+barakasocial\s*[:#]?\s*)([1-9][0-9]*)'
    r'(?:\s*[,;:-]\s*(?:commentaire reçu|received comment|\w+ (?:écrit|wrote))\s*:\s*(\S.*))?',
    re.IGNORECASE | re.DOTALL,
)


def positive(value):
    return type(value) is int and 0 < value <= 2**53 - 1


def post_args(schema, row):
    """Identity portion only. Never reinterpret a different identifier as a personal number."""
    props = schema['properties']
    key = 'postNumber' if 'postNumber' in props else 'postId'
    if key not in props or not positive(row.get(key)):
        raise ValueError('Missing verified ' + key)
    args = {key: row[key]}
    if 'destinationId' in props and ('destinationId' in schema.get('required', []) or row.get('destinationId') is not None):
        if not positive(row.get('destinationId')):
            raise ValueError('Missing verified destinationId')
        args['destinationId'] = row['destinationId']
    return args


def today_plan(day, zone, destination, pages):
    """Read-only plan on normalized metadata pages from the selected personal profile."""
    from datetime import date, datetime
    from zoneinfo import ZoneInfo
    local = ZoneInfo(zone)
    wanted = date.fromisoformat(day)
    if not positive(destination):
        return {'need': ['destinationId']}
    candidates = set()
    last = pages[0]['lastPage'] if pages else 1
    for index, page in enumerate(pages, 1):
        if page['page'] != index or page['lastPage'] != last or index > last:
            return {'need': ['target']}
        for row in page['posts']:
            if (row.get('network') != 'linkedin' or row.get('destinationId') != destination
                    or row.get('status') != 'published' or not row.get('publishedAt')):
                continue
            stamp = datetime.fromisoformat(row['publishedAt'].replace('Z', '+00:00'))
            if stamp.tzinfo is None:
                return {'need': ['target']}
            if stamp.astimezone(local).date() == wanted:
                if not positive(row.get('postNumber')):
                    return {'need': ['target']}
                candidates.add(row['postNumber'])
    if len(pages) < last:
        return dict(read='list_posts', args=dict(network='linkedin', status='published',
                    destinationId=destination, publishedFrom=day, publishedTo=day, page=len(pages) + 1))
    if len(candidates) != 1:
        return dict(need=['target'], candidates=sorted(candidates))
    return dict(read='get_post', args=dict(postNumber=candidates.pop(), destinationId=destination))


def route(a, slug):
    match = LABELED.fullmatch(a.message.strip())
    if match:
        number = int(match[1])
        if a.postNumber is not None and number != a.postNumber:
            return dict(postNumber=None, need=['target'], read=None)
        a.postNumber = number
        if match[2]:
            a.incoming = 'yes'
    direct = slug[len(ROOT) + 1:]
    owner = a.owner
    if not owner:
        if direct == 'external' or a.intent == 'external':
            owner = 'external'
        elif direct == 'own' or a.today or a.postNumber or a.intent in MODES['own']:
            owner = 'own'
    target = a.postNumber if owner == 'own' else None
    outcome: dict = dict(postNumber=target, read=None, need=[])
    if a.ambiguous or (target is not None and not positive(target)):
        return dict(outcome, need=['target'])
    if a.today and a.intent != 'external' and owner == 'own' and a.connected and not target and direct != 'external':
        missing = [k for k in ('destinationId', 'zone') if not getattr(a, k)]
        if missing:
            return dict(outcome, need=missing)
        plan = today_plan(a.today, a.zone, a.destinationId, json.load(sys.stdin) if a.pages else [])
        if plan.get('read') != 'get_post':
            return dict(outcome, **plan)
        target = outcome['postNumber'] = plan['args']['postNumber']
        outcome['args'] = plan['args']
        a.published = True
    mode = a.intent
    if not mode:
        if a.incoming.strip() or direct == 'reply':
            mode = 'reply'
        elif owner == 'external':
            mode = 'external'
    if not mode or (direct and mode not in MODES[direct]) or (a.incoming.strip() and mode != 'reply'):
        return dict(outcome, need=['intent'])
    kind = next(k for k, modes in MODES.items() if mode in modes)
    if kind != 'reply' and kind != owner:
        return dict(outcome, need=['owner'])
    if a.published and mode == 'routed':
        return dict(outcome, need=['target'])
    if a.published and mode == 'first':
        mode = 'second'
    outcome.update(mode=mode, skill=ROOT + '-' + kind)
    if target and a.connected:
        outcome['read'] = 'get_post'
    elif mode == 'manage':
        if not a.connected:
            outcome['need'].append('connection')
        if not target:
            outcome['need'].append('postNumber')
    elif not (a.post.strip() or a.context_post.strip()):
        outcome['need'].append('post')
    if mode == 'reply' and not a.incoming.strip():
        outcome['need'].append('incoming')
    return outcome


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--message', default='', help='Optional labeled request only, never raw post text')
    parser.add_argument('--intent', choices=sum(MODES.values(), ()))
    parser.add_argument('--owner', choices=('own', 'external'))
    parser.add_argument('--today', help='Account-local date YYYY-MM-DD')
    parser.add_argument('--zone', help='Verified account IANA zone')
    parser.add_argument('--destinationId', type=int)
    parser.add_argument('--pages', action='store_true', help='Read normalized metadata pages from stdin')
    parser.add_argument('--postNumber', type=int)
    for flag in ('published', 'connected', 'ambiguous'):
        parser.add_argument('--' + flag, action='store_true')
    for field in ('incoming', 'post', 'context_post', 'firstComment'):
        parser.add_argument('--' + field, default='', help='Use yes for known nonempty text')
    print(json.dumps(route(parser.parse_args(), Path(__file__).resolve().parents[1].name)))

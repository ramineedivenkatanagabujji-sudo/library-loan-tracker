"""Local library loan tracker; Python standard library only."""
import argparse
import re
import sqlite3
from contextlib import closing


def validate(value):
    if not re.fullmatch(r'[A-Z0-9-]{1,20}', value):
        raise ValueError('IDs must contain 1–20 uppercase letters, digits or hyphens')
    return value


def run(db, action, book=None, member=None):
    if action not in ('borrow', 'return', 'list'):
        raise ValueError('Unknown action')
    if action != 'list':
        validate(book)
    if action == 'borrow':
        validate(member)
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute('CREATE TABLE IF NOT EXISTS loans (book TEXT PRIMARY KEY NOT NULL, member TEXT NOT NULL)')
        if action == 'borrow':
            try:
                conn.execute('INSERT INTO loans VALUES (?, ?)', (book, member))
            except sqlite3.IntegrityError as exc:
                raise ValueError('Book already on loan') from exc
            return f'Borrowed {book} by {member}'
        if action == 'return':
            if conn.execute('DELETE FROM loans WHERE book = ?', (book,)).rowcount != 1:
                raise ValueError('No active loan for book')
            return f'Returned {book}'
        return '\n'.join(f'{b} {m}' for b, m in conn.execute('SELECT book, member FROM loans ORDER BY book')) or 'No active loans'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', default='loans.db')
    sub = parser.add_subparsers(dest='action', required=True)
    borrow = sub.add_parser('borrow')
    borrow.add_argument('book')
    borrow.add_argument('member')
    sub.add_parser('return').add_argument('book')
    sub.add_parser('list')
    args = parser.parse_args()
    try:
        print(run(args.db, args.action, getattr(args, 'book', None), getattr(args, 'member', None)))
    except (ValueError, sqlite3.Error) as exc:
        parser.exit(1, f'Error: {exc}\n')


if __name__ == '__main__':
    main()

"""Compare a frozen NASA Exoplanet Archive extract to Gaia Table 10."""
import argparse
import csv
from decimal import Decimal
from io import StringIO
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

NAME = 'Gaia-14 AB b'
TAP = 'https://exoplanetarchive.ipac.caltech.edu/TAP/sync'
# Gaia Collaboration, Table 10, outer P in days and photocenter a_p in AU.
# Order within a triple is median, upper error, signed lower error.
PAPER = tuple(map(Decimal, ('1344','67','-42','0.0336','0.0034','-0.0024')))


def query(table, fields):
    """Read a single record from the public archive. Only used with --live."""
    sql = f"select {','.join(fields)} from {table} where pl_name='{NAME}'"
    if table == 'ps':
        sql += ' and default_flag=1'
    url = TAP + '?' + urlencode({'query':sql, 'format':'csv'})
    print(sql)
    with urlopen(url, timeout=25) as response:
        rows = list(csv.DictReader(StringIO(response.read().decode('utf-8-sig'))))
    if len(rows) != 1 or rows[0]['pl_name'] != NAME:
        raise ValueError('Expected one archive row. Review the archive manually.')
    return tuple(Decimal(rows[0][field]) for field in fields[1:])


def check(live=False):
    with Path(__file__).with_name('archive.csv').open() as f:
        header, *rows = csv.reader(f)
    if sorted(r[0] for r in rows) != ['ps', 'pscomppars']:
        raise ValueError('Expected both archive tables')
    for source, name, *data in rows:
        if name != NAME or tuple(map(Decimal,data)) != PAPER:
            raise ValueError('Snapshot and Gaia Table 10 disagree')
        if live and query(source, header[1:]) != PAPER:
            raise ValueError(f'{source} has changed. Compare the current row with archive.csv.')
        print(source, 'matches the period and photocenter triples')

    # Masses are in solar units, years are Julian years. See section 6.4.
    mass = 0.987 + 0.335 + 0.0194
    relative = (mass*(1344/365.25)**2)**(1/3)
    reflex = relative*0.0194/mass
    light = 0.894*reflex
    minimum = (0.920*(1302/365.25)**2)**(1/3)
    if not (2.6286 < relative < 2.6287 and minimum > 2.26 and 0.0312 < light < 0.0370):
        raise ArithmeticError('Check inputs and units')
    print(f'Approximate outer relative semimajor axis = {relative:.6f} AU')
    print(f'Inner pair reflex = {reflex:.6f} AU, estimated photocenter = {light:.6f} AU')
    print(f'Ratio to reported axis = {relative/0.0336:.3f}')
    print(f'Low-mass, short-period sensitivity check = {minimum:.4f} AU')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live', action='store_true', help='also query NASA/IPAC over HTTPS')
    check(parser.parse_args().live)

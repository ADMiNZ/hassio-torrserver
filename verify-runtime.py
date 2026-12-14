#!/usr/bin/env python3
"""Read-only smoke test of the formerly restricted web origins."""
import sys
import urllib.request

base = sys.argv[1].rstrip('/')
expected = 'MatriX.152.VME.HA.1'
with urllib.request.urlopen(base + '/echo', timeout=15) as response:
    version = response.read().decode().strip()
assert version == expected, version
hosts = ['abhq.ru', 'abmsx.tech', 'akter.black', 'bylampa.online',
         'lampa.click', 'lampa.land', 'lampa1.ru', 'line.pm', 'nnmtv.pw',
         'tvigl.info', 'uspeh.sbs', 'usph.xyz', 'xabb.ru']
for host in hosts:
    for header in ['Origin', 'Referer']:
        req = urllib.request.Request(base + '/settings', data=b'{"action":"get"}',
            headers={header: 'https://' + host, 'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=15) as response:
            assert response.status == 200
    print(host + ': Origin and Referer OK')
with urllib.request.urlopen(base + '/', timeout=15) as response:
    assert response.status == 200
    assert b'<html' in response.read().lower()
print('Server ' + version + ': 26 origin checks and web UI passed')

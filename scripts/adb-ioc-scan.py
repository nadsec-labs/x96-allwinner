#!/usr/bin/env python3
"""Read-only Android TV IOC triage. Python 3.9+, authorized ADB only."""
import argparse
import datetime as dt
import json
import pathlib
import re
import shlex
import subprocess
import sys

SOURCES = {
    'Corejava': 'https://github.com/DesktopECHO/T95-H616-Malware',
    'BADBOX': 'https://www.humansecurity.com/learn/blog/trojans-all-the-way-down-badbox-and-peachpit/',
    'Vo1d': 'https://github.com/DoctorWebLtd/malware-iocs/blob/master/Android.Vo1d/README.adoc',
    'BB2DOOR': 'https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-2-0/',
    'BADBOX3': 'https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-3-0-hides-the-largest-ad-fraud-operation-ever-disclosed-inside-infected-tv-boxes/',
}
PATHS = {
    'Corejava': ['/data/system/Corejava', '/data/system/shared_prefs/open_preference.xml'],
    'Vo1d': ['/system/xbin/vo1d', '/system/xbin/wd', '/system/bin/debuggerd_real', '/data/google/daemon'],
    'BB2DOOR': ['/data/.p.jar', '/data/.q.jar', '/data/.p.oat', '/data/.q.oat'],
}
DOMAINS = {
    'Corejava': ['ycxrldow.com', 'adc.flyermobi.com'],
    'BADBOX': ['cbphe.com', 'cbpheback.com', 'ycxrl.com', 'dcylog.com', 'flyermobi.com', 'peonyfast.com', 'pro.qazwsxedc.xyz'],
    'Vo1d': ['meiboot.com', 'bitemores.com', '6f33933ce4a5c0e1b32fea736a61351a.com', 'catmos99.com'],
    'BB2DOOR': ['catmore88.com', 'ipmoyu.com'],
    'BADBOX3': ['drgdj.top', 'api.pixelpioneerss.com', 'bur.thedynamicleap.com', 'adv.speed25.top', 'ad3g.com', 'moyu88.xyz', 'ziyemy.shop', 'terrtest.oss-cn-hangzhou.aliyuncs.com', 'api.shzhtxcz.com', 'pxyedge.com'],
}
IPS = {'Corejava': ['128.199.97.77'], 'BADBOX3': ['47.113.90.237', '39.108.226.196', '47.106.197.183', '129.227.67.234', '128.14.141.107', '128.14.201.106', '128.14.207.34', '128.14.207.18', '107.151.239.17', '107.151.248.132', '128.14.209.54', '128.14.210.58', '128.14.211.172', '165.154.199.119', '165.154.202.29', '165.154.239.242', '165.154.254.58', '199.190.45.202', '23.251.108.30', '80.209.241.40']}
PACKAGES = {'BADBOX': ['app.cobo.launcher', 'com.xz.haiyouxiwang.goo', 'imoblife.androidsensorbox', 'com.bj.zhetengjiuyouqian.goo', 'com.yg.starcleaner', 'imoblife.batterybooster'], 'Vo1d': ['com.google.android.services'], 'BADBOX3': ['com.android.systemsafe']}
SHA256 = {'16fa214e683d9a455ce3f71983fc357e7b7777b78528c23d143797dcf5803088': 'Corejava'}
SHA1 = {x: 'Vo1d' for x in '''f3732871371819532416cf2ec03ea103a3d61802 637c491d29eb87a30d22a7db1ccb38ad447c8de8 42def5b7eb8b1bcc727739cca98efe42c022a3f6 8399c41b0d24c30391d7fba6b634ba29c0440007 e5b16486eebd6c6f7c45197f530e854a4f1373dd 51bd967bd7d59a8a9db8083094603a9d10e61ded 0b3c8113e996ac4e08552761731f9f97b8f0f6a2 0d51c034a6deda4d2db21c5852b8ceb8a1e1c68b 9dcc109ac2c5f873ece422aed0687ba21d594e9b e5406ae7482c0062cedafbd118a493ab8b7fe530 e34c6a13ccbecf7560d4cb8a32872b8aabd5f8db 3e21821a1e6edb684f3931d685b908d4a8df3f19 b1cf85aaf1a355677534ea12c19b034c656804ec ed975255eba30345de74936e24b9b3090f26ed7e 3ce81fbb1d968e01e970c4c673a7eeb61c247c85 0c7f9f33a40a6028dbef416b2385876c87f1bd48 6e06d0decf5e211183a751b206dd533f91c13b22'''.split()}
HASH_PATHS = ['/system/lib/libandroid_runtime.so', '/system/lib64/libandroid_runtime.so', '/system/xbin/vo1d', '/system/xbin/wd', '/data/google/daemon', '/system/bin/debuggerd', '/system/bin/debuggerd_real', '/system/bin/install-recovery.sh', '/system/xbin/daemonsu']
ERROR = re.compile(r'permission denied|operation not permitted|not found|inaccessible|unknown option|not supported|cannot access', re.I)


def match_network(text, indicator, ip=False):
    # Match DNS names or subdomains, not arbitrary substrings or lookalikes.
    chars = r'0-9.' if ip else r'a-zA-Z0-9_-'
    tail = r'0-9.' if ip else r'a-zA-Z0-9_.-'
    return bool(re.search(r'(?<![' + chars + r'])' + re.escape(indicator) + r'(?![' + tail + r'])', text, re.I))


def run(cmd, timeout=30):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except (OSError, subprocess.TimeoutExpired) as e:
        return 125, '', str(e)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--serial', required=True, help='Exact serial from adb devices; no discovery or connection')
    ap.add_argument('--out', type=pathlib.Path, required=True, help='New local JSON report path')
    ap.add_argument('--network-log', type=pathlib.Path, action='append', default=[], help='Optional local plain-text DNS/firewall log; repeatable')
    args = ap.parse_args()
    if args.out.exists():
        ap.error('Output already exists; choose a fresh report path')
    base = ['adb', '-s', args.serial]
    rc, out, err = run(base + ['get-state'])
    if rc or out.strip() != 'device':
        print('ADB target unavailable or unauthorized.', file=sys.stderr)
        return 2
    report = {'schema': 1, 'ioc_snapshot': '2026-12-09', 'utc': dt.datetime.now(dt.timezone.utc).isoformat(), 'sources': SOURCES, 'findings': [], 'checks': [], 'hashes': [], 'device': {}, 'limitations': ['Selected public IOC subset only', 'ADB shell visibility depends on permissions and SELinux', 'Network matches are not proof of a successful C2 session', 'A compromised OS may falsify collection results']}
    def finding(family, kind, value, confidence, location):
        item = {'family': family, 'type': kind, 'indicator': value, 'confidence': confidence, 'location': location, 'source': SOURCES[family]}
        if item not in report['findings']:
            report['findings'].append(item)
    def shell(label, command, timeout=30):
        rc, data, err = run(base + ['shell', command], timeout)
        status = 'OK' if rc == 0 and not ERROR.search(err + '\n' + data[:300]) else 'UNKNOWN'
        report['checks'].append({'check': label, 'status': status, 'returncode': rc})
        return status, data
    status, sdk = shell('android_sdk', 'getprop ro.build.version.sdk')
    if status != 'OK' or not sdk.strip().isdigit():
        print('Target is not a verified Android ADB environment.', file=sys.stderr)
        return 2
    report['device']['sdk'] = sdk.strip()
    for key in ['ro.product.model', 'ro.board.platform', 'ro.build.version.release', 'ro.build.version.security_patch', 'ro.build.tags', 'ro.build.type', 'ro.debuggable', 'service.adb.tcp.port', 'ro.adb.secure']:
        status, val = shell(key, 'getprop ' + key)
        report['device'][key] = val.strip() if status == 'OK' else None
    status, val = shell('shell_identity', 'id')
    report['device']['shell_identity'] = val.strip() if status == 'OK' else None
    status, val = shell('selinux', 'getenforce')
    report['device']['selinux'] = val.strip() if status == 'OK' else None
    for family, paths in PATHS.items():
        for path in paths:
            rc, val, err = run(base + ['shell', 'ls -ld ' + shlex.quote(path)])
            # Missing protected paths are inconclusive unless the parent is listable.
            if rc == 0 and val.strip() and not ERROR.search(val + err):
                state = 'PRESENT'
                finding(family, 'path', path, 'medium', 'filesystem')
            else:
                parent = str(pathlib.PurePosixPath(path).parent)
                prc, pv, pe = run(base + ['shell', 'ls -a ' + shlex.quote(parent)])
                names = {x.strip() for x in pv.splitlines()}
                state = 'NOT_OBSERVED' if prc == 0 and not ERROR.search(pv + pe) and pathlib.PurePosixPath(path).name not in names else 'UNKNOWN'
            report['checks'].append({'check': path, 'status': state})
    status, data = shell('packages', 'pm list packages')
    if status == 'OK':
        packages = {line.strip().removeprefix('package:') for line in data.splitlines() if line.startswith('package:')}
        for family, names in PACKAGES.items():
            for name in names:
                if name in packages:
                    finding(family, 'package', name, 'medium', 'package inventory')
    for path in HASH_PATHS:
        for algorithm, known in [('sha256', SHA256), ('sha1', SHA1)]:
            status, data = shell(algorithm + ':' + path, algorithm + 'sum ' + shlex.quote(path))
            m = re.match(r'^([0-9a-fA-F]{' + str(64 if algorithm == 'sha256' else 40) + r'})\s', data)
            if status == 'OK' and m:
                digest = m.group(1).lower()
                report['hashes'].append({'path': path, 'algorithm': algorithm, 'digest': digest})
                if digest in known:
                    finding(known[digest], 'known_sample_hash', digest, 'high', path)
    def scan_text(label, data):
        for family, indicators in DOMAINS.items():
            for value in indicators:
                if match_network(data, value):
                    finding(family, 'domain_reference', value, 'medium', label)
        for family, indicators in IPS.items():
            for value in indicators:
                if match_network(data, value, ip=True):
                    finding(family, 'ip_reference', value, 'medium', label)
    for label, command in [('processes', 'ps -A'), ('logcat', 'logcat -d -t 2000'), ('sockets', 'ss -tunap'), ('network_fallback', 'netstat -an')]:
        status, data = shell(label, command, 45)
        if status == 'OK':
            scan_text(label, data)
            if label == 'processes' and re.search(r'(?:^|[/\s])vo1d(?:\s|$)', data, re.M):
                finding('Vo1d', 'process_name', 'vo1d', 'medium', label)
            if label == 'logcat' and any(x in data for x in ('runCoreJar', 'system@framework@xlogd.jar@classes.jar')):
                finding('Corejava', 'runtime_marker', 'Corejava native marker', 'medium', label)
    # Read-only search of selected installed library names, never execute them.
    status, data = shell('native_library_inventory', 'find /system /vendor /product -name libanl.so 2>/dev/null', 60)
    if status == 'OK':
        for path in data.splitlines():
            if path.strip().endswith('/libanl.so'):
                finding('BB2DOOR', 'library_name', 'libanl.so', 'low', path.strip())
    for i, path in enumerate(args.network_log):
        label = 'external_network_log_' + str(i + 1)
        try:
            # Bounded collection: line by line, no network or external lookup.
            with path.open(encoding='utf-8', errors='replace') as f:
                for line in f:
                    scan_text(label, line)
            report['checks'].append({'check': label, 'status': 'OK'})
        except OSError:
            report['checks'].append({'check': label, 'status': 'UNKNOWN'})
    report['result'] = 'MATCHES_FOUND' if report['findings'] else 'NO_MATCH_OBSERVED'
    report['coverage'] = 'PARTIAL' if any(x['status'] == 'UNKNOWN' for x in report['checks']) else 'SELECTED_CHECKS_COMPLETED'
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('x', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
        f.write('\n')
    print(report['result'], '|', report['coverage'], '|', len(report['findings']), 'finding(s)')
    return 1 if report['findings'] else 0


if __name__ == '__main__':
    sys.exit(main())

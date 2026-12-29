#!/usr/bin/env python3
"""Save the accumulated spectrum of a Radiacode over Bluetooth. Reads only: nothing is reset or erased.
No phone may hold the device (quit the Radiacode app first).
  uv run --with bleak python tools/read_radiacode.py data/my-glass start      ... measure ...
  uv run --with bleak python tools/read_radiacode.py data/my-glass end
Protocol after cdump/radiacode (MIT), https://github.com/cdump/radiacode"""
import asyncio, pathlib, struct, sys, time
from bleak import BleakClient, BleakScanner
W, N = 'e63215e6-7003-49d8-96b0-b024798fb901', 'e63215e7-7003-49d8-96b0-b024798fb901'

async def main(path):
    dev = await BleakScanner.find_device_by_filter(lambda d, a: (a.local_name or d.name or '').lower().startswith('radiacode'), timeout=25)
    if not dev: sys.exit('Radiacode not found - is a phone holding it?')
    async with BleakClient(dev, timeout=20) as c:
        buf, done, seq = bytearray(), asyncio.Event(), 0
        def got(_, d):
            buf.extend(d)
            if len(buf) >= 4 and len(buf) >= 4 + struct.unpack_from('<I', buf)[0]: done.set()
        await c.start_notify(N, got)
        async def ask(cmd, args):
            nonlocal seq
            body = struct.pack('<HBB', cmd, 0, 0x80 + seq % 32) + args; seq += 1
            q = struct.pack('<I', len(body)) + body; buf.clear(); done.clear()
            for i in range(0, len(q), 18): await c.write_gatt_char(W, q[i:i + 18], response=False)
            await asyncio.wait_for(done.wait(), 12)
            assert buf[4:8] == body[:4], 'unexpected reply'
            return bytes(buf)
        await ask(0x0007, bytes.fromhex('01ff12ff'))
        path.write_bytes(await ask(0x0826, struct.pack('<I', 0x200))); print(time.strftime('%T'), path)

if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[2] not in ('start', 'end'): sys.exit(__doc__)
    path = pathlib.Path(f'{sys.argv[1]}-{sys.argv[2]}.bin')
    if path.exists(): sys.exit(f'{path} already exists')
    asyncio.run(main(path))

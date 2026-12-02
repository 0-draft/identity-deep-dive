#!/usr/bin/env python3
"""Lab 3, case 7 continued: present a 600 s access token (aud B, client
at-mapper-long) to realm b after the identity provider's default maximum
assertion expiration (300 s) has passed since its iat.

Two tokens are issued at the start. The first is presented right away (the
case 7 result), the second only after 305 s. Takes about five minutes.
Needs `setup.py` first.

Usage: python3 -I lab3_lifetime_wait.py
"""

import importlib.util
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("kc", os.path.join(HERE, "kc.py"))
kc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kc)

WAIT = 305


def main():
    rd = kc.Redactor()
    tally = kc.Tally()
    kc.banner("Lab 3, case 7 continued: a 600 s access token presented after 300 s")
    toks = []
    for n in (1, 2):
        print(f"\n  password grant, client at-mapper-long (token {n}):")
        s, j = kc.user_password("a", "at-mapper-long")
        toks.append(kc.show_response(rd, s, j))
    print("\n  token 1 presented to realm b right away:")
    s, j = kc.jwt_bearer("b", toks[0])
    kc.show_response(rd, s, j)
    tally.add("token 1 at B, age < 5 s", s, j)
    print(f"\n  waiting {WAIT} s")
    time.sleep(WAIT)
    print(f"  token 2 presented to realm b {WAIT} s after issue (exp is iat + 600):")
    s, j = kc.jwt_bearer("b", toks[1])
    kc.show_response(rd, s, j)
    tally.add(f"token 2 at B, age {WAIT} s", s, j)
    tally.show()


if __name__ == "__main__":
    main()

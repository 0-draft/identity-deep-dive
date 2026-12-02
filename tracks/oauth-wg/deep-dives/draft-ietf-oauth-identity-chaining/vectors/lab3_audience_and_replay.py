#!/usr/bin/env python3
"""Lab 3: a grant with two audiences (B and C) against single-audience grants,
cross-server replay and double replay, compared with Sections 2.3.3 and 5.5.

Needs `setup.py` first. Grants come from realm a's token exchange (te-client),
as in Lab 1 case 0. Realms b and c both trust realm a.

Cases:
  1  single-audience grant for B: at B, at B again, then at C
  2  a fresh single-audience grant for B: at C first, then at B
  3  two-audience grants (audience B and C): a fresh one at B, a fresh one at C
  4  single-audience grants for C: a fresh one at B, a fresh one at C
  5  realm c's identity provider switched to "Allow assertion reuse"
     (jwtAuthorizationGrantAssertionReuseAllowed=true): a grant for C at C
     three times; the setting is switched back afterwards
  6  the access token realm b issued in case 1a, presented to realm c
  7  lifetime: access token from at-mapper-long (aud B, 600 s) at B, against the
     identity provider's default maximum assertion expiration (300 s)

Usage: python3 -I lab3_audience_and_replay.py
"""

import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("kc", os.path.join(HERE, "kc.py"))
kc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kc)

rd = kc.Redactor()
tally = kc.Tally()
B, C = kc.iss("b"), kc.iss("c")


def present(case, realm, jwt):
    print(f"  present to realm {realm}:")
    s, j = kc.jwt_bearer(realm, jwt)
    tok = kc.show_response(rd, s, j)
    tally.add(case, s, j)
    return tok


def grant(subject, label, **extra):
    print(f"  token exchange, client te-client, {label}:")
    s, j = kc.exchange(subject, **extra)
    return kc.show_response(rd, s, j)


def set_reuse(realm, value):
    t = kc.admin_token()
    url = f"{kc.BASE}/admin/realms/{realm}/identity-provider/instances/a"
    s, rep, _ = kc.http("GET", url, token=t)
    rep["config"]["jwtAuthorizationGrantAssertionReuseAllowed"] = value
    s2, _, _ = kc.http("PUT", url, data=rep, token=t)
    print(f"  admin: realm {realm} idp a jwtAuthorizationGrantAssertionReuseAllowed={value} -> HTTP {s2}")


def main():
    kc.banner("Lab 3: audiences, cross-server replay and double replay")
    print("\n  subject token (password grant, client te-client):")
    s, j = kc.user_password("a", "te-client")
    subject = kc.show_response(rd, s, j)

    print("\n[1] single-audience grant for B, used at B first")
    g = grant(subject, f"scope=access-b, audience={B}", scope="access-b", audience=B)
    tok_b = present("1a grant(B) at B", "b", g)
    present("1b grant(B) at B again", "b", g)
    present("1c grant(B) at C after use at B", "c", g)

    print("\n[2] a fresh single-audience grant for B, presented at C first")
    g = grant(subject, f"scope=access-b, audience={B}", scope="access-b", audience=B)
    present("2a grant(B) at C", "c", g)
    present("2b same grant(B) at B after the failure at C", "b", g)

    print("\n[3] two-audience grants for B and C (a fresh grant for each server)")
    for n, realm in (("3a", "b"), ("3b", "c")):
        g = grant(subject, f"scope=access-b access-c, audience={B}, audience={C}",
                  scope="access-b access-c", audience=[B, C])
        present(f"{n} grant(B,C) at {realm.upper()}", realm, g)

    print("\n[4] single-audience grants for C (a fresh grant for each server)")
    for n, realm in (("4a", "b"), ("4b", "c")):
        g = grant(subject, f"scope=access-c, audience={C}", scope="access-c", audience=C)
        present(f"{n} grant(C) at {realm.upper()}", realm, g)

    print("\n[5] assertion reuse allowed at realm c")
    set_reuse("c", "true")
    try:
        g4 = grant(subject, f"scope=access-c, audience={C}", scope="access-c", audience=C)
        for i in (1, 2, 3):
            present(f"5 grant(C) at C, reuse allowed, use {i}", "c", g4)
    finally:
        set_reuse("c", "false")

    print("\n[6] the access token realm b issued in case 1a, presented to realm c")
    present("6 b-issued access token at C", "c", tok_b)

    print("\n[7] lifetime: password grant, client at-mapper-long (600 s, aud B)")
    s, j = kc.user_password("a", "at-mapper-long")
    long_tok = kc.show_response(rd, s, j)
    present("7 600 s access token (aud B) at B", "b", long_tok)

    tally.show()


if __name__ == "__main__":
    main()

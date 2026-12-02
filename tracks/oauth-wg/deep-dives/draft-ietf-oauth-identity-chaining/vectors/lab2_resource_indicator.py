#!/usr/bin/env python3
"""Lab 2: can a client in realm a obtain a token whose aud is realm b by
sending `resource` (RFC 8707), in an ordinary token request or in the token
exchange request of Section 2.3.1?

Needs `setup.py` first. Every token that carries no aud naming B is still
presented to realm b, to show what the receiving side does with it.

Cases:
  1  password grant, client rfc8707, resource = B's issuer
  2  same, resource = B's token endpoint
  3  authorization code flow (no browser): resource = B's issuer in the
     authorization request and in the token request
  4  token exchange, resource = B's issuer, no audience, no scope
  5  token exchange, resource = B's issuer, scope access-b
  6  token exchange, neither resource nor audience (Section 2.3.1 requires one)
  7  token exchange, resource = an unknown URI (Section 2.3.2: MUST deny)
  8  token exchange, audience = B's issuer without scope access-b
  9  token exchange, audience = B's issuer and resource = C's issuer, scopes
     access-b and access-c

Usage: python3 -I lab2_resource_indicator.py
"""

import importlib.util
import os
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("kc", os.path.join(HERE, "kc.py"))
kc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kc)

rd = kc.Redactor()
tally = kc.Tally()
B, C = kc.iss("b"), kc.iss("c")


def present(case, jwt):
    print("  present to realm b as jwt-bearer assertion:")
    s, j = kc.jwt_bearer("b", jwt)
    kc.show_response(rd, s, j)
    tally.add(f"{case} -> b", s, j)


def issued(case, s, j):
    tally.add(f"{case} at a", s, j, ok="200, token issued")
    return kc.show_response(rd, s, j)


def main():
    kc.banner("Lab 2: RFC 8707 resource in realm a token requests")

    for n, res in (("1", B), ("2", kc.token_endpoint("b"))):
        print(f"\n[{n}] password grant, client rfc8707, resource={res}:")
        t = issued(f"{n} password resource", *kc.user_password("a", "rfc8707", resource=res))
        present(n, t)

    print(f"\n[3] authorization code flow, client rfc8707, resource={B} in both requests:")
    url, status, loc = kc.authorize("a", "rfc8707", {"resource": B})
    print(f"  authorization request carries resource: {'resource=' in url}; login POST -> {status}")
    q = urllib.parse.parse_qs(urllib.parse.urlparse(loc).query) if loc else {}
    print(f"  redirect carries: {sorted(q)}")
    s, j = kc.token("a", {"grant_type": "authorization_code", "client_id": "rfc8707", "client_secret": kc.SECRET,
                          "code": q["code"][0], "redirect_uri": kc.REDIRECT, "resource": B})
    t = issued("3 auth code resource", s, j)
    present("3", t)

    print("\n  subject token for the token exchange cases (password grant, client te-client):")
    s, j = kc.user_password("a", "te-client")
    subject = kc.show_response(rd, s, j)

    for n, extra in (("4", {"resource": B}),
                     ("5", {"resource": B, "scope": "access-b"}),
                     ("6", {}),
                     ("7", {"resource": "https://unknown.example/as"}),
                     ("8", {"audience": B}),
                     ("9", {"audience": B, "resource": C, "scope": "access-b access-c"})):
        shown = ", ".join(f"{k}={v}" for k, v in extra.items()) or "no resource, no audience"
        print(f"\n[{n}] token exchange, client te-client, {shown}:")
        s, j = kc.exchange(subject, **extra)
        t = issued(f"{n} token exchange", s, j)
        if t and n in ("4", "5", "9"):
            present(n, t)

    tally.show()


if __name__ == "__main__":
    main()

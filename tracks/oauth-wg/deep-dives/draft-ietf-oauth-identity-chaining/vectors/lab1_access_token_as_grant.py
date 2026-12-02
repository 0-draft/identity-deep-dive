#!/usr/bin/env python3
"""Lab 1: can an ordinary access token (or ID token) from realm a, whose aud
names realm b, be presented to realm b as a jwt-bearer assertion?

Reproduces the test in the OAuth list message of 1 December 2026 on Keycloak
26.8.2, and adds cases the message did not cover. Needs `setup.py` first.

Cases (every token from realm a is presented to realm b's token endpoint with
grant_type jwt-bearer by b-client):
  0  baseline: the chaining path in Keycloak's guide (password grant for
     te-client, then token exchange with scope access-b and audience = B's issuer);
     the same exchange is also tried with requested_token_type ...:jwt
  1  at-mapper: password grant, typ at+jwt, aud = B's issuer (audience mapper)
  2  jwt-mapper: same, Keycloak's default typ JWT
  3  at-plain: password grant, typ at+jwt, no aud
  4  at-mapper-full / jwt-mapper-full: as 1 and 2 with full scope allowed, so
     the token also carries aud "account"
  5  jwt-mapper-tokenep: aud = B's token endpoint URL
  6  ID token issued to the client named by B's issuer (aud = B's issuer)
Then the baseline grant and the case 2 token are compared field by field.

Usage: python3 -I lab1_access_token_as_grant.py
"""

import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("kc", os.path.join(HERE, "kc.py"))
kc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kc)

rd = kc.Redactor()
tally = kc.Tally()
B = kc.iss("b")


def present(case, jwt):
    print(f"  present to realm b as jwt-bearer assertion (client b-client):")
    s, j = kc.jwt_bearer("b", jwt)
    kc.show_response(rd, s, j)
    tally.add(case, s, j)


def main():
    kc.banner("Lab 1: access tokens from realm a presented to realm b as jwt-bearer assertions")

    print("\n[0] baseline: token exchange in realm a, then jwt-bearer at realm b")
    print("  password grant, client te-client:")
    s, j = kc.user_password("a", "te-client")
    subject = kc.show_response(rd, s, j)
    print(f"  token exchange, client te-client, scope=access-b, audience={B}:")
    s, j = kc.exchange(subject, scope="access-b", audience=B)
    grant = kc.show_response(rd, s, j)
    present("0 token-exchange grant (typ JWT, aud B)", grant)
    print(f"  token exchange again, requested_token_type={kc.JWT_TYPE} (the issued_token_type of -17 Figure 3):")
    s, j = kc.exchange(subject, scope="access-b", audience=B, requested_token_type=kc.JWT_TYPE)
    kc.show_response(rd, s, j)

    tokens = {}
    for n, client, label in (
            ("1", "at-mapper", "at+jwt, aud B issuer (mapper)"),
            ("2", "jwt-mapper", "JWT, aud B issuer (mapper)"),
            ("3", "at-plain", "at+jwt, no aud"),
            ("4a", "at-mapper-full", "at+jwt, aud [B issuer, account]"),
            ("4b", "jwt-mapper-full", "JWT, aud [B issuer, account]"),
            ("5", "jwt-mapper-tokenep", "JWT, aud B token endpoint")):
        print(f"\n[{n}] password grant, client {client}:")
        s, j = kc.user_password("a", client)
        tokens[n] = kc.show_response(rd, s, j)
        present(f"{n} access token {label}", tokens[n])

    print(f"\n[6] password grant with scope openid, client {B} (the client that stands for B in realm a):")
    s, j = kc.user_password("a", B, scope="openid")
    kc.show_response(rd, s, j)
    idt = j["id_token"]
    kc.show_jwt(rd, "id_token", idt, kc.CLAIMS)
    present("6 ID token (aud B issuer)", idt)

    print("\n[compare] baseline grant (case 0) vs access token from jwt-mapper (case 2):")
    (gh, gp), (th, tp) = kc.decode(grant), kc.decode(tokens["2"])
    print(f"  header keys   grant {sorted(gh)}  token {sorted(th)}")
    print(f"  header typ    grant {gh.get('typ')!r}  token {th.get('typ')!r}")
    print(f"  payload typ   grant {gp.get('typ')!r}  token {tp.get('typ')!r}")
    print(f"  aud           grant {gp.get('aud')!r}  token {tp.get('aud')!r}")
    print(f"  only in grant {sorted(set(gp) - set(tp))}")
    print(f"  only in token {sorted(set(tp) - set(gp))}")
    print(f"  jti prefix    grant {gp['jti'].split(':')[0]!r}  token {tp['jti'].split(':')[0]!r}")
    print(f"  same kid      {gh.get('kid') == th.get('kid')}")

    tally.show()
    accepted = sum(1 for _, o in tally.rows if o == "accepted")
    print(f"\nlab1: {accepted} of {len(tally.rows)} presentations accepted by realm b")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Create realms a, b and c on a local Keycloak 26.8.2 through the admin REST API.

Realm a is trust domain A. Realms b and c are trust domains B and C; each trusts
realm a as an OpenID Connect identity provider with the JWT Authorization Grant
switched on, and has one confidential client allowed to use that provider. One
user, alice, exists in all three realms; in b and c she is linked to her realm-a
user id, so the receiving server can resolve the assertion's sub (Section 2.4.2).

Realm a clients:
  http://.../realms/b, http://.../realms/c   clients that stand for B and C, so
                                              an audience mapper and the token
                                              exchange `audience` can name them
  te-client      standard token exchange on; optional scopes access-b, access-c
                 (each adds B's or C's issuer to aud)
  at-mapper      audience mapper adding B's issuer; header typ at+jwt (RFC 9068)
  jwt-mapper     same mapper; Keycloak's default header typ JWT
  at-plain       no mapper; header typ at+jwt
  at-mapper-full, jwt-mapper-full   as at-mapper / jwt-mapper but with
                 full scope allowed (Keycloak's default for a new client)
  jwt-mapper-tokenep  audience mapper adding B's token endpoint URL (custom
                 audience); header typ JWT
  at-mapper-long like at-mapper, with a 600 s access token lifespan (Lab 3)
  rfc8707        no mapper; header typ at+jwt; standard flow and direct grants;
                 used to send `resource` (Lab 2)
The client named by B's issuer has standard flow (as in Keycloak's chaining
guide) and, for Lab 1 only, direct access grants, so the lab can obtain an ID
token whose aud is B's issuer without a browser.
Every realm-a client except te-client has full scope allowed off unless its name
ends in -full; te-client keeps the default (on).

Re-running deletes and recreates the three realms. Secrets are throwaway values.

Usage: python3 -I setup.py
"""

import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("kc", os.path.join(HERE, "kc.py"))
kc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kc)

T = kc.admin_token()
ADMIN = f"{kc.BASE}/admin/realms"


def call(method, path, data=None, ok=(200, 201, 204)):
    s, j, h = kc.http(method, f"{ADMIN}{path}", data=data, token=T)
    if s not in ok:
        sys.exit(f"{method} {path} -> {s} {j}")
    return s, j, h


def created_id(h):
    return h["Location"].rstrip("/").rsplit("/", 1)[1]


def audience_mapper(name, aud, custom=False):
    key = "included.custom.audience" if custom else "included.client.audience"
    return {"name": name, "protocol": "openid-connect", "protocolMapper": "oidc-audience-mapper",
            "config": {key: aud, "access.token.claim": "true",
                       "id.token.claim": "false", "introspection.token.claim": "true"}}


def client(realm, client_id, *, attrs=None, mappers=None, full_scope=True, direct=True, redirect=None):
    rep = {"clientId": client_id, "enabled": True, "protocol": "openid-connect",
           "publicClient": False, "secret": kc.SECRET, "standardFlowEnabled": bool(redirect),
           "redirectUris": [redirect] if redirect else [],
           "directAccessGrantsEnabled": direct, "serviceAccountsEnabled": False,
           "fullScopeAllowed": full_scope, "attributes": attrs or {},
           "protocolMappers": mappers or []}
    _, _, h = call("POST", f"/{realm}/clients", rep)
    return created_id(h)


def user(realm):
    rep = {"username": kc.USER, "enabled": True, "email": "alice@a.example", "emailVerified": True,
           "firstName": "Alice", "lastName": "Lab",
           "credentials": [{"type": "password", "value": kc.USER_PASSWORD, "temporary": False}]}
    _, _, h = call("POST", f"/{realm}/users", rep)
    return created_id(h)


def realm(name):
    call("DELETE", f"/{name}", ok=(204, 404))
    call("POST", "", {"realm": name, "enabled": True})


def main():
    import platform
    print(f"python {platform.python_version()}")
    print(f"keycloak base: {kc.BASE}")
    s, info, _ = kc.http("GET", f"{kc.BASE}/admin/serverinfo", token=T)
    print(f"server version: {info['systemInfo']['version']}")
    feats = {f["name"]: f for f in info["features"]}
    for name in ("JWT_AUTHORIZATION_GRANT", "TOKEN_EXCHANGE_STANDARD_V2", "TOKEN_EXCHANGE", "IDENTITY_ASSERTION_JWT"):
        f = feats.get(name, {})
        print(f"feature {name}: type={f.get('type')} enabled={f.get('enabled')}")

    # Trust domain A
    realm("a")
    iss_b, iss_c = kc.iss("b"), kc.iss("c")
    for target in ("b", "c"):
        client("a", kc.iss(target), direct=(target == "b"),
               redirect=f"{kc.iss(target)}/broker/a/endpoint/*")
        _, _, h = call("POST", "/a/client-scopes", {
            "name": f"access-{target}", "protocol": "openid-connect",
            "attributes": {"include.in.token.scope": "true", "display.on.consent.screen": "false"},
            "protocolMappers": [audience_mapper(f"{target}-audience", kc.iss(target))]})
    scopes = {s["name"]: s["id"] for s in call("GET", "/a/client-scopes")[1]}
    te = client("a", "te-client", attrs={"standard.token.exchange.enabled": "true"})
    for target in ("b", "c"):
        call("PUT", f"/a/clients/{te}/optional-client-scopes/{scopes['access-' + target]}")
    rfc9068 = {"access.token.header.type.rfc9068": "true"}
    client("a", "at-mapper", attrs=rfc9068, mappers=[audience_mapper("b-audience", iss_b)], full_scope=False)
    client("a", "jwt-mapper", mappers=[audience_mapper("b-audience", iss_b)], full_scope=False)
    client("a", "at-plain", attrs=rfc9068, full_scope=False)
    client("a", "at-mapper-full", attrs=rfc9068, mappers=[audience_mapper("b-audience", iss_b)])
    client("a", "jwt-mapper-full", mappers=[audience_mapper("b-audience", iss_b)])
    client("a", "jwt-mapper-tokenep", full_scope=False,
           mappers=[audience_mapper("b-token-endpoint", kc.token_endpoint("b"), custom=True)])
    client("a", "at-mapper-long", attrs=dict(rfc9068, **{"access.token.lifespan": "600"}),
           mappers=[audience_mapper("b-audience", iss_b)], full_scope=False)
    client("a", "rfc8707", attrs=rfc9068, full_scope=False, redirect=kc.REDIRECT)
    alice_a = user("a")
    print("realm a: clients", sorted(c["clientId"] for c in call("GET", "/a/clients")[1]
                                     if not c["clientId"].endswith(("-cli", "account", "account-console", "broker",
                                                                     "realm-management", "security-admin-console"))))

    # Trust domains B and C
    for name in ("b", "c"):
        realm(name)
        a = kc.iss("a")
        call("POST", f"/{name}/identity-provider/instances", {
            "alias": "a", "providerId": "oidc", "enabled": True,
            "config": {"issuer": a, "useJwksUrl": "true", "validateSignature": "true",
                       "jwksUrl": f"{a}/protocol/openid-connect/certs",
                       "authorizationUrl": f"{a}/protocol/openid-connect/auth",
                       "tokenUrl": f"{a}/protocol/openid-connect/token",
                       "clientId": kc.iss(name), "clientSecret": kc.SECRET,
                       "clientAuthMethod": "client_secret_post",
                       "jwtAuthorizationGrantEnabled": "true"}})
        client(name, f"{name}-client", direct=False, attrs={
            "oauth2.jwt.authorization.grant.enabled": "true",
            "oauth2.jwt.authorization.grant.idp": "a"})
        uid = user(name)
        call("POST", f"/{name}/users/{uid}/federated-identity/a",
             {"identityProvider": "a", "userId": alice_a, "userName": kc.USER})
        idp = call("GET", f"/{name}/identity-provider/instances/a")[1]["config"]
        shown = {k: idp.get(k) for k in ("issuer", "jwksUrl", "jwtAuthorizationGrantEnabled",
                                         "jwtAuthorizationGrantAssertionReuseAllowed",
                                         "jwtAuthorizationGrantMaxAllowedAssertionExpiration")}
        print(f"realm {name}: idp a config {json.dumps(shown, sort_keys=True)}")
        print(f"realm {name}: client {name}-client (jwt grant on, idp a); user alice linked to realm a user id")
    print("setup done")


if __name__ == "__main__":
    main()

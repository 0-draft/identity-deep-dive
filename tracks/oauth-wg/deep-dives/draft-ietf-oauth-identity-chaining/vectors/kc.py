"""Shared helpers for the Keycloak identity-chaining labs (Python stdlib only).

Every lab script loads this file by path, so `python3 -I <script>` works.
The Keycloak base URL comes from KC_BASE (default http://localhost:18180).
All secrets here are throwaway lab values for a local start-dev container.
"""

import base64
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request

BASE = os.environ.get("KC_BASE", "http://localhost:18180")
ADMIN_USER = "admin"
ADMIN_PASSWORD = "lab-admin"
SECRET = "lab-secret"          # every confidential client in the lab uses this
USER = "alice"
USER_PASSWORD = "lab-alice"

JWT_BEARER = "urn:ietf:params:oauth:grant-type:jwt-bearer"
TOKEN_EXCHANGE = "urn:ietf:params:oauth:grant-type:token-exchange"
AT_TYPE = "urn:ietf:params:oauth:token-type:access_token"
JWT_TYPE = "urn:ietf:params:oauth:token-type:jwt"


def iss(realm):
    return f"{BASE}/realms/{realm}"


def token_endpoint(realm):
    return f"{iss(realm)}/protocol/openid-connect/token"


def http(method, url, data=None, token=None, form=None):
    """Return (status, parsed JSON or text, headers)."""
    headers = {"Accept": "application/json"}
    body = None
    if form is not None:
        body = urllib.parse.urlencode(form, doseq=True).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    elif data is not None:
        body = json.dumps(data).encode()
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=body, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req) as r:
            status, raw, hdrs = r.status, r.read(), r.headers
    except urllib.error.HTTPError as e:
        status, raw, hdrs = e.code, e.read(), e.headers
    text = raw.decode() if raw else ""
    try:
        return status, json.loads(text) if text else None, hdrs
    except ValueError:
        return status, text, hdrs


def admin_token():
    s, j, _ = http("POST", token_endpoint("master"), form={
        "grant_type": "password", "client_id": "admin-cli",
        "username": ADMIN_USER, "password": ADMIN_PASSWORD})
    assert s == 200, (s, j)
    return j["access_token"]


def token(realm, form):
    s, j, _ = http("POST", token_endpoint(realm), form=form)
    return s, j


REDIRECT = f"{BASE}/lab-callback"   # never served; the code is read from the Location header


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def authorize(realm, client_id, extra):
    """Run the authorization code flow without a browser and return
    (authorization request URL, status of the login POST, Location header)."""
    import html
    import http.cookiejar
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar), _NoRedirect())
    q = {"client_id": client_id, "response_type": "code", "redirect_uri": REDIRECT, "scope": "openid"}
    q.update(extra)
    url = f"{iss(realm)}/protocol/openid-connect/auth?" + urllib.parse.urlencode(q, doseq=True)
    try:
        page = opener.open(url).read().decode()
    except urllib.error.HTTPError as e:
        return url, e.code, e.headers.get("Location") or e.read().decode()[:200]
    m = re.search(r'<form[^>]*id="kc-form-login"[^>]*action="([^"]+)"', page)
    if not m:
        return url, None, "no login form"
    form = urllib.parse.urlencode({"username": USER, "password": USER_PASSWORD}).encode()
    # Keycloak marks its cookies Secure; browsers still send them to http://localhost,
    # Python's cookie jar does not, so forward them by hand.
    cookie = "; ".join(f"{c.name}={c.value}" for c in jar)
    try:
        r = opener.open(urllib.request.Request(html.unescape(m.group(1)), data=form, method="POST",
                                               headers={"Cookie": cookie}))
        return url, r.status, r.headers.get("Location")
    except urllib.error.HTTPError as e:
        return url, e.code, e.headers.get("Location")


def b64d(seg):
    return base64.urlsafe_b64decode(seg + "=" * (-len(seg) % 4))


def decode(jwt):
    h, p, _ = jwt.split(".")
    return json.loads(b64d(h)), json.loads(b64d(p))


class Redactor:
    """Replace values that change on every run with stable placeholders.

    UUIDs (user ids, session ids, token ids, key ids) become <id-N> in order of
    first appearance in the log; Keycloak's jti prefixes (e.g. "onrtro:") are kept.
    iat / exp / auth_time / nbf are printed relative to the first iat seen.
    Scope strings are printed with their values sorted, since Keycloak's order varies.
    """

    UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")

    def __init__(self):
        self.ids = {}
        self.t0 = None

    def _id(self, m):
        v = m.group(0)
        if v not in self.ids:
            self.ids[v] = f"<id-{len(self.ids) + 1}>"
        return self.ids[v]

    def text(self, s):
        return self.UUID.sub(self._id, s)

    def kid(self, kid):
        if kid not in self.ids:
            self.ids[kid] = f"<kid-{len(self.ids) + 1}>"
        return self.ids[kid]

    def claims(self, d, header=False):
        out = {}
        for k, v in d.items():
            if header and k == "kid":
                out[k] = self.kid(v)
            elif k in ("iat", "exp", "auth_time", "nbf") and isinstance(v, int):
                if self.t0 is None:
                    self.t0 = v
                out[k] = f"T{v - self.t0:+d}"
            elif k == "scope" and isinstance(v, str):
                out[k] = " ".join(sorted(v.split()))   # Keycloak's order varies between runs
            elif isinstance(v, str):
                out[k] = self.text(v)
            elif isinstance(v, list):
                out[k] = [self.text(x) if isinstance(x, str) else x for x in v]
            elif isinstance(v, dict):
                out[k] = self.claims(v)
            else:
                out[k] = v
        return out

    def reset_time(self):
        self.t0 = None


def show_jwt(rd, label, jwt, keys=None):
    """Print the decoded header and selected payload claims of a JWT."""
    rd.reset_time()
    h, p = decode(jwt)
    h = rd.claims(h, header=True)
    if keys:
        p = {k: p[k] for k in keys if k in p}
    p = rd.claims(p)
    print(f"    {label} header : {json.dumps(h, sort_keys=True)}")
    print(f"    {label} payload: {json.dumps(p, sort_keys=True)}")


CLAIMS = ("iss", "sub", "aud", "azp", "typ", "scope", "iat", "exp", "jti")


def banner(title):
    """First lines of every lab log: interpreter and server version."""
    import platform
    s, info, _ = http("GET", f"{BASE}/admin/serverinfo", token=admin_token())
    print(f"python {platform.python_version()}, keycloak {info['systemInfo']['version']}, base {BASE}")
    print(title)
    print("ids: <id-N> and <kid-N> replace UUIDs and key ids in order of first appearance;")
    print("     T+n is seconds after the iat of the same token; scope values are sorted.")
    print("     A token exchange result's exp is capped at the subject token's exp, so its")
    print("     T+n and expires_in can read 299 instead of 300 when a second boundary passed.")


def user_password(realm, client_id, **extra):
    form = {"grant_type": "password", "client_id": client_id, "client_secret": SECRET,
            "username": USER, "password": USER_PASSWORD}
    form.update(extra)
    return token(realm, form)


def exchange(subject, **extra):
    form = {"grant_type": TOKEN_EXCHANGE, "client_id": "te-client", "client_secret": SECRET,
            "subject_token": subject, "subject_token_type": AT_TYPE}
    form.update(extra)
    return token("a", form)


def jwt_bearer(realm, assertion):
    return token(realm, {"grant_type": JWT_BEARER, "client_id": f"{realm}-client",
                         "client_secret": SECRET, "assertion": assertion})


class Tally:
    def __init__(self):
        self.rows = []

    def add(self, case, status, j, ok="accepted"):
        if status == 200:
            out = ok
        else:
            out = f"{status} {j.get('error') if isinstance(j, dict) else j}: " \
                  f"{j.get('error_description') if isinstance(j, dict) else ''}"
        self.rows.append((case, out))

    def show(self):
        print("\nsummary:")
        w = max(len(c) for c, _ in self.rows)
        for c, o in self.rows:
            print(f"  {c:<{w}}  {o}")


def show_response(rd, status, j, token_keys=CLAIMS):
    """Summarize a token endpoint response."""
    if status != 200 or not isinstance(j, dict) or "access_token" not in j:
        err = j if not isinstance(j, dict) else {k: j.get(k) for k in ("error", "error_description") if k in j}
        print(f"    -> HTTP {status} {rd.text(json.dumps(err, sort_keys=True))}")
        return None
    meta = {k: j[k] for k in ("token_type", "issued_token_type", "expires_in", "scope") if k in j}
    if "scope" in meta:
        meta["scope"] = " ".join(sorted(meta["scope"].split()))
    meta["refresh_token"] = "present" if j.get("refresh_token") else "absent"
    print(f"    -> HTTP {status} {json.dumps(meta, sort_keys=True)}")
    show_jwt(rd, "token", j["access_token"], token_keys)
    return j["access_token"]

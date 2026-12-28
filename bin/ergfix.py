from urllib.parse import quote


def _path(row):
    return "/servicesNS/" + quote(row.get("owner") or "nobody") + "/" + quote(row.get("app") or "search") + "/saved/searches/" + quote(row["object"], safe="")


def remove_recipient(service, row):
    bad = row.get("bad") or []
    bad = set(x.lower() for x in (bad if isinstance(bad, list) else [bad]))
    cur = [x.strip() for x in (row.get("current_to") or "").split(",") if x.strip()]
    keep = [x for x in cur if x.lower() not in bad]
    if not row.get("object") or keep == cur:
        return []
    if not keep:
        return [("POST", _path(row), {"action.email": "0"}, "no recipient left: e-mail action disabled")]
    return [("POST", _path(row), {"action.email.to": ",".join(keep)}, "recipients -> " + ",".join(keep))]


def disable_email(service, row):
    if not row.get("object"):
        return []
    return [("POST", _path(row), {"action.email": "0"}, "e-mail action disabled")]


OPS = {"remove_recipient": remove_recipient, "disable_email": disable_email}


if __name__ == "__main__":
    from restops import make_command, dispatch
    import sys
    dispatch(make_command(OPS), sys.argv, sys.stdin, sys.stdout, __name__)

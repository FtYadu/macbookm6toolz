"""Set campaign tags on a public web URL. Preserve other query fields and the fragment."""
import argparse
from urllib.parse import parse_qsl, urlencode, urlsplit

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("url")
keys = ("source", "medium", "campaign", "content", "term")
for key in keys:
    parser.add_argument("--" + key, required=key in keys[:3])
args = parser.parse_args()
try:
    url = urlsplit(args.url)
    if url.scheme not in ("https", "http") or not url.hostname or url.username is not None:
        parser.error("Use a web URL without credentials")
    if any(c.isspace() for c in args.url):
        parser.error("Encode spaces in the original URL")
    _ = url.port
except ValueError as exc:
    parser.error(str(exc))
tags = {"utm_" + k: getattr(args, k).strip() for k in keys if getattr(args, k) is not None}
if not all(tags.values()):
    parser.error("Tags must be non-empty")
existing = [(k, v) for k, v in parse_qsl(url.query, keep_blank_values=True)
            if k.lower() not in tags]
print(url._replace(query=urlencode(existing + list(tags.items()))).geturl())

"""Add the newest shared AI feedback from CTM Assessment to the editor.

The version is not pinned: every build takes the bundle that courses install.
Set CTM_BUNDLE to a downloaded ctm-assessment.zip to build without a network.
"""

from io import BytesIO
import os
from pathlib import Path
import sys
from urllib.request import urlopen
from zipfile import ZipFile

URL = "https://erasmus-ctm.github.io/ctm-assessment/ctm-assessment.zip"
FEEDBACK = "_extensions/ctm-libs/feedback/"
FILES = {FEEDBACK + name: name for name in (
    "feedback-core.js", "feedback-dom.js", "ai-feedback.js", "ai-feedback.css",
    "anthropic-sdk.js", "anthropic-sdk.LICENSE")} | {
    "LICENSE": "ctm-LICENSE.txt", "resolved-repos.json": "ctm-sources.json"}


def main(dist):
    local = os.environ.get("CTM_BUNDLE")
    if local:
        data = Path(local).read_bytes()
    else:
        with urlopen(URL, timeout=90) as response:
            data = response.read()
    target = Path(dist, "feedback")
    target.mkdir(parents=True)
    with ZipFile(BytesIO(data)) as bundle:
        for source, name in FILES.items():
            (target / name).write_bytes(bundle.read(source))
    print("AI feedback from", local or URL)


if __name__ == "__main__":
    main(sys.argv[1])

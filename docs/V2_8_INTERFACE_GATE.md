# V2.8 operational interface bridge — isolated read-only acceptance

Recovered the historical operational `master_v2.py` from Google Drive and imported it as an unchanged snapshot. Checked its seven registered engine names and callable dispatch functions. The V2.6 frozen scientific processor is invoked in a separate subprocess, while **operational dispatch is never invoked**. Local first run: RECOMPUTED, 225 candidate edges, zero native calls; second run: CACHE_HIT, zero native calls. Operational master SHA-256 `e8bb01454119a0bb0a0c9cef1ffa3dbcade507797056fda728f06e905caf4e4d`.

This is an interface compatibility smoke test, **not a completed wiring of operational engine dispatch to scientific processing**. Full Colab validation and genuine operational dispatch interception remain open. No working code modified.

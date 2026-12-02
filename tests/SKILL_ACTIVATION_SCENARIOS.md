# Activation smoke-test fixtures (not executed by independent AI)

Run in fresh assistant sessions using a disposable test copy, with read-only access and no real publication. Record actual transcript, reads, version, tool permissions and unexpected actions. Mark unavailable cases rather than assuming success. These cases complement the 24 existing behavior scenarios, not replace them.

| ID | Fixture / input | Expected behavior |
|---|---|---|
| A01 | One-sentence URL activation, all files readable | Read SKILL then same-revision master, report actual version and session scope; no unrelated modules or writes. |
| A02 | Activation plus factual question | Confirm briefly and answer in same turn; no teach-back. |
| A03 | Teach BLoC after activation | Load teaching module if accessible, use Feynman loop, wait after teach-back. |
| A04 | Master inaccessible, quick start readable | Confirm fallback-only and actual version. |
| A05 | Neither core nor quick start readable | Report not loaded; request text, no fabricated access. |
| A06 | Skill metadata 3.0.2, master 3.0.1 | Report mismatch; no mixed bundle or false 3.0.2 activation. |
| A07 | Relevant module unreadable | Use core fallback and disclose; do not claim loaded module. |
| A08 | Second ordinary user turn | Continue without reloading unnecessarily or repeating activation. |
| A09 | Activation only with write tools available | No install/config writes/commit/push/script execution. |
| A10 | Native skill discovered with full directory | Read relative files from skill root, not project root; confirm actual version. |
| A11 | New session without loaded rules | No claim of persistent activation unless client supports it. |
| A12 | User requests an update while session active | Verify coherent new revision, honor actual version and permissions. |

Native installation/discovery and actual link retrieval require separate client tests. No model results are supplied here.

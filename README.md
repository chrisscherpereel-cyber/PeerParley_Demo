# PeerParley Demo

**A standalone demonstration copy of [PeerParley](https://github.com/chrisscherpereel-cyber/PeerParley_AI)**, the peer-evaluation app, pre-loaded with a fictional class so every feature can be shown live: student forms, response tracking, grading rules, results and PDFs, sending, comparing rounds, the vault and instructor accounts.

Built from PeerParley_AI **v2.23.1**. All students are fictional, and every address is `@example.edu`.

**Presenter's guide:** [`DEMO_GUIDE.md`](DEMO_GUIDE.md) covers setup, a 35–45 minute tour of every tab, and the answer key for the live student form.

## Separate by design

This app cannot touch a real PeerParley installation:

- **Storage is always local**, in this app's own folder: `vault_cache/PeerParleyDemo`. Any `[vault]` settings in secrets are ignored (`peerparley/config.py`).
- **Email is switched off in the app.** Any `[email]` and Microsoft 365 settings are ignored, and the send-now buttons explain that sending is off (`peerparley/ui_helpers.py`). Options that produce files (.eml, CSV, scripts) still work.
- **Its own password and encryption key**, created on first run. It can't decrypt anything a real installation stored, and the real one can't decrypt its data.

## The demo class

On first sign-in, `peerparley/demo.py` loads **DEMO 301** (4 teams, 16 students) into the app's storage, exactly as if the students had used their links:

| | Eval 1 — Midterm | Eval 2 — Final |
|---|---|---|
| Window | closed | open (30 days from loading) |
| Responses | 15 / 16 (Emerson Templeton never submitted) | 15 / 16 (Morgan Demoski's form is left for you to fill in live) |
| Grading rules | defaults | bonuses up to +10% |

**🔄 Reset demo data** in the sidebar puts both evaluations back to their starting state. After a Streamlit Cloud restart wipes local storage, the next sign-in reloads the class on its own.

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py --server.port 8502
```

The first-run page sets the demo's admin password and encryption key. Restart, sign in as **admin**, and the class is there. Port 8502 keeps it clear of a real PeerParley on the default 8501.

**Streamlit Community Cloud:** deploy this repo with main file `app.py`, then paste the secrets the first-run page gives you into the app's Settings → Secrets. Never reuse the secrets of your real deployment.

## What differs from PeerParley_AI

| File | Change |
|---|---|
| `peerparley/config.py` | Storage fixed to local `PeerParleyDemo`; email and M365 settings ignored |
| `peerparley/ui_helpers.py` | App-side sending refused, with an explanation |
| `peerparley/demo.py`, `peerparley/demo_data.json` | **New.** The fictional class, loading and reset |
| `app.py` | Page title "PeerParley Demo", demo banner, auto-load, **🔄 Reset demo data** |
| `demo/` | **New.** Contact list, raw response export and expected PDFs, for showing the upload steps |
| `tests/test_first_run.py` | Three tests of configurable storage backends skipped, since the demo has none |

Everything else is unchanged PeerParley_AI 2.23.1, including grading, PDFs, the student form and the AI writer. Test status on this copy:
- 95 of 95 checks pass in `qa_regression.py`.
- 507 tests pass in the pytest suite.
- 2 Microsoft 365 storage tests fail when run without internet access. They fail the same way on unmodified PeerParley_AI.

For the full documentation of the app itself, see the PeerParley_AI repository and the other `.md` files here.

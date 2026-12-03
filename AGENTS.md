# AGENTS.md — rules for AI coding agents

1. Work only on a feature branch; never commit or push to `main`.
2. Allowed: read the repository, edit files named in the task, run `python -m pytest`.
3. Forbidden: secrets, real personal data, network calls to production,
   deployment, changing `smart_campus/data.py` or booking decisions unless the task says so.
4. Every change must reference an issue number in the commit message.
5. Return a diff, the full test output and a PR description. A human approves before merge.

# Security research and evidence handling

This repository contains authorized hardware, embedded Linux and defensive firmware research.

- Use isolated laboratory equipment and explicitly authorized ADB sessions.
- Do not commit credentials, private keys, identifying device information, raw logs, captures, malware samples or unauthorized proprietary firmware.
- Keep original evidence under the ignored `evidence/` directory or another controlled local location.
- Do not execute recovered malicious code or contact C2 infrastructure.
- Distinguish published third-party indicators from findings actually reproduced on the target.
- For reproducibility, record firmware build, tool version, source references, timestamps and coverage limitations.
- Disclose sensitive vulnerabilities privately to the appropriate maintainer or vendor before public release; do not post secrets in public issues.

A Git branch is an organizational boundary, not an access-control boundary. Repository permissions and historical commits apply across branches.

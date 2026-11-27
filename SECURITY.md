# Security Policy

## Supported Versions

B-Learnix AI is currently maintained on the `main` branch as a static React + Vite web application.

| Version / Branch | Supported          |
| ---------------- | ------------------ |
| `main`           | :white_check_mark: |

## Scope and Architecture Notes

B-Learnix AI currently runs entirely in the browser with no backend server, user authentication, or database storage. The primary security surfaces are:

- Third-party npm dependencies bundled into the frontend build.
- External tool and documentation links opened from the catalog (`rel="noopener noreferrer"`).
- Browser storage (`localStorage` for theme preference).

## Reporting a Vulnerability

If you discover a security vulnerability in B-Learnix AI (such as a dependency vulnerability, XSS vector, or malicious external link):

1. **Do not** open a public GitHub issue with exploit details.
2. Report the issue privately via [GitHub Security Advisories](https://github.com/MALIBALAJI95/b-learnix/security/advisories/new) on this repository.
3. Include as much detail as possible:
   - Affected file(s) or dependency
   - Steps to reproduce
   - Potential impact and any suggested remediation

You can expect an initial acknowledgment from the maintainer as soon as practical, followed by triage and a fix or mitigation plan if the issue is confirmed.

## Disclosure Guidelines

Please allow reasonable time for the maintainer to investigate and release a fix before sharing details publicly.

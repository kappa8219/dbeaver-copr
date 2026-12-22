# DBeaver Community Edition COPR packaging

[![DBeaver COPR build status](https://copr.fedorainfracloud.org/coprs/ok8219/DBeaver/package/dbeaver-ce/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/ok8219/DBeaver/package/dbeaver-ce/)

This repository repackages the official DBeaver Community Edition RPMs for
Fedora COPR. It does not build DBeaver from source. The spec downloads the
exact upstream release assets and verifies their SHA-256 checksums before
extracting their payloads.

## Update procedure

1. Obtain the current x86_64 and aarch64 RPM versions, download URLs, and
   SHA-256 digests from [DBeaver releases](https://github.com/dbeaver/dbeaver/releases).
2. Update `Version`, `Release`, the source URLs and checksums in
   `dbeaver-ce.spec`, and `version` in `.copr/Makefile`.
3. Build from SCM in COPR for Fedora 43, 44, 45, and Rawhide. The GitHub
   Actions credential must be authorized to manage the project chroots and
   submit builds.

Install the resulting package with:

```bash
sudo dnf copr enable ok8219/DBeaver
sudo dnf install dbeaver-ce
```

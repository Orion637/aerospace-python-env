# Release checklist / 发布清单

- [ ] Review a clean, independent source tree, without personal code or data.
- [ ] Review the license and confirm the public repository owner.
- [ ] Run `python verify.py` from a fresh checkout; it bootstraps twice and checks every CSV row.
- [ ] Verify a fresh task from the prepared and published Codex Cloud environment.
- [ ] Verify all four GitHub Actions cells (Windows/Linux × Python 3.11/3.13) in the independent staging repository before making it public.
- [ ] Scan the exact staged files for secrets, executable downloads and private paths.
- [ ] Publish the verified files only, then check public visibility and document the release.

# Upload Safety Checklist

Before making this repository public on GitHub:

1. Run:
   ```bash
   git status
   ```
   and confirm only intended files are staged.

2. Confirm there are no API keys:
   - no `gsk_...`
   - no `sk-...`
   - no `xai-...`
   - no `.env` file

3. Confirm local generated memory files are not committed:
   - `echo_long_memory.json`
   - `echo_dreams.json`

4. Confirm private Mistik code is not included.

5. Confirm you own or have permission to publish all images in `assets/`.

6. Check the licensing scope in `COMMERCIAL-LICENSING.md`. Keep `LICENSE`, `NOTICE` and `LICENSE-MEDIA.txt` in the repository.
7. For a software-only distribution use `python3 build_source.py` in a clean, reviewed checkout. Inspect the archive before publishing. The builder does not scan source text for secrets.

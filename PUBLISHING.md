# How to publish this library (do these on your own computer)

You need free accounts on GitHub (github.com) and PyPI (pypi.org). Enable 2FA on PyPI.

## 1. Personalise the project
- In `pyproject.toml`, replace `YOUR NAME`, the email, and `YOUR-GITHUB-USERNAME`.
- In `LICENSE`, replace `YOUR NAME`.
- The package name `textstats-demo` must be unique on PyPI. Check https://pypi.org/project/textstats-demo/ -
  if the page exists, pick another name (e.g. `textstats-demo-yourname`) and change `name` in `pyproject.toml`.
  (You can leave the folder `src/textstats_demo` as it is, or rename it to match.)

## 2. Put it on GitHub
```bash
git init
git add .
git commit -m "Initial release"
git branch -M main
git remote add origin https://github.com/YOUR-GITHUB-USERNAME/textstats-demo.git
git push -u origin main
```
(Create the empty repository `textstats-demo` on GitHub first.)

## 3. Build and upload to PyPI
```bash
pip install build twine
python -m build            # creates dist/*.whl and dist/*.tar.gz
twine check dist/*
twine upload dist/*        # username: __token__   password: your PyPI API token
```
Create the API token at https://pypi.org/manage/account/token/.
Tip: try https://test.pypi.org first with `twine upload --repository testpypi dist/*`.

## 4. Verify
```bash
pip install textstats-demo
python -c "from textstats_demo import word_count; print(word_count('it works'))"
```
Your PyPI URL will be `https://pypi.org/project/<your-package-name>/`.

## 5. Fill in and upload `submission.txt`

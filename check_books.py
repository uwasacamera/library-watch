name: Library Check

on:
  schedule:
    - cron: '0 23 * * *'   # 毎日8時(JST)
  workflow_dispatch:

jobs:
  run:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - name: Install Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.x'

      - name: Install packages
        run: pip install requests

      - name: Run script
        run: python check_books.py
        env:
          MAIL_FROM: ${{ secrets.MAIL_FROM }}
          MAIL_TO: ${{ secrets.MAIL_TO }}
          MAIL_PASS: ${{ secrets.MAIL_PASS }}

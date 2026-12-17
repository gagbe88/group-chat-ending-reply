# The One Reply That Ends Any Group

A tiny Python script that keeps six candidate replies for a heated group chat, scores them on humor, relatability and originality, and writes the winner to `entry.txt`. This repo is my entry for the make.fun contest `u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26`.

[![make.fun contest](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![contest rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/gagbe88/group-chat-ending-reply/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![contest reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/gagbe88/group-chat-ending-reply/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

## Run

```bash
python3 main.py
```

The script drops any candidate over 25 words or 280 characters, then writes the best one to `/output/entry.txt`, falling back to `output/entry.txt` when the first path is not writable.

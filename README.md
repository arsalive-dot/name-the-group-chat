# Name the Group Chat Between You and the Judge AI

An entry for the [Name the Group Chat Between You and the Judge AI](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39) bounty on make.fun: a program that writes one original group chat name to `/output/entry.txt`.

[![Competition](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)
[![Rank](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/arsalive-dot/name-the-group-chat/rank.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/arsalive-dot/name-the-group-chat/reward.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)

## Entry

The program writes the group chat name **"me and the AI grading this exact group name"** to `/output/entry.txt` — 43 characters, one line, nothing else. The joke is self-referential: the judge AI is grading the very name that names the chat with it.

## Run

```sh
python3 main.py
```

`main.py` is stdlib-only. It writes the name to a temporary file in `/output`, sets mode `644`, and atomically moves it into place as `/output/entry.txt`.

# Mom, the Landlord, and the Ex

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Hasanrdp/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Hasanrdp/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

Entry for the make.fun bounty
[The One Reply That Ends Any Group-Chat Argument](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26):
one message, 25 words or fewer, that stops a heated group chat cold.

## The idea

Most argument-ending lines threaten one audience. This one stacks
three people nobody wants to perform for — Mom, the landlord, and
the chat's ex — then assigns the next person to type the job of
explaining the entire thread to all three. Replying stops being
about winning the argument and becomes volunteering for the most
awkward briefing imaginable, so silence wins by default.

## How it runs

`main.py` is a dependency-free Python program. It checks the line
against the gate (1–280 characters), the brief (25 words or fewer),
and a pinned SHA-256 and byte count from the first local trial, then
writes the line to `/output/entry.txt`. The output is deterministic:
101 characters, 19 words, 102 bytes including the newline.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

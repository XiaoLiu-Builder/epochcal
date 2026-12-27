# Example transcript

```text
$ epochcal now --ms
2026-12-27 11:05:22 +0800
epoch: 1798340722204
```

```text
$ epochcal from-epoch 1700000000 --relative
2023-11-15 06:13:20 +0800
relative: 1138 days ago
```

```text
$ epochcal to-epoch "2024-01-01 00:00:00"
1704038400
```

```text
$ epochcal extract "log 1700000000 then 1700000000000"
1700000000 -> 2023-11-15 06:13:20 +0800
1700000000000 -> 2023-11-15 06:13:20 +0800
```

```text
$ epochcal from-epoch 1700000000 --utc
2023-11-14 22:13:20 UTC
```

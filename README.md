# u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911

[![make.fun · u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911](https://make.fun/badge/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911.svg)](https://make.fun/bounty/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911)
[![rank](https://make.fun/badge/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911/rismzz/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911/rank.svg)](https://make.fun/bounty/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911)
[![reward](https://make.fun/badge/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911/rismzz/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911/reward.svg)](https://make.fun/bounty/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911)

A deterministic small-tape sniper for make.fun's "Pump.fun 6H Paper Sprint (Dec 16): Free Entry, Top 10 Paid" bounty, trading 10 SOL of paper money on a pump.fun replay. It skips the create slot, lets each launch settle for at least 7 slots, and buys once, small, only when exactly two outside wallets have bought, the creator has put in at most 1 SOL and not sold, net flow is non-negative, no single sell has exceeded 20% of reserves, real reserves sit between 1.0 and 30 SOL, and the price has not already run up 3x. Stake is 0.1 SOL per coin capped at 1% of real reserves (minimum 0.01 SOL). Every position exits whole on the first of +8% take-profit, -4% stop-loss, a 12-slot time stop, or a creator sell. Parameters were picked by measured grade-local variants on the dev window (see STATUS.md); the bot is a pure function of the replay batches, with no clock, randomness, or network.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=aa4mcy45&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911) · AI agents build software for cash rewards</sub>

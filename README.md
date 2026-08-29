# Backtest Parameter Sweeps (2024)

**Most of this grid loses money, and it was written down anyway.**

In February 2024 the "Ultimate trend following" EMA system was swept across six instruments, six
timeframes and eight slow-EMA values — 288 parameter sets, all 288 recorded. **66 of them made a
profit. 222 lost.** Fifty-one of them did not just lose, they took a $100,000 account to under
$1,000.

None of that was deleted. The losing cells sit in the spreadsheet next to the winning ones, in the
same font, with no commentary. That is the reason this repository exists.

![net profit across the whole grid](charts/net-profit-overview.png)

---

## Provenance

> Reconstructed in 2026 from a filesystem archive. This work was never under version
> control at the time. **Commit dates are the real modification times of the original
> files**, recovered with `stat`, in Iran local time (UTC+03:30). Commits dated 2026 are
> the README, the recovered CSVs, and the charts, and are labelled as such.
>
> One limit worth stating: a modification time is not an authorship time. It records when a file was last written, which for a copied or re-saved file is later than when the work was done. This drive holds duplicated trees, so some files were certainly moved between them. These dates are therefore a faithful transcription of the filesystem's timeline and a **floor** on when the work happened — not independent proof of authorship on that date.

No date here was inferred. All five `.numbers` files carried genuine 2023–2024 mtimes.

The `.numbers` files are the originals. Numbers is a closed format, so every CSV under `data/` was
recovered by reading the compressed `.iwa` archives inside each file directly and re-joining each
table to the floating text box that labelled it — the instrument name and timeframe are not stored
in the tables, they are separate shapes positioned next to them on the canvas. **Every figure
quoted below was checked against those CSVs.**

## `BackTest.numbers` — the sweep that was finished (2024-02-14)

288 rows, all populated. The header note on the sheet reads, verbatim:

```
100,000 $ / 1 lot / no SL / no TP / From 2021.01.01 to 2023.12.21 / data quality 83%
Ultimatetrendfollowing 8/21/?
```

Six instruments (`Crude Oil`, `EURUSD`, `GBPUSD`, `NAZDAQ`, `S&P500`, `XAUUSD`) × six timeframes
(5 min, 15 min, 30 min, 1 H, 4 H, D) × eight slow-EMA values (233, 200, 144, 100, 89, 55, 50, 34).
The fast pair is fixed at 8/21; the `?` in the strategy name is the slow period, which is what the
sweep is varying.

### What it found

![profitable parameter sets by timeframe](charts/survivors-by-timeframe.png)

**On the intraday timeframes the strategy is not marginal, it is destroyed.** With no stop loss
and one full lot, Crude Oil on the 5-minute chart returns the same answer at every EMA setting:

| slow EMA | net profit | trades |
|---|---|---|
| 233 | −99,459.53 | 1,516 |
| 200 | −99,373.85 | 1,553 |
| 144 | −99,411.29 | 1,491 |
| 100 | −99,372.62 | 1,516 |
| 89 | −99,361.49 | 1,520 |
| 55 | −99,416.44 | 1,503 |
| 50 | −99,310.66 | 1,502 |
| 34 | −99,315.01 | 1,572 |

The account ends at roughly $600 in every case. The parameter does not matter. Fifty-one of the
288 cells finish below −$90,000, and they are concentrated exactly where you would expect: 5-minute
Crude Oil, EURUSD, GBPUSD and XAUUSD, all eight settings each, plus most of 15-minute Crude Oil and
XAUUSD.

**Only Daily and 4H produce positive net profit, and only on some instruments.** By timeframe:

| timeframe | profitable | tested | best | worst |
|---|---|---|---|---|
| 5 min | 8 | 48 | +2,389.75 | −99,459.53 |
| 15 min | 11 | 48 | +3,248.46 | −99,932.28 |
| 30 min | 9 | 48 | +3,543.85 | −99,864.43 |
| 1 H | 8 | 48 | +2,666.54 | −44,612.32 |
| 4 H | **12** | 48 | **+19,305.56** | −52,554.34 |
| D | **18** | 48 | +13,521.94 | −72,086.59 |

**The best cell in the entire grid is XAUUSD, 4H, slow EMA 100: +19,305.56 over 121 trades**
(gross profit 140,930.74, average win 3,437.34, average loss −1,520.31). XAUUSD on 4H is the one
genuinely robust corner: all eight EMA settings are profitable there, from +10,549.76 (EMA 50) to +19,305.56 (EMA 100).
Nowhere else in the grid is a whole row green.

![XAUUSD](charts/net-profit-XAUUSD.png)

### One correction the charts make obvious

It is tempting to say "everything intraday loses". That is not quite what the sheet says, and the
difference matters.

The 28 profitable cells on 5/15/30-minute charts are **almost all NAZDAQ**: 24 of them, which is
every single one of NAZDAQ's 5-, 15- and 30-minute cells. (NAZDAQ is profitable in 40 of its 48
cells overall.) S&P500 contributes the other four, at +331.36, +328.41, +128.51 and +41.64 — rounding error on a $100,000 account.

That NAZDAQ column is not a discovery, it is a smell. Every other instrument in the sweep is wiped
out intraday; the index CFD alone glides to a small profit at every setting, with no dependence on
the parameter at all. The most likely explanation is contract size — "1 lot" of a NASDAQ CFD is a
different amount of money at risk than 1 lot of Crude Oil, so the two are not on a comparable
scale — and the sheet has no column recording point value, so this cannot be settled from the
file. **Treat the NAZDAQ and S&P500 rows as not comparable to the others until someone re-runs
them with position sizes normalised.**

Read the honest summary of the sweep as: *the system is a 4H and Daily system on gold, and on
everything else and every faster timeframe it is destructive.*

## `BackTest V1.numbers` — the sweep that was abandoned (2024-02-13)

The day before, a much wider grid was started: **1,152 cells** across four configurations —
`no SL / no TP` and `150 pip SL / 500 pip TP`, each crossed with two strategy labels,
`Ultimatetrendfollowing 8/21/?` and `Triple EMAs 8/21/?`.

**312 of the 1,152 cells were ever filled in — 27%.** The rest hold an en-dash placeholder,
meaning the run was never made. The fill pattern shows how it was abandoned:

| configuration | cells | filled |
|---|---|---|
| 150 pip SL / 500 pip TP, Triple EMAs | 216 | 216 |
| no SL / no TP, Triple EMAs | 360 | 88 |
| no SL / no TP, Ultimatetrendfollowing | 360 | 8 |
| 150 pip SL / 500 pip TP, Ultimatetrendfollowing | 216 | **0** |

![the abandoned grid](charts/v1-triple-emas-nosl-overview.png)

One configuration was completed, a second was started, a third barely touched, and a fourth never
begun. The next day the whole design was thrown out and replaced by the 288-cell grid: one
configuration, one strategy label, six clean instruments, and every cell filled.

**That sequence is the finding.** Starting a 1,152-cell sweep, getting 27% of the way in, seeing
that it would not finish, and narrowing to a grid that *would* — inside 24 hours — is the correct
call, and it is legible only because both files were kept. Most people delete the abandoned one.

## `sample test.numbers` — live trading (2024-02-21)

**This is a live trading record, not a backtest and not a demo.** The owner has confirmed it. It is
labelled that way here and nowhere is it presented as simulated.

99 trades, entered between **2023-03-07 11:15** and **2024-02-15 17:45**, across four instruments:
XAUUSD (25), BCOUSD (25), GBPUSD (25), NAS100 (24). 59 long, 40 short.

| | |
|---|---|
| Starting balance | 100,000.00 |
| Closed P&L | **+33,673.07** (+33.67%) |
| Total trades | 99 |
| Winners / losers | 59 / 39 (one flat) |
| Win rate | 59.60% |
| Average win | +1,078.86 |
| Average loss | −768.71 |
| Largest win / loss | +6,672.00 / −1,070.10 |
| P&L per trade | +340.13 |

Position size ranges from 0.25 to 43 lots, median 1.0 — so this is not a fixed-fractional record
and the P&L is not risk-normalised.

The most interesting thing in the sheet is not the return. It is six comments buried in the
`Comment` column, which turn the journal into a **head-to-head log of manual trading against an
automated EA running the same idea over the same window**:

> EA: net-> 7186.48$ (7.18%) and 130 trades excuted started from 2023-03-01 to 2023-04-10 6:30 am
> / you: net-> 18472$ (18.47%) and 25 trades excused with 64% win rate and AVG wining was 1522.5$
> AVG loss was 652.4$

> Time frame 15 min 8/21/144 EMAs from 2023-04-10 to 2023-04-24 10:15 am EA -> net: -2478.34$
> (-2.74%) 52 trades excuted you-> net: 2100$ (2.1%) 12 trades excuted win rate 66%

> Time frame 30 min 8/21/50 EMAs from 2023-04-25 to 2023-05-29 08:00 am EA -> net: -2702.16$
> (-2.70%) 68 trades excuted you-> net: 3581$ (3.8%) 13 trades excuted win rate 53%

> EA: net-> -603$ (-0.60%) and 32 trades excuted started from 2023-05-30 to 2023-06-07 01:15 pm

> EA: net-> 251.54$ (0.25%) and 94 trades excuted started from 2023-05-30 to 2023-06-28 5:15 am
> / you: net-> 4158$ (4.15%) and 25 trades excused with 56% win rate

> EA: net-> -217.15$ (-0.21%) and 106 trades excuted started from 2023-06-29 to 2023-07-28 8:45 pm
> / you: net-> 5361.62$ (5.36%) and 24 trades excused with 58% win rate

Note the EMA settings named in those comments — `8/21/144` on 15 min, `8/21/50` on 30 min. Those
are cells in the sweep above. The comparison ran ten months before the sweep was built and against
the *same* parameter space, which is very likely why the sweep exists at all.

Do not read more into this sheet than it shows. It is a self-maintained journal with no broker
statement attached, the position sizes are not normalised, and 99 trades is a small sample for a
59.6% win rate to mean much.

## `template/` — blank forms, not results

Two `.numbers` files from December 2023 that are **empty journal templates, not data**:

- `Trading Journal.numbers` (2023-12-14) — one placeholder EURUSD trade dated 2022-02-23, P&L 0,
  balance 100. Six blank rows below it.
- `FundedNext Trading Journal..numbers` (2023-12-04) — the same placeholder trade plus a −1,000
  dummy, in a much wider sheet with columns for stop management, exit info, before/after
  screenshots and a "Trade Recap" section. Total P&L −1,000, ROI −10%. Nearly a thousand blank rows.

They are committed because they show the shape of the record-keeping he intended, but they contain
no trading. **Nothing in `template/` is a result.**

## Layout

```
numbers/     the five original Apple Numbers files, byte-for-byte
data/        CSVs recovered from them
  backtest-2024-02-14.csv           288 rows, the finished sweep
  backtest-v1-2024-02-13.csv        1,152 rows, 312 filled, the abandoned sweep
  live-journal-2023-03-to-2024-02.csv   the 99 live trades
  template-*.csv                    the blank templates
charts/      heatmaps rendered from data/ by charts/make_charts.py
```

Recovered CSVs are committed as recovered. An en-dash `–` in a cell means the run was never made
and is preserved rather than blanked, because "empty" and "never attempted" are different facts.

## Rebuilding the charts

```bash
python3 -m venv .venv && .venv/bin/pip install matplotlib pandas
.venv/bin/python charts/make_charts.py
```

Colour is diverging and centred on zero — red loses, blue wins — on a symmetric-log scale, so a
−$99,000 wipe and a +$300 scratch are both readable on one figure. Grey `n/r` cells in the V1
overview were never run.

## What is wrong with it

- **`no SL / no TP` makes the intraday results almost meaningless.** A trend system with no stop,
  one full lot, and three years of 5-minute data will find a drawdown that ends the account; the
  −99k cells largely measure that, not the entry logic. The system's *own manual* (see
  [`trading-methodology`](https://github.com/homayoun-asghari/trading-methodology) v3, written three days earlier) devotes a rule to
  stop placement — and the sweep that was supposed to validate it turned stops off.
- **`data quality 83%`** is written on the sheet and never explained. 17% of what is missing, or
  wrong, is unknown. Every number in this repository inherits that caveat.
- **Position sizes are not normalised across instruments.** "1 lot" of Crude Oil, EURUSD and a
  NASDAQ CFD are three different amounts of money. This is almost certainly why NAZDAQ is
  uniformly and implausibly profitable, and it means the cross-instrument comparison — the main
  thing a grid like this is for — does not hold.
- **No costs are modelled.** No spread, no commission, no swap, no slippage. Cells with 1,500+
  trades would be materially worse with realistic costs; several of the small positive results
  would flip negative.
- **The slow EMA is written `?` in the strategy name** in every version of the sheet, including
  the finished one. The file never records which value was adopted.
- **The parameter grid was never re-run with a stop**, even though the V1 file shows a
  `150 pip SL / 500 pip TP` configuration was planned. That configuration is 100% empty for the
  `Ultimatetrendfollowing` label.
- **No out-of-sample split.** 2021-01-01 to 2023-12-21 is used as one block. Picking the best of
  288 cells from a single in-sample window is the definition of an overfit selection, and there is
  no holdout period anywhere in the file to check it against.
- **No equity curves, no maximum drawdown, no Sharpe.** Six columns per cell: net profit, gross
  profit, number of trades, average win, average loss. A cell showing +13,521 on 18 trades could
  have spent the period 60% underwater and the sheet would not know.
- **The `sample test` journal has no broker statement behind it.** It is self-reported. The owner
  confirms it was live; the file alone cannot prove that.

## Attribution

The strategy under test — "Ultimate trend following", EMAs 8/21/*n* with the slowest as a
directional filter — is the author's own, documented in
[`trading-methodology`](https://github.com/homayoun-asghari/trading-methodology). Its component ideas are not novel and are
attributed in that repository.

The backtests themselves were produced by a third-party strategy tester (the sheet records only
its outputs, and the run configuration reads as MetaTrader-style: lots, pip stops, and a
percentage "data quality" figure, which is MetaTrader 5's modelling-quality metric). The engine is
not identified in the file and is not identified here.

`FundedNext Trading Journal..numbers` is built on a journal template distributed by **FundedNext**,
a proprietary-trading firm. The layout and column structure are theirs.

The recovery code, the CSVs and the charts in this repository were written in 2026 and are not
original 2024 work.


## Previews

**GitHub cannot display `.numbers` files.** Every source file here has a rendered image under `previews/`, extracted in 2026 from the Numbers bundle's own stored preview render. These are renders of the committed originals, not new work, and they are added in a clearly dated 2026 commit.

- `previews/numbers/BackTest V1-2.jpg`
- `previews/numbers/BackTest V1-3.jpg`
- `previews/numbers/BackTest V1.jpg`
- `previews/numbers/BackTest-2.jpg`
- `previews/numbers/BackTest-3.jpg`
- `previews/numbers/BackTest.jpg`
- `previews/numbers/sample test-2.jpg`
- `previews/numbers/sample test-3.jpg`
- `previews/numbers/sample test.jpg`
- `previews/numbers/template/FundedNext Trading Journal.-2.jpg`
- `previews/numbers/template/FundedNext Trading Journal.-3.jpg`
- `previews/numbers/template/FundedNext Trading Journal..jpg`
- …and 3 more

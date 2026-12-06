"""Bitcoin Price Tomorrow: One Number, One Reason.

Entry: a single prediction line (1-280 chars) giving the Binance BTC/USDT
daily close at 00:00 UTC on 7 December 2026, plus one reason.

Grounding (6 Dec 2026, live prices): Binance BTC/USDT ~$43,190; Dec 5 close
$45,028; Dec 4 close $45,500; Dec 3 close $52,853. The $42,000 floor was
tested twice in 48 hours (Dec 4 low $42,000; Dec 6 hourly lows $41,987.84 /
$42,000) and every bounce stalls under $44,100 (07:00 UTC hourly high
$44,031). Buyers defend the floor a third time, sellers cap the bounce,
so the close pins just above the floor at $42,480.
"""

ENTRY = (
    "Bitcoin's Binance daily close at 00:00 UTC on 7 December is $42,480. "
    "Buyers defend the $42,000 floor for the third time in 48 hours, but "
    "weekend sellers cap every bounce below $44,100, so the close stays "
    "pinned just above the floor."
)


def main():
    print(ENTRY)


if __name__ == "__main__":
    main()

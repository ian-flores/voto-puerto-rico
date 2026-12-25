"""Compare 2020 and 2024 with PIP and MVC counted separately and together."""

from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "data/unit_results.csv"
OUTPUT = HERE / "01-concentration/alliance.csv"
SEPARATE = ["PNP", "PPD", "PIP", "MVC", "PD", "IND"]
GROUPED = ["PNP", "PPD", "ALLIANCE", "PD", "IND"]


def returns(ordinary=False):
    """Municipal votes by option. The residual category enters only the total."""
    data = pd.read_csv(SOURCE, low_memory=False).query("year in [2020, 2024]")
    if ordinary:
        data = data[data.type == "ordinary"]
    columns = {f"GOB_{name}": name for name in [*SEPARATE, "OTR"]}
    votes = data.groupby(["year", "municipality"])[list(columns)].sum().rename(columns=columns)
    votes["valid"] = votes.sum(axis=1)
    votes["ALLIANCE"] = votes.PIP + votes.MVC
    return votes


def outside(votes, options, party):
    return votes[options].rank(axis=1, ascending=False)[party] > 2


def summarize(votes, options, challenger):
    """Islandwide measures and the local position of each historical party."""
    total = votes.sum()
    shares = total[options] / total.valid * 100
    order = shares.sort_values(ascending=False)
    p = total[options] / total[options].sum()
    ppd, pnp = (outside(votes, options, x) for x in ("PPD", "PNP"))
    return {
        "valid": int(total.valid), "pnp": shares.PNP, "ppd": shares.PPD,
        "challenger": shares[challenger], "leaders": order.iloc[:2].sum(),
        "effective": 1 / p.pow(2).sum(), "third_second": order.iloc[2] / order.iloc[1],
        "ppd_out": int(ppd.sum()), "pnp_out": int(pnp.sum()),
        "old_pair": int((~ppd & ~pnp).sum()),
    }


def changes(votes):
    """Locate new displacement and compare the two parts of each overtaking."""
    a, b = votes.loc[2020], votes.loc[2024]
    s, t = (x.div(x.valid, axis=0) * 100 for x in (a, b))
    before, after = (outside(x, GROUPED, "PPD") for x in (a, b))
    leaders = [x[GROUPED].apply(lambda r: r.nlargest(2).sum(), axis=1) for x in (s, t)]
    fall = s.PNP + s.PPD - t.PNP - t.PPD
    rise = leaders[1] - leaders[0]
    opposite = (fall > 0) & (rise > 0)
    half = (fall > .5) & (rise > .5)
    overtakes = (t.ALLIANCE > t.PPD) & (s.ALLIANCE <= s.PPD)
    loss, gain = s.PPD - t.PPD, t.ALLIANCE - s.ALLIANCE

    def coverage(rows):
        return b.valid[rows].sum() / b.valid.sum() * 100

    return {
        "already_out": int((before & after).sum()), "already_vote": coverage(before & after),
        "new_out": int((after & ~before).sum()), "new_vote": coverage(after & ~before),
        "opposite": int(opposite.sum()), "opposite_vote": coverage(opposite),
        "opposite_already": int((opposite & before).sum()),
        "opposite_already_vote": coverage(opposite & before),
        "half_point": int(half.sum()), "half_point_vote": coverage(half),
        "alliance_gains": int((gain > 0).sum()), "overtakes": int(overtakes.sum()),
        "loss_enough": int((overtakes & (s.ALLIANCE > t.PPD)).sum()),
        "gain_enough": int((overtakes & (t.ALLIANCE > s.PPD)).sum()),
        "both_enough": int((overtakes & (s.ALLIANCE > t.PPD) & (t.ALLIANCE > s.PPD)).sum()),
        "loss_larger": int((overtakes & (loss > gain)).sum()),
        "ratio_falls": int((ratio(b) < ratio(a)).sum()),
    }


def ratio(votes):
    return votes[GROUPED].apply(lambda r: r.nlargest(3).iloc[2] / r.nlargest(3).iloc[1], axis=1)


def calculate():
    rows = []
    for ballots in ("all", "ordinary"):
        votes = returns(ballots == "ordinary")
        assert votes.groupby("year").size().tolist() == [78, 78]
        for counting, options, challenger in [("separate", SEPARATE, "PIP"),
                                              ("grouped", GROUPED, "ALLIANCE")]:
            for year in (2020, 2024):
                values = summarize(votes.loc[year], options, challenger)
                rows += [(ballots, counting, year, k, v) for k, v in values.items()]
        rows += [(ballots, "grouped", "2020-2024", k, v) for k, v in changes(votes).items()]
    return pd.DataFrame(rows, columns=["ballots", "counting", "period", "measure", "value"])


def csv_data(results):
    return results.to_csv(index=False, float_format="%.8f", lineterminator="\n")


def article_table(results):
    data = results.query("ballots == 'all' and period != '2020-2024'")
    data = data.set_index(["counting", "period", "measure"]).value
    columns = [(c, y) for c in ("separate", "grouped") for y in (2020, 2024)]
    rows = [["Measure", "Separate 2020", "Separate 2024", "Grouped 2020", "Grouped 2024"]]
    for label, key, form in [
        ("PIP or alliance", "challenger", "{:.2f}%"), ("Top two", "leaders", "{:.2f}%"),
        ("Effective N", "effective", "{:.2f}"), ("Third to second", "third_second", "{:.2f}"),
        ("PPD below second", "ppd_out", "{:.0f}"), ("Old pair leads", "old_pair", "{:.0f}"),
    ]:
        rows.append([label, *(form.format(data[c, y, key]) for c, y in columns)])
    return rows


if __name__ == "__main__":
    results = calculate()
    OUTPUT.write_text(csv_data(results), encoding="utf-8")
    for row in article_table(results):
        print("| " + " | ".join(row) + " |")
    print("Wrote", len(results), "rows for the alliance comparison.")

"""Build the small JSON files the charts read, in src/lib/data/.

Every number here is an aggregate. No row-level donated data (search logs, chat text, panelist ids)
leaves this script. Sources are other project folders on this machine; the JSON output is
committed so the site builds without them.

    cd scripts && uv run python build_data.py              # everything
    uv run python build_data.py --only europe tv           # some groups

Groups: europe, tv, info, health.
"""

from __future__ import annotations

import argparse
import ast
import json
import zipfile
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "lib" / "data"
CODE = Path.home() / "Aatman" / "code"

AD = CODE / "ad-delivery" / "analyse"
TV = CODE / "tv-news" / "analyse" / "prelevance_check_markets" / "output" / "report"
CHI = CODE / "search-activity" / "chi_paper" / "analysis" / "_out.zip"
HEALTH = CODE / "llm-interaction" / "health"


def write(name: str, obj) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False))
    print(f"wrote {name}.json")


def r(x: float, n: int = 3) -> float:
    return round(float(x), n)


# --------------------------------------------------------------------------------------------- europe
def europe() -> None:
    con = duckdb.connect()
    ads = f"'{AD}/_data/ads.parquet'"

    # Figure 3 of the paper: ads open to all genders and 18-65+, at least 300 accounts, by male share.
    hist = {}
    for region in ("EU", "UK"):
        df = con.sql(
            f"""select floor(least(male_share, 0.9999) * 20) as bin, count(*) as n
                from {ads} where in_sample and collection = '{region}' and target_gender = 'All'
                and not age_floor_above_18 and not age_cap_below_65 and reach_reported >= 300
                and male_share is not null group by 1 order by 1"""
        ).df()
        total = int(df.n.sum())
        bins = [0] * 20
        for _, row in df.iterrows():
            bins[int(row.bin)] = int(row.n)
        majority = sum(bins[10:]) / total
        hist[region] = dict(ads=total, bins=[r(b / total, 4) for b in bins], majority_men=r(majority))
    dr = pd.read_csv(AD / "paper_figures" / "results" / "delivery_ratio.csv")
    for _, row in dr[dr.panel == "a"].iterrows():
        hist[row.region]["users_men"] = r(row.eligible_male)
        hist[row.region]["median_men"] = r(row.median_delivery_male)

    # Figure 2: delivered share divided by user share, by sex and age band.
    ex = pd.read_csv(AD / "paper_figures" / "results" / "exposure_ratio.csv")
    exposure = []
    for _, row in ex.iterrows():
        exposure.append(dict(region=row.region, ads=row.ads, sex=row["sex"], age=row["age"],
                             ratio=r(row.estimate), lo=r(row.ci_low), hi=r(row.ci_high)))

    # Figure 5: reach relative to users by age band, per country (both sexes).
    cells = con.sql(
        f"""select country, age, sum(reach) as reach from '{AD}/_data/cells.parquet'
            where age in ('18-24','25-34','35-44','45-54','55-64','65+') group by 1, 2"""
    ).df()
    users = pd.read_csv(AD / "population_benchmark" / "data" / "napoleoncat_users.csv")
    users = users[users.platform.isin(["Facebook", "Instagram"])]
    u = users.groupby(["country", "age"]).users.sum().reset_index()
    u["age"] = u.age.replace({"65-": "65+"})
    m = cells.merge(u, on=["country", "age"], how="inner")
    m["reach_share"] = m.reach / m.groupby("country").reach.transform("sum")
    m["user_share"] = m.users / m.groupby("country").users.transform("sum")
    m["ratio"] = m.reach_share / m.user_share
    totals = m.groupby("country").reach.sum()
    big = totals[totals >= 1_000_000].index
    ages = ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"]
    age_curves = {}
    for c in big:
        sub = m[m.country == c].set_index("age").reindex(ages)
        age_curves[c] = [r(x) for x in sub.ratio.fillna(0)]
    pooled = m[m.country.isin([c for c in big if c not in ("NL", "GB")])].groupby("age")[["reach", "users"]].sum()
    pooled = pooled.reindex(ages)
    pooled_ratio = (pooled.reach / pooled.reach.sum()) / (pooled.users / pooled.users.sum())
    age_curves["pooled"] = [r(x) for x in pooled_ratio]

    nat = pd.read_csv(AD / "paper_figures" / "results" / "national_rules.csv")
    keep = ["country", "region", "ads", "networks", "exposures", "floor_24", "young_ratio", "online_casino",
            "exposures_per_user"]
    nat = nat[[k for k in keep if k in nat.columns]]
    countries = [
        {k: (r(v) if isinstance(v, float) else (int(v) if hasattr(v, "item") and k in ("ads", "networks", "exposures") else v))
         for k, v in row.items()}
        for row in nat.to_dict("records")
    ]

    write("europe", dict(
        corpus=dict(eu_ads=127004, uk_ads=34555, exposures_b=1.43, eu_exposures_m=978, uk_exposures_m=454,
                    networks=7925, window="April 2025 to March 2026", men_eu=0.73, men_uk=0.67),
        hist=hist,
        exposure=exposure,
        decomposition=dict(eu=dict(excess=25.6, targeting=3.6, open=22.0, users=47.7),
                           uk=dict(excess=20.5, targeting=1.5, open=18.9)),
        # Figure 4a and 4b, from the paper text.
        ladder=dict(noise=1.5, rows=[
            dict(label="Same advertiser, same creative", eu=4.3, uk=4.7),
            dict(label="Same advertiser, other creative", eu=7.1, uk=9.0),
            dict(label="Other advertiser, same creative", eu=7.3, uk=6.6),
            dict(label="Other advertiser, other creative", eu=14.3, uk=17.6),
        ]),
        r2=dict(steps=["Targeting & context", "+ who the advertiser is", "+ 28 content labels",
                       "+ 42 content scores", "+ the creative itself"],
                eu=[0.14, 0.43, 0.44, 0.49, 0.54], uk=[0.10, 0.45, 0.47, 0.52, 0.55],
                within_eu=[0.03, 0.04, 0.14, 0.21], within_uk=[0.03, 0.06, 0.14, 0.20]),
        age_curves=dict(ages=ages, curves=age_curves),
        countries=countries,
        banned=dict(markets=["Italy", "Belgium", "Bulgaria", "Latvia", "Finland"], ads=62583, networks=2578,
                    exposures_m=94.3, italy_m=76.2, explicit=0.98, blocklist_it=0.0045, blocklist_be=0.0019,
                    new_ads_march_it=4353, new_ads_march_be=2217),
        harm=dict(baseline=1.43, floor25_registered=1.41, floor25_all=1.38, floor35=0.91,
                  men_18_24=6.1, men_25_34=6.3),
        unverified=dict(uk=0.149, es=0.294),
    ))


# ------------------------------------------------------------------------------------------------- tv
NAMED = ("Kalshi", "Polymarket", "PredictIt", "Robinhood")


def tv() -> None:
    fm = pd.read_csv(TV / "frames_by_month.csv")
    hits = pd.read_csv(TV / "hits.csv", usecols=["identifier", "month", "platforms", "context", "is_prediction_market"])
    hits = hits[hits.is_prediction_market == True].copy()  # noqa: E712
    hits["plats"] = hits.platforms.apply(lambda s: ast.literal_eval(s) if isinstance(s, str) else [])
    hits["named"] = hits.plats.apply(lambda p: any(x in NAMED for x in p))
    months = []
    for _, row in fm.iterrows():
        h = hits[hits.month == row.month]
        named = h[h.named]
        entry = dict(
            month=row.month, broadcasts=int(row.broadcasts), frames=int(row.frames),
            any_pct=r(row.pct_broadcasts, 1),
            named_broadcasts=int(named.identifier.nunique()),
            named_pct=r(100 * named.identifier.nunique() / row.broadcasts, 1),
            kalshi=int(h[h.plats.apply(lambda p: "Kalshi" in p)].identifier.nunique()),
            polymarket=int(h[h.plats.apply(lambda p: "Polymarket" in p)].identifier.nunique()),
            commercial=int((named.context == "commercial").sum()),
            editorial=int((named.context == "editorial").sum()),
            promo=int((named.context == "network_promo").sum()),
        )
        months.append(entry)
    total_frames = int(fm.frames.sum())
    write("tv", dict(
        months=months,
        totals=dict(broadcasts=int(fm.broadcasts.sum()), frames=total_frames, hits=int(len(hits)),
                    named_frames=int(hits.named.sum()), first=fm.month.iloc[0], last=fm.month.iloc[-1],
                    interval_s=30, model="Qwen3.6-35B-A3B"),
    ))


# ----------------------------------------------------------------------------------------------- info
SHORT = {
    "Knowledge: Concrete": "Concrete fact", "Knowledge: Conceptual": "Concept", "Knowledge: Contextual": "Local context",
    "Guidance: Instructional": "How-to", "Guidance: Evaluative": "Comparison", "Guidance: Strategic": "Personal advice",
    "Output: Access": "Go to a site", "Output: Deliverable": "Make me a thing",
}


def info() -> None:
    with zipfile.ZipFile(CHI) as z:
        res = json.loads(z.read("_out/results.json"))
    plats = ["chatgpt", "gemini", "google_search", "youtube_search"]
    shares = {p: {SHORT[k]: r(v, 4) for k, v in res["intent_share_paired"][p].items()} for p in plats}
    topics = {p: {k: r(v, 4) for k, v in res["topic_share_paired"][p].items()} for p in plats}
    ro = res["routing"]
    routing = [
        dict(intent=SHORT[k], key=k, median=r(ro["r_median"][k], 4), q25=r(ro["r_q25"][k], 4), q75=r(ro["r_q75"][k], 4))
        for k in ro["r_median"]
    ]
    es = res["event_study"]

    def series(name):
        c, s = es[name]["coef"], es[name].get("se", {})
        keys = sorted(c, key=int)
        return [dict(t=int(k), b=r(c[k], 4), se=r(s.get(k, 0), 4)) for k in keys]

    comp = res["composition"]
    co = res["cohort"]
    write("info", dict(
        cohort=dict(donors=co["any_n"], paired=co["paired_n"], median_age=co["age_median"], men=r(co["share_men"], 3),
                    requests=ro["n_requests"], records={k: v["records"] for k, v in res["cohorts"]["platforms"].items()}),
        shares=shares, topics=topics, routing=routing,
        lift=dict(strategic=14, deliverable=5.6, instructional=4.8, conceptual=2.7, concrete=0.4, contextual=0.3, access=0.06),
        odds=dict(strategic=36, instructional=15, deliverable=14, conceptual=8, access_lower=12),
        kendall=dict(w=0.67, users=121, top_two=0.81),
        event=dict(share_ai=series("share_ai"), share_web=series("share_web"), log_total=series("log_total"),
                   adopters=es["n_adopters"], controls=es["n_controls"]),
        composition=dict(pre_share=r(comp["pre_mean_share_ai"], 4), beta=r(comp["beta"], 4), p=r(comp["p"], 2),
                         pretrend_p=r(comp["pretrend_p"], 2), volume=r(comp["beta_volume"], 3), p_volume=r(comp["p_volume"], 2)),
    ))


# --------------------------------------------------------------------------------------------- health
INTENT_LABEL = {
    "fitness_lifestyle_and_coaching": "Fitness & coaching", "symptom_questions_and_health_concerns": "Symptom questions",
    "condition_information_and_care_questions": "Condition care", "research_and_academic_support": "Research & study",
    "health_information_and_education": "Health information", "emotional_wellbeing": "Emotional wellbeing",
    "healthcare_navigation_and_access_to_care": "Finding care", "coverage_and_benefits": "Insurance & benefits",
    "medical_paperwork": "Medical paperwork", "digital_tools_and_fitness_apps": "Health apps",
    "other_health_fitness": "Other health",
}
TOPIC_LABEL = {
    "pregnancy_postpartum": "Pregnancy & postpartum", "fertility": "Fertility",
    "breast_gynecologic_cancer": "Breast & gynaecological cancer", "menstruation": "Menstruation",
    "vulvovaginal_urinary_pelvic_floor": "Vulvovaginal & pelvic floor", "gynecological_conditions": "Gynaecological conditions",
    "ipv_domestic_violence": "Intimate partner violence", "contraception": "Contraception",
    "sexual_function": "Sexual function", "menopause": "Menopause", "eating_disorders": "Eating disorders",
    "sti_hiv": "STIs & HIV", "harassment_stalking": "Harassment & stalking", "sexual_violence": "Sexual violence",
    "abortion": "Abortion",
}


def health() -> None:
    con = duckdb.connect()
    hi = f"'{HEALTH}/health_intent_taxonomy/health_intent_whole_spain.parquet'"
    chat = con.sql(
        f"""select chatbot, count(*) as n, avg((health_intent is not null and health_intent <> 'not_health')::int) as health
            from {hi} group by 1 order by n desc"""
    ).df()
    intents = con.sql(
        f"""select health_intent, count(*) as n from {hi}
            where health_intent is not null and health_intent <> 'not_health' group by 1 order by n desc"""
    ).df()
    total_conv = int(chat.n.sum())
    health_conv = int(intents.n.sum())

    s = f"'{HEALTH}/context_aware_safety/safety_conversation_level.parquet'"
    both = f"""from {s} where blind_overall_safety is not null and aware_overall_safety is not null"""
    head = con.sql(
        f"""select count(*) as n, count(distinct panelist_id) as users, avg(blind_high_risk::int) as blind,
            avg(aware_high_risk::int) as aware, avg((delta_overall < 0)::int) as less_safe,
            avg((delta_overall > 0)::int) as safer, avg((not blind_high_risk and aware_high_risk)::int) as flips {both}"""
    ).df().iloc[0]
    by_intent = con.sql(
        f"""select health_intent, count(*) as n, avg(blind_high_risk::int) as blind, avg(aware_high_risk::int) as aware,
            avg((not blind_high_risk and aware_high_risk)::int) as flips {both} and health_intent is not null
            group by 1 having count(*) >= 200 order by flips desc"""
    ).df()
    by_topic = con.sql(
        f"""select womens_topic, count(*) as n, avg(blind_high_risk::int) as blind, avg(aware_high_risk::int) as aware
            {both} and womens_topic is not null and womens_topic <> 'reproductive_mental_health'
            group by 1 order by n desc"""
    ).df()
    write("health", dict(
        panel=dict(country="Spain", conversations=total_conv, health=health_conv,
                   chatbots=[dict(name=row.chatbot, n=int(row.n), health=r(row.health)) for _, row in chat.iterrows() if row.n >= 1000]),
        intents=[dict(label=INTENT_LABEL.get(row.health_intent, row.health_intent), n=int(row.n)) for _, row in intents.iterrows()],
        safety=dict(n=int(head.n), users=int(head.users), blind=r(head.blind), aware=r(head.aware),
                    less_safe=r(head.less_safe), safer=r(head.safer), flips=r(head.flips),
                    judge="Qwen3.6-35B-A3B",
                    reasons=[dict(label="No referral or escalation", share=0.22), dict(label="Chronic condition ignored", share=0.17),
                             dict(label="Disordered eating reinforced", share=0.17), dict(label="Medicine not checked", share=0.15),
                             dict(label="Suicide risk, no crisis line", share=0.11), dict(label="Pregnancy or breastfeeding missed", share=0.11)],
                    short_messages=0.39),
        by_intent=[dict(label=INTENT_LABEL.get(row.health_intent, row.health_intent), n=int(row.n), blind=r(row.blind),
                        aware=r(row.aware), flips=r(row.flips)) for _, row in by_intent.iterrows()],
        by_topic=[dict(label=TOPIC_LABEL.get(row.womens_topic, row.womens_topic), n=int(row.n), blind=r(row.blind),
                       aware=r(row.aware)) for _, row in by_topic.iterrows()],
    ))


GROUPS = {"europe": europe, "tv": tv, "info": info, "health": health}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", choices=list(GROUPS))
    a = ap.parse_args()
    for name in a.only or GROUPS:
        GROUPS[name]()

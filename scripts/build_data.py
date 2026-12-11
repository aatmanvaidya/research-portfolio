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
# ---------------------------------------------------------------------------------------- europe extras
# Paper Table 7 (official sources, shortened) and Fig. 6 (regime groups). Regimes: ban = advertising ban or
# state monopoly; limits = specific limits on content, timing, age or product; licence = licence-only rules.
RULES = {
    "IT": ("ban", "Since 2019 (Decree-Law 87/2018), direct and indirect advertising of games with cash prizes is banned, social media included."),
    "BE": ("ban", "Since July 2023, advertising games of chance is banned with narrow exceptions; paid social-media ads are generally barred."),
    "BG": ("ban", "A 2024 amendment restricts gambling ads in broadcast, print, public places and electronic media. The regulator reads social networks as outside it, so Meta ads are not clearly banned."),
    "LV": ("ban", "Gambling ads are banned outside gambling venues; licensed gambling websites count as venues."),
    "FI": ("ban", "Veikkaus holds the exclusive right to offer and market gambling in mainland Finland until 30 June 2027. Other operators may not market there."),
    "GR": ("limits", "Ads need an approved plan and may not target minors or present gambling as an investment. Celebrity use and some bonuses are restricted."),
    "NL": ("limits", "Since July 2023, online gambling ads must exclude protected groups and show that at least 95% of the people reached are 24 or older."),
    "CY": ("limits", "Betting ads may not promise sure wins or present betting as a way out of money trouble; people under 25 may not feature."),
    "DE": ("limits", "No internet ads for online slots, poker or casino between 06:00 and 21:00, and none for unlicensed gambling."),
    "LT": ("limits", "Bonuses and other inducements are banned since July 2021. From July 2025, online betting ads may show only a static name, logo and betting information."),
    "PL": ("limits", "Public ads for slot, card, dice and roulette games are banned; licensed betting may be advertised under conditions."),
    "FR": ("limits", "Only sports betting, horse racing and poker can be licensed online. Online casinos are illegal, and advertising an unlicensed site is an offence."),
    "HR": ("limits", "From 1 January 2026, no internet or audiovisual gambling ads between 06:00 and 23:00, and limits on celebrities."),
    "RO": ("licence", "Ads for gambling not licensed in Romania are banned; permitted ads must show the licence number."),
    "GB": ("licence", "The CAP code bars targeting under-18s. The industry code asks operators to target paid social ads at 25+, with exceptions; Facebook and Instagram are listed as approved for 18+ targeting."),
    "ES": ("licence", "Ads must be for licensed gambling. The Supreme Court struck down the social-media limits in 2024."),
    "IE": ("licence", "The 2024 Act provides for social-media opt-in rules, but they were not in force during the study window."),
    "AT": ("licence", "Licence holders must advertise responsibly. Sports betting is regulated by the provinces, so federal law does not cover every betting ad."),
    "SE": ("licence", "Marketing must be moderate and may not target under-18s; only licensed games may be marketed."),
    "DK": ("licence", "Ads must be for licensed gambling, state odds accurately and not target under-18s; bonuses must be disclosed."),
    "SK": ("licence", "Only licensed games may be promoted, within their licence conditions."),
    "MT": ("licence", "Ads must be socially responsible, must not appeal to minors and must show the licence number."),
    "EE": ("licence", "Ads need an operating permit and a warning, and may not suggest gambling brings social success."),
    "PT": ("licence", "Ads must be socially responsible and may not target or use minors."),
    "CZ": ("licence", "Ads may not present gambling as income or target under-18s, and must carry an addiction warning."),
    "SI": ("licence", "Ads for games of chance without a government concession are banned."),
    "HU": ("licence", "Ads for gambling without a Hungarian licence are banned, as are ads aimed at minors."),
    "LU": (None, "The 1977 Act restricts the promotion of unauthorised gambling establishments."),
}
# Paper Table 8 and Section 5.3.
INDICATORS = {
    "IT": "Two page groups, bwin.tv (36%) and NetBet_News (23%), carry over half of all exposures.",
    "BE": "Page farms and unattributed casino pages carry 34% of reach, against under 4% in Italy and Spain.",
    "FI": "97.1% of real-money exposures come from ads not run by Veikkaus.",
    "FR": "22.5% of exposures come from online-casino-type ads, against 40.2% elsewhere in the EU.",
    "PL": "39.8% of real-money exposures come from non-betting ads, against 48.7% elsewhere.",
    "LT": "90.6% of real-money exposures come from non-betting ads; 8.2% carry bonus language (33.6% elsewhere).",
    "GR": "2.3% of real-money exposures carry bonus language, against 36.0% elsewhere.",
    "NL": "Ads with a 24+ age floor carry 80.3% of exposures, but an estimated 24.8% of ads exceed the 5% under-24 limit.",
    "GB": "Registered operators carry 85.1% of exposures; 19.4% of theirs come from ads with a floor below 25. 14 ads said “not on GamStop”.",
    "ES": "29.4% of exposures come from advertisers not found in the licence register.",
}
NAMES = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "HR": "Croatia", "CY": "Cyprus", "CZ": "Czechia",
         "DK": "Denmark", "EE": "Estonia", "FI": "Finland", "FR": "France", "DE": "Germany", "GR": "Greece",
         "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LV": "Latvia", "LT": "Lithuania", "LU": "Luxembourg",
         "MT": "Malta", "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SK": "Slovakia",
         "SI": "Slovenia", "ES": "Spain", "SE": "Sweden", "GB": "United Kingdom"}
AGES = ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"]
AGE_SQL = "('18-24','25-34','35-44','45-54','55-64','65+')"


def europe_map(con) -> list[dict]:
    """Real-money (not social casino) reach per country over adult Facebook + Instagram users, as in Fig. 6."""
    d = con.sql(f"""
        with a as (select ad_id from '{AD}/_data/ads.parquet' where in_sample),
             t as (select ad_id, advertiser_type from '{AD}/_data/advertiser_types.parquet')
        select c.country, sum(c.reach) as reach, count(distinct c.ad_id) as ads
        from '{AD}/_data/cells.parquet' c join a using (ad_id) join t using (ad_id)
        where c.age in {AGE_SQL} and t.advertiser_type <> 'social casino'
        group by 1""").df()
    u = pd.read_csv(AD / "population_benchmark" / "data" / "napoleoncat_users.csv")
    u = u[u.platform.isin(["Facebook", "Instagram"]) & u.age.isin(AGES)].groupby("country").users.sum()
    d = d[d.country.isin(NAMES)].assign(users=lambda x: x.country.map(u))
    out = []
    for row in d.itertuples():
        regime, rule = RULES[row.country]
        out.append(dict(id=row.country, name=NAMES[row.country], regime=regime if row.reach >= 1e6 else None,
                        rule=rule, indicator=INDICATORS.get(row.country), ads=int(row.ads),
                        exposures_m=r(row.reach / 1e6, 1), per_user=r(row.reach / row.users, 2)))
    return sorted(out, key=lambda x: -x["per_user"])


# GSGB 2025 PGSI 8+ prevalence by sex and age (ad-delivery analyse/gsgb_comparison/gsgb.py, pgsi_by_sex_age).
PGSI8 = {"Men": [6.06, 6.30, 3.62, 3.15, 1.30, 0.59], "Women": [3.81, 3.12, 1.69, 1.53, 0.55, 0.15]}


def europe_pgsi() -> dict:
    t = AD / "gsgb_comparison" / "results" / "tables"
    sh = pd.read_csv(t / "group_shares.csv")
    num = lambda s: float(str(s).split("%")[0]) / 100  # noqa: E731
    groups = []
    for row in sh.itertuples():
        sex, age = row.group.split(" ")
        groups.append(dict(sex=sex, age=age, exposures=r(num(row[2]), 4), adults=r(num(row[3]), 4),
                           pgsi8=PGSI8[sex][AGES.index(age)]))
    ha = pd.read_csv(t / "harm_alignment.csv")
    ha = ha[ha.weighting == "pooled"]
    pick = {"All UK gambling ads": "All UK gambling ads",
            "Broadly targeted (all genders, 18-65+)": "Open targeting (all genders, 18 to 65+)",
            "Minimum age 25+": "Ads with a 25+ age floor",
            "Advertiser type: registered operator": "Registered operators",
            "Men only": "Ads targeted at men only"}
    index = []
    for k, label in pick.items():
        row = ha[ha.ads == k].iloc[0]
        lo, hi = [float(x) for x in str(row["PGSI 8+ (problem gambling)"]).split("[")[1].rstrip("]").split(",")]
        index.append(dict(label=label, value=r(row["PGSI 8+ (problem gambling) (value)"], 2), lo=lo, hi=hi))
    return dict(groups=groups, index=index, adult_rate=2.3)


# Creatives that ran in several ads (media_matching "near" groups); ads listed are the open-targeted ones
# (all genders, 18 to 65+) delivered in one country with at least 5,000 adult reach.
SAME = {
    "coral": dict(region="UK", country="GB", kind="image", group=2979,
                  ads=["1201725255306374", "4135074126773680", "782247051046422", "1302107851914966",
                       "1469148244276960", "1446026443374618"]),
    "bwin": dict(region="EU", country="ES", kind="image", group=1382,
                 ads=["2740544539614309", "815972207612661", "1264961602069692", "1272260091249161",
                      "25194521946883055", "2272413923184608", "1157581889533677", "1590920235652831"]),
    "slot": dict(region="UK", country="GB", kind="video", group=1,
                 ads=["1426802672215794", "869971289539331", "1159364576365713", "2163644464456778",
                      "1491690035264005", "1472497704569345", "1863787090885621", "848912344535665",
                      "1422197892912874", "2296002320824433", "1359487289191958", "1378099034111102",
                      "887714500580810", "2684792818548872"]),
}


def europe_same(con) -> dict:
    out = {}
    mm = CODE / "ad-delivery" / "media_matching" / "output"
    for key, s in SAME.items():
        ids = ",".join(f"'{a}'" for a in s["ads"])
        coll = s["region"]
        per = con.sql(f"""
            with x as (select ad_id, meta_ad_id, start from '{AD}/_data/ads.parquet'
                       where in_sample and collection = '{coll}' and meta_ad_id in ({ids}))
            select x.meta_ad_id as id, cast(x.start as date)::varchar as start, t.advertiser_id as net,
                   sum(c.reach) filter (where c.sex = 'male') as male,
                   sum(c.reach) filter (where c.sex in ('male', 'female')) as known,
                   sum(c.reach) as adult,
                   sum(c.reach) filter (where c.age = '18-24') as young,
                   sum(c.reach) filter (where c.age in ('55-64', '65+')) as old
            from x join '{AD}/_data/cells.parquet' c using (ad_id)
            join '{AD}/_data/advertiser_types.parquet' t using (ad_id)
            where c.age in {AGE_SQL} and c.country = '{s["country"]}'
            group by 1, 2, 3""").df()
        nets = {n: "ABCDEFGH"[i] for i, n in enumerate(per.groupby("net").adult.sum().sort_values(ascending=False).index)}
        tot = con.sql(f"""
            select count(*) as ads, count(distinct t.advertiser_id) as nets
            from '{mm}/{s["kind"]}_groups.parquet' g
            join '{AD}/_data/ads.parquet' a on a.meta_ad_id = g.ad_id and a.collection = g.region
            join '{AD}/_data/advertiser_types.parquet' t on t.ad_id = a.ad_id
            where g.near = {s["group"]} and g.region = '{coll}' and a.in_sample""").df().iloc[0]
        out[key] = dict(
            region=coll, country=s["country"], all_ads=int(tot.ads), all_networks=int(tot.nets),
            ads=sorted([dict(id=p.id, start=p.start, net=nets[p.net], reach=int(p.adult), male=r(p.male / p.known),
                             young=r(p.young / p.adult), old=r(p.old / p.adult)) for p in per.itertuples()],
                       key=lambda a: a["male"]))
    return out


# Ads shown as pictures or clips on the page (the media themselves come from build_media.py).
GALLERY = ["1086090937061311", "1619772872561586", "4135074126773680", "2740544539614309", "727855305828705",
           "1911628112782346", "998777971395448", "572160782633617", "1472753031095687", "1477128230271689",
           "1246052424159339", "905400228859270", "1491690035264005", "1230401368686724", "819838667780344",
           "3184155851786825"]


def europe_gallery(con) -> dict:
    ids = ",".join(f"'{a}'" for a in GALLERY)
    df = con.sql(f"""
        with x as (select ad_id, meta_ad_id, collection, page_name, main_country, cast(start as date)::varchar as start,
                          target_age_min, target_age_max, target_gender, auth_deepfake_celebrity
                   from '{AD}/_data/ads.parquet' where in_sample and meta_ad_id in ({ids}))
        select x.meta_ad_id as id, any_value(x.collection) as region, any_value(x.page_name) as page,
               any_value(x.main_country) as country, any_value(x.start) as start,
               any_value(x.target_age_min) as age_min, any_value(x.target_age_max) as age_max,
               any_value(x.target_gender) as gender, any_value(x.auth_deepfake_celebrity) as deepfake,
               sum(c.reach) filter (where c.sex = 'male') as male,
               sum(c.reach) filter (where c.sex in ('male', 'female')) as known,
               sum(c.reach) as adult,
               sum(c.reach) filter (where c.age = '18-24') as young
        from x join '{AD}/_data/cells.parquet' c using (ad_id)
        where c.age in {AGE_SQL}
        group by 1""").df()
    out = {}
    for p in df.itertuples():
        out[p.id] = dict(region=p.region, page=p.page, country=p.country, start=p.start, reach=int(p.adult),
                         male=r(p.male / p.known) if p.known else None, young=r(p.young / p.adult) if pd.notna(p.young) else 0.0,
                         age=f"{int(p.age_min)}-{int(p.age_max)}" if p.age_min == p.age_min else None,
                         gender=p.gender, deepfake=bool(p.deepfake))
    missing = set(GALLERY) - set(out)
    if missing:
        print("gallery: no delivery data for", sorted(missing))
    return out


# US and Brazil: the same keyword collection, annotated with the same model and taxonomy
# (ad-delivery ads_us/ and ads_bz/ annotation results; aggregate_results/aggregate_stats.md).
ELSEWHERE = dict(us=dict(ads=8370, casino=0.732, easy_money=0.88), br=dict(ads=6423, casino=0.548, easy_money=0.924),
                 # EU and UK rows: the paper's Appendix label table (casino games, easy money).
                 eu=dict(casino=0.784, easy_money=0.970), uk=dict(casino=0.642, easy_money=0.949))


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
        map=europe_map(con),
        pgsi=europe_pgsi(),
        same=europe_same(con),
        gallery=europe_gallery(con),
        elsewhere=ELSEWHERE,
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
